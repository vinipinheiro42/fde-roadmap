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
	"sync"
	"time"
)

var (
	ErrCircuitOpen    = errors.New("circuit breaker open: legacy ERP unavailable")
	ErrPolicyNotFound = errors.New("policy not found in legacy ERP")
)

type BreakerState string

const (
	StateClosed   BreakerState = "CLOSED"
	StateOpen     BreakerState = "OPEN"
	StateHalfOpen BreakerState = "HALF_OPEN"
)

// CircuitBreaker protege o ERP legado contra cascata de falhas.
type CircuitBreaker struct {
	mu               sync.Mutex
	state            BreakerState
	consecutiveFails int
	failureThreshold int
	resetTimeout     time.Duration
	openedAt         time.Time
}

func NewCircuitBreaker(threshold int, resetTimeout time.Duration) *CircuitBreaker {
	return &CircuitBreaker{
		state:            StateClosed,
		failureThreshold: threshold,
		resetTimeout:     resetTimeout,
	}
}

func (cb *CircuitBreaker) Allow() bool {
	cb.mu.Lock()
	defer cb.mu.Unlock()

	if cb.state == StateOpen {
		if time.Since(cb.openedAt) >= cb.resetTimeout {
			cb.state = StateHalfOpen
			return true
		}
		return false
	}
	return true
}

func (cb *CircuitBreaker) RecordSuccess() {
	cb.mu.Lock()
	defer cb.mu.Unlock()
	cb.consecutiveFails = 0
	cb.state = StateClosed
}

func (cb *CircuitBreaker) RecordFailure() {
	cb.mu.Lock()
	defer cb.mu.Unlock()
	cb.consecutiveFails++
	if cb.consecutiveFails >= cb.failureThreshold {
		cb.state = StateOpen
		cb.openedAt = time.Now()
	}
}

func (cb *CircuitBreaker) State() BreakerState {
	cb.mu.Lock()
	defer cb.mu.Unlock()
	return cb.state
}

type PolicyDTO struct {
	PolicyID       string `json:"policy_id"`
	Status         string `json:"status"`
	Plan           string `json:"plan"`
	State          string `json:"state"`
	Active         bool   `json:"active"`
	IdempotencyKey string `json:"idempotency_key"`
	Source         string `json:"source"`
	Attempts       int    `json:"attempts"`
}

type FallbackDTO struct {
	Fallback     bool   `json:"fallback"`
	PolicyID     string `json:"policy_id"`
	BreakerState string `json:"breaker_state"`
	Message      string `json:"message"`
}

type AdapterConfig struct {
	SOAPEndpoint     string
	Timeout          time.Duration
	MaxRetries       int
	BaseBackoff      time.Duration
	FailureThreshold int
	ResetTimeout     time.Duration
}

type RESTToSOAPAdapter struct {
	cfg          AdapterConfig
	httpClient   *http.Client
	breaker      *CircuitBreaker
	mu           sync.Mutex
	idempCache   map[string]PolicyDTO
	disputeCache map[string]DisputeDTO
}

func NewRESTToSOAPAdapter(cfg AdapterConfig) *RESTToSOAPAdapter {
	if cfg.Timeout == 0 {
		cfg.Timeout = 800 * time.Millisecond
	}
	if cfg.BaseBackoff == 0 {
		cfg.BaseBackoff = 50 * time.Millisecond
	}
	if cfg.FailureThreshold == 0 {
		cfg.FailureThreshold = 3
	}
	if cfg.ResetTimeout == 0 {
		cfg.ResetTimeout = 10 * time.Second
	}
	return &RESTToSOAPAdapter{
		cfg:        cfg,
		httpClient: &http.Client{Timeout: cfg.Timeout},
		breaker:    NewCircuitBreaker(cfg.FailureThreshold, cfg.ResetTimeout),
		idempCache:   make(map[string]PolicyDTO),
		disputeCache: make(map[string]DisputeDTO),
	}
}

func (a *RESTToSOAPAdapter) BreakerState() BreakerState {
	return a.breaker.State()
}

func (a *RESTToSOAPAdapter) GetPolicyStatus(ctx context.Context, policyID, idempotencyKey string) (PolicyDTO, error) {
	if idempotencyKey == "" {
		idempotencyKey = fmt.Sprintf("pol-%s-%d", policyID, time.Now().UnixNano())
	}

	// Idempotência: evita duplicar chamadas ao ERP legado para a mesma chave.
	a.mu.Lock()
	if cached, ok := a.idempCache[idempotencyKey]; ok {
		a.mu.Unlock()
		return cached, nil
	}
	a.mu.Unlock()

	if !a.breaker.Allow() {
		return PolicyDTO{}, ErrCircuitOpen
	}

	envelope := SOAPEnvelopeReq{
		Body: SOAPBodyReq{
			GetPolicy: GetPolicyRequest{PolicyID: policyID},
		},
	}
	xmlPayload, err := xml.Marshal(envelope)
	if err != nil {
		return PolicyDTO{}, err
	}

	var lastErr error
	maxAttempts := a.cfg.MaxRetries + 1

	for attempt := 1; attempt <= maxAttempts; attempt++ {
		if !a.breaker.Allow() {
			return PolicyDTO{}, ErrCircuitOpen
		}

		reqCtx, cancel := context.WithTimeout(ctx, a.cfg.Timeout)
		req, err := http.NewRequestWithContext(reqCtx, http.MethodPost, a.cfg.SOAPEndpoint, bytes.NewReader(xmlPayload))
		if err != nil {
			cancel()
			return PolicyDTO{}, err
		}
		req.Header.Set("Content-Type", "application/soap+xml; charset=utf-8")
		req.Header.Set("X-Idempotency-Key", idempotencyKey)

		resp, err := a.httpClient.Do(req)
		if err != nil {
			cancel()
			lastErr = err
			a.breaker.RecordFailure()
			if attempt < maxAttempts {
				time.Sleep(a.cfg.BaseBackoff << (attempt - 1)) // Exponential backoff
			}
			continue
		}

		body, readErr := io.ReadAll(resp.Body)
		resp.Body.Close()
		cancel()

		if resp.StatusCode == http.StatusNotFound {
			return PolicyDTO{}, ErrPolicyNotFound
		}
		if readErr != nil || resp.StatusCode >= 500 {
			lastErr = fmt.Errorf("legacy SOAP error status=%d", resp.StatusCode)
			a.breaker.RecordFailure()
			if attempt < maxAttempts {
				time.Sleep(a.cfg.BaseBackoff << (attempt - 1))
			}
			continue
		}

		var soapResp SOAPEnvelopeResp
		if err := xml.Unmarshal(body, &soapResp); err != nil {
			lastErr = err
			a.breaker.RecordFailure()
			continue
		}

		a.breaker.RecordSuccess()
		p := soapResp.Body.PolicyResp
		dto := PolicyDTO{
			PolicyID:       p.PolicyID,
			Status:         p.Status,
			Plan:           p.Plan,
			State:          p.State,
			Active:         p.Active,
			IdempotencyKey: idempotencyKey,
			Source:         "legacy-erp-soap",
			Attempts:       attempt,
		}

		a.mu.Lock()
		a.idempCache[idempotencyKey] = dto
		a.mu.Unlock()
		return dto, nil
	}

	return PolicyDTO{}, lastErr
}

// Handler expõe GET /v1/policies/{policy_id} para a plataforma do agente.
func (a *RESTToSOAPAdapter) Handler() http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("/v1/policies/", func(w http.ResponseWriter, r *http.Request) {
		if r.Method != http.MethodGet {
			http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
			return
		}
		policyID := strings.TrimPrefix(r.URL.Path, "/v1/policies/")
		if policyID == "" {
			http.Error(w, "missing policy_id", http.StatusBadRequest)
			return
		}

		idempKey := r.Header.Get("X-Idempotency-Key")
		dto, err := a.GetPolicyStatus(r.Context(), policyID, idempKey)
		w.Header().Set("Content-Type", "application/json")

		if err != nil {
			if errors.Is(err, ErrPolicyNotFound) {
				w.WriteHeader(http.StatusNotFound)
				_ = json.NewEncoder(w).Encode(map[string]string{"error": "policy_not_found"})
				return
			}
			w.WriteHeader(http.StatusServiceUnavailable)
			_ = json.NewEncoder(w).Encode(FallbackDTO{
				Fallback:     true,
				PolicyID:     policyID,
				BreakerState: string(a.BreakerState()),
				Message:      "ERP legado indisponivel ou lento; consulte o painel de contingencia sem travar o atendimento.",
			})
			return
		}

		w.WriteHeader(http.StatusOK)
		_ = json.NewEncoder(w).Encode(dto)
	})
	mux.HandleFunc("/v1/disputes/", a.disputeHandler)
	return mux
}
