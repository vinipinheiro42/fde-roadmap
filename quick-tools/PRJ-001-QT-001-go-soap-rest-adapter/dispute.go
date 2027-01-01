package soapadapter

import (
	"bytes"
	"context"
	"encoding/json"
	"encoding/xml"
	"errors"
	"fmt"
	"io"
	"net/http"
	"strings"
	"time"
)

var ErrDisputeNotFound = errors.New("dispute not found in legacy SOAP")

type DisputeDTO struct {
	DisputeID      string `json:"dispute_id"`
	Status         string `json:"status"`
	Kind           string `json:"kind"`
	OpenedAt       string `json:"opened_at"`
	DueAt          string `json:"due_at"`
	IdempotencyKey string `json:"idempotency_key"`
	Source         string `json:"source"`
	Attempts       int    `json:"attempts"`
}

type DisputeFallbackDTO struct {
	Fallback     bool   `json:"fallback"`
	DisputeID    string `json:"dispute_id"`
	BreakerState string `json:"breaker_state"`
	Message      string `json:"message"`
}

type DisputeSOAPEnvelopeReq struct {
	XMLName xml.Name            `xml:"Envelope"`
	Body    DisputeSOAPBodyReq  `xml:"Body"`
}

type DisputeSOAPBodyReq struct {
	GetDispute GetDisputeRequest `xml:"GetDisputeStatusRequest"`
}

type GetDisputeRequest struct {
	DisputeID string `xml:"DisputeID"`
}

type DisputeSOAPEnvelopeResp struct {
	XMLName xml.Name             `xml:"Envelope"`
	Body    DisputeSOAPBodyResp  `xml:"Body"`
}

type DisputeSOAPBodyResp struct {
	DisputeResp GetDisputeResponse `xml:"GetDisputeStatusResponse"`
}

type GetDisputeResponse struct {
	DisputeID string `xml:"DisputeID"`
	Status    string `xml:"Status"`
	Kind      string `xml:"Kind"`
	OpenedAt  string `xml:"OpenedAt"`
	DueAt     string `xml:"DueAt"`
}

func (a *RESTToSOAPAdapter) GetDisputeStatus(ctx context.Context, disputeID, idempotencyKey string) (DisputeDTO, error) {
	if idempotencyKey == "" {
		idempotencyKey = fmt.Sprintf("dsp-%s-%d", disputeID, time.Now().UnixNano())
	}

	a.mu.Lock()
	if cached, ok := a.disputeCache[idempotencyKey]; ok {
		a.mu.Unlock()
		return cached, nil
	}
	a.mu.Unlock()

	if !a.breaker.Allow() {
		return DisputeDTO{}, ErrCircuitOpen
	}

	envelope := DisputeSOAPEnvelopeReq{
		Body: DisputeSOAPBodyReq{
			GetDispute: GetDisputeRequest{DisputeID: disputeID},
		},
	}
	xmlPayload, err := xml.Marshal(envelope)
	if err != nil {
		return DisputeDTO{}, err
	}

	var lastErr error
	maxAttempts := a.cfg.MaxRetries + 1

	for attempt := 1; attempt <= maxAttempts; attempt++ {
		if !a.breaker.Allow() {
			return DisputeDTO{}, ErrCircuitOpen
		}

		reqCtx, cancel := context.WithTimeout(ctx, a.cfg.Timeout)
		req, err := http.NewRequestWithContext(reqCtx, http.MethodPost, a.cfg.SOAPEndpoint, bytes.NewReader(xmlPayload))
		if err != nil {
			cancel()
			return DisputeDTO{}, err
		}
		req.Header.Set("Content-Type", "application/soap+xml; charset=utf-8")
		req.Header.Set("X-Idempotency-Key", idempotencyKey)

		resp, err := a.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			a.breaker.RecordFailure()
			if attempt < maxAttempts {
				time.Sleep(a.cfg.BaseBackoff << (attempt - 1))
			}
			continue
		}

		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()

		if resp.StatusCode == http.StatusNotFound {
			return DisputeDTO{}, ErrDisputeNotFound
		}
		if readErr != nil || resp.StatusCode >= 500 {
			lastErr = fmt.Errorf("legacy SOAP error status=%d", resp.StatusCode)
			a.breaker.RecordFailure()
			if attempt < maxAttempts {
				time.Sleep(a.cfg.BaseBackoff << (attempt - 1))
			}
			continue
		}

		var soapResp DisputeSOAPEnvelopeResp
		if err := xml.Unmarshal(body, &soapResp); err != nil {
			lastErr = err
			a.breaker.RecordFailure()
			continue
		}

		a.breaker.RecordSuccess()
		d := soapResp.Body.DisputeResp
		dto := DisputeDTO{
			DisputeID:      d.DisputeID,
			Status:         d.Status,
			Kind:           d.Kind,
			OpenedAt:       d.OpenedAt,
			DueAt:          d.DueAt,
			IdempotencyKey: idempotencyKey,
			Source:         "legacy-dispute-soap",
			Attempts:       attempt,
		}

		a.mu.Lock()
		a.disputeCache[idempotencyKey] = dto
		a.mu.Unlock()
		return dto, nil
	}

	return DisputeDTO{}, lastErr
}

func (a *RESTToSOAPAdapter) disputeHandler(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodGet {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	disputeID := strings.TrimPrefix(r.URL.Path, "/v1/disputes/")
	if disputeID == "" {
		http.Error(w, "missing dispute_id", http.StatusBadRequest)
		return
	}

	idempKey := r.Header.Get("X-Idempotency-Key")
	dto, err := a.GetDisputeStatus(r.Context(), disputeID, idempKey)
	w.Header().Set("Content-Type", "application/json")

	if err != nil {
		if errors.Is(err, ErrDisputeNotFound) {
			w.WriteHeader(http.StatusNotFound)
			_ = json.NewEncoder(w).Encode(map[string]string{"error": "dispute_not_found"})
			return
		}
		w.WriteHeader(http.StatusServiceUnavailable)
		_ = json.NewEncoder(w).Encode(DisputeFallbackDTO{
			Fallback:     true,
			DisputeID:    disputeID,
			BreakerState: string(a.BreakerState()),
			Message:      "Sistema legado de contestacoes indisponivel ou lento; nao inventar status.",
		})
		return
	}

	w.WriteHeader(http.StatusOK)
	_ = json.NewEncoder(w).Encode(dto)
}
