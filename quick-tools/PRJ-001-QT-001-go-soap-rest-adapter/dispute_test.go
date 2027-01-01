package soapadapter

import (
	"context"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"
)

func TestDisputeStatus_SuccessAndKind(t *testing.T) {
	legacy := NewMockSOAPDisputes()
	defer legacy.Close()

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     legacy.Server.URL,
		Timeout:          800 * time.Millisecond,
		MaxRetries:       2,
		BaseBackoff:      10 * time.Millisecond,
		FailureThreshold: 3,
		ResetTimeout:     5 * time.Second,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/disputes/DSP-2026-001", nil)
	req.Header.Set("X-Idempotency-Key", "dsp-001")
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rec.Code, rec.Body.String())
	}

	var dto DisputeDTO
	if err := json.Unmarshal(rec.Body.Bytes(), &dto); err != nil {
		t.Fatalf("invalid json: %v", err)
	}
	if dto.Status != "UNDER_REVIEW" || dto.Kind != "FRAUD_UNAUTHORIZED" {
		t.Fatalf("unexpected dispute dto: %+v", dto)
	}
}

func TestDisputeStatus_TimeoutFallbackDoesNotInventStatus(t *testing.T) {
	legacy := NewMockSOAPDisputes()
	defer legacy.Close()
	legacy.SetDelay(200 * time.Millisecond)

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     legacy.Server.URL,
		Timeout:          30 * time.Millisecond,
		MaxRetries:       1,
		BaseBackoff:      5 * time.Millisecond,
		FailureThreshold: 3,
		ResetTimeout:     5 * time.Second,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/disputes/DSP-2026-001", nil)
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)

	if rec.Code != http.StatusServiceUnavailable {
		t.Fatalf("expected 503, got %d: %s", rec.Code, rec.Body.String())
	}
	var fb DisputeFallbackDTO
	if err := json.Unmarshal(rec.Body.Bytes(), &fb); err != nil {
		t.Fatalf("invalid json: %v", err)
	}
	if !fb.Fallback {
		t.Fatalf("expected fallback, got %+v", fb)
	}
}

func TestDisputeStatus_RetryThenSuccess(t *testing.T) {
	legacy := NewMockSOAPDisputes()
	defer legacy.Close()
	legacy.SetFailFirstN(1)

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     legacy.Server.URL,
		Timeout:          800 * time.Millisecond,
		MaxRetries:       2,
		BaseBackoff:      5 * time.Millisecond,
		FailureThreshold: 5,
		ResetTimeout:     5 * time.Second,
	})

	dto, err := adapter.GetDisputeStatus(context.Background(), "DSP-2026-002", "retry-1")
	if err != nil {
		t.Fatalf("expected success after retry, got %v", err)
	}
	if dto.Kind != "COMMERCIAL" || dto.Attempts < 2 {
		t.Fatalf("unexpected dto after retry: %+v", dto)
	}
}

func TestPolicyEndpointStillWorksAfterDisputeExtension(t *testing.T) {
	erp := NewMockSOAPERP()
	defer erp.Close()

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint: erp.Server.URL,
		Timeout:      800 * time.Millisecond,
		MaxRetries:   1,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-SP-2026-001", nil)
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)
	if rec.Code != http.StatusOK {
		t.Fatalf("policy endpoint broken: %d %s", rec.Code, rec.Body.String())
	}
}
