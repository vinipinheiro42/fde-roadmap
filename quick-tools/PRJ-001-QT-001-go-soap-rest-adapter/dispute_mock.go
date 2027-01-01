package soapadapter

import (
	"encoding/xml"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"sync"
	"sync/atomic"
	"time"
)

// MockSOAPDisputes simula o legado SOAP de contestacoes de cartao.
type MockSOAPDisputes struct {
	Server       *httptest.Server
	mu           sync.Mutex
	failFirstN   int
	alwaysFail   bool
	delay        time.Duration
	hits         atomic.Int32
	lastIdempKey string
}

func NewMockSOAPDisputes() *MockSOAPDisputes {
	m := &MockSOAPDisputes{}
	disputes := map[string]GetDisputeResponse{
		"DSP-2026-001": {DisputeID: "DSP-2026-001", Status: "UNDER_REVIEW", Kind: "FRAUD_UNAUTHORIZED", OpenedAt: "2026-11-02", DueAt: "2026-12-02"},
		"DSP-2026-002": {DisputeID: "DSP-2026-002", Status: "WAITING_DOCS", Kind: "COMMERCIAL", OpenedAt: "2026-10-15", DueAt: "2026-11-14"},
		"DSP-2026-003": {DisputeID: "DSP-2026-003", Status: "EXPIRED", Kind: "COMMERCIAL", OpenedAt: "2026-08-01", DueAt: "2026-08-31"},
	}

	m.Server = httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		hitNum := int(m.hits.Add(1))

		m.mu.Lock()
		delay := m.delay
		alwaysFail := m.alwaysFail
		failFirstN := m.failFirstN
		m.lastIdempKey = r.Header.Get("X-Idempotency-Key")
		m.mu.Unlock()

		if delay > 0 {
			time.Sleep(delay)
		}

		if alwaysFail || hitNum <= failFirstN {
			http.Error(w, "<Fault><faultstring>Dispute Legacy Internal Error</faultstring></Fault>", http.StatusInternalServerError)
			return
		}

		raw, err := io.ReadAll(r.Body)
		if err != nil {
			http.Error(w, "read error", http.StatusBadRequest)
			return
		}
		var req DisputeSOAPEnvelopeReq
		if err := xml.Unmarshal(raw, &req); err != nil {
			http.Error(w, "invalid soap xml", http.StatusBadRequest)
			return
		}

		dsp, ok := disputes[req.Body.GetDispute.DisputeID]
		if !ok {
			http.Error(w, "<Fault><faultstring>Dispute Not Found</faultstring></Fault>", http.StatusNotFound)
			return
		}

		resp := DisputeSOAPEnvelopeResp{
			Body: DisputeSOAPBodyResp{DisputeResp: dsp},
		}
		w.Header().Set("Content-Type", "application/soap+xml; charset=utf-8")
		out, _ := xml.Marshal(resp)
		fmt.Fprintf(w, "%s%s", xml.Header, string(out))
	}))

	return m
}

func (m *MockSOAPDisputes) SetDelay(d time.Duration) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.delay = d
}

func (m *MockSOAPDisputes) SetFailFirstN(n int) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.failFirstN = n
}

func (m *MockSOAPDisputes) SetAlwaysFail(v bool) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.alwaysFail = v
}

func (m *MockSOAPDisputes) Hits() int {
	return int(m.hits.Load())
}

func (m *MockSOAPDisputes) Close() {
	m.Server.Close()
}
