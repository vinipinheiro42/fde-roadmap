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

type SOAPEnvelopeReq struct {
	XMLName xml.Name    `xml:"Envelope"`
	Body    SOAPBodyReq `xml:"Body"`
}

type SOAPBodyReq struct {
	GetPolicy GetPolicyRequest `xml:"GetPolicyStatusRequest"`
}

type GetPolicyRequest struct {
	PolicyID string `xml:"PolicyID"`
}

type SOAPEnvelopeResp struct {
	XMLName xml.Name     `xml:"Envelope"`
	Body    SOAPBodyResp `xml:"Body"`
}

type SOAPBodyResp struct {
	PolicyResp GetPolicyResponse `xml:"GetPolicyStatusResponse"`
}

type GetPolicyResponse struct {
	PolicyID string `xml:"PolicyID"`
	Status   string `xml:"Status"`
	Plan     string `xml:"Plan"`
	State    string `xml:"State"`
	Active   bool   `xml:"Active"`
}

// MockSOAPERP simula um ERP legado SOAP com falhas configuráveis para testes.
type MockSOAPERP struct {
	Server       *httptest.Server
	mu           sync.Mutex
	failFirstN   int
	alwaysFail   bool
	delay        time.Duration
	hits         atomic.Int32
	lastIdempKey string
}

func NewMockSOAPERP() *MockSOAPERP {
	m := &MockSOAPERP{}
	policies := map[string]GetPolicyResponse{
		"POL-SP-2026-001": {PolicyID: "POL-SP-2026-001", Status: "ATIVA", Plan: "AUTO_COMPLETO", State: "SP", Active: true},
		"POL-RJ-2026-002": {PolicyID: "POL-RJ-2026-002", Status: "SUSPENSA_INADIMPLENCIA", Plan: "AUTO_BASICO", State: "RJ", Active: false},
		"POL-MG-2026-003": {PolicyID: "POL-MG-2026-003", Status: "ATIVA", Plan: "AUTO_PREMIUM", State: "MG", Active: true},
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
			http.Error(w, "<Fault><faultstring>ERP Legacy Internal Error</faultstring></Fault>", http.StatusInternalServerError)
			return
		}

		raw, err := io.ReadAll(r.Body)
		if err != nil {
			http.Error(w, "read error", http.StatusBadRequest)
			return
		}
		var req SOAPEnvelopeReq
		if err := xml.Unmarshal(raw, &req); err != nil {
			http.Error(w, "invalid soap xml", http.StatusBadRequest)
			return
		}

		pol, ok := policies[req.Body.GetPolicy.PolicyID]
		if !ok {
			http.Error(w, "<Fault><faultstring>Policy Not Found</faultstring></Fault>", http.StatusNotFound)
			return
		}

		resp := SOAPEnvelopeResp{
			Body: SOAPBodyResp{PolicyResp: pol},
		}
		w.Header().Set("Content-Type", "application/soap+xml; charset=utf-8")
		out, _ := xml.Marshal(resp)
		fmt.Fprintf(w, "%s%s", xml.Header, string(out))
	}))

	return m
}

func (m *MockSOAPERP) SetDelay(d time.Duration) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.delay = d
}

func (m *MockSOAPERP) SetFailFirstN(n int) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.failFirstN = n
}

func (m *MockSOAPERP) SetAlwaysFail(v bool) {
	m.mu.Lock()
	defer m.mu.Unlock()
	m.alwaysFail = v
}

func (m *MockSOAPERP) Hits() int {
	return int(m.hits.Load())
}

func (m *MockSOAPERP) LastIdempotencyKey() string {
	m.mu.Lock()
	defer m.mu.Unlock()
	return m.lastIdempKey
}

func (m *MockSOAPERP) Close() {
	m.Server.Close()
}
