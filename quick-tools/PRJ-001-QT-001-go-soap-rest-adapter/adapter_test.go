package soapadapter

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"
)

func TestRESTToSOAP_SuccessAndIdempotency(t *testing.T) {
	erp := NewMockSOAPERP()
	defer erp.Close()

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     erp.Server.URL,
		Timeout:          800 * time.Millisecond,
		MaxRetries:       2,
		BaseBackoff:      10 * time.Millisecond,
		FailureThreshold: 3,
		ResetTimeout:     5 * time.Second,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-SP-2026-001", nil)
	req.Header.Set("X-Idempotency-Key", "req-sp-001")
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rec.Code, rec.Body.String())
	}

	var dto PolicyDTO
	if err := json.Unmarshal(rec.Body.Bytes(), &dto); err != nil {
		t.Fatalf("invalid json: %v", err)
	}
	if dto.Status != "ATIVA" || dto.State != "SP" || !dto.Active {
		t.Fatalf("unexpected policy dto: %+v", dto)
	}
	if erp.LastIdempotencyKey() != "req-sp-001" {
		t.Fatalf("expected X-Idempotency-Key propagated to SOAP ERP, got %q", erp.LastIdempotencyKey())
	}

	// Segunda chamada com a mesma chave deve responder do cache de idempotência (sem novo hit no ERP).
	rec2 := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec2, req)
	if erp.Hits() != 1 {
		t.Fatalf("expected 1 hit on ERP due to idempotency cache, got %d", erp.Hits())
	}
}

func TestRESTToSOAP_RetryRecoversTransientFailure(t *testing.T) {
	erp := NewMockSOAPERP()
	defer erp.Close()
	erp.SetFailFirstN(2) // Falha 2x com HTTP 500 e responde 200 na 3a tentativa.

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     erp.Server.URL,
		Timeout:          800 * time.Millisecond,
		MaxRetries:       2,
		BaseBackoff:      15 * time.Millisecond,
		FailureThreshold: 5,
		ResetTimeout:     5 * time.Second,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-MG-2026-003", nil)
	req.Header.Set("X-Idempotency-Key", "req-retry-003")
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected retry recovery to 200, got %d", rec.Code)
	}
	var dto PolicyDTO
	_ = json.Unmarshal(rec.Body.Bytes(), &dto)
	if dto.Attempts != 3 || erp.Hits() != 3 {
		t.Fatalf("expected 3 attempts/hits, got attempts=%d hits=%d", dto.Attempts, erp.Hits())
	}
}

func TestRESTToSOAP_TimeoutReturnsGracefulFallback(t *testing.T) {
	erp := NewMockSOAPERP()
	defer erp.Close()
	erp.SetDelay(250 * time.Millisecond) // ERP mais lento que o timeout de 80ms.

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     erp.Server.URL,
		Timeout:          80 * time.Millisecond,
		MaxRetries:       1,
		BaseBackoff:      10 * time.Millisecond,
		FailureThreshold: 5,
		ResetTimeout:     5 * time.Second,
	})

	req := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-SP-2026-001", nil)
	rec := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec, req)

	if rec.Code != http.StatusServiceUnavailable {
		t.Fatalf("expected 503 fallback on timeout, got %d", rec.Code)
	}
	var fb FallbackDTO
	_ = json.Unmarshal(rec.Body.Bytes(), &fb)
	if !fb.Fallback {
		t.Fatalf("expected fallback=true in response: %+v", fb)
	}
}

func TestRESTToSOAP_CircuitBreakerOpensWhenLegacyDown(t *testing.T) {
	erp := NewMockSOAPERP()
	defer erp.Close()
	erp.SetAlwaysFail(true)

	adapter := NewRESTToSOAPAdapter(AdapterConfig{
		SOAPEndpoint:     erp.Server.URL,
		Timeout:          300 * time.Millisecond,
		MaxRetries:       2, // 3 tentativas = atinge threshold 3 e abre o breaker.
		BaseBackoff:      10 * time.Millisecond,
		FailureThreshold: 3,
		ResetTimeout:     30 * time.Second,
	})

	// 1a chamada consome 3 tentativas e abre o circuit breaker.
	req1 := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-RJ-2026-002", nil)
	rec1 := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec1, req1)

	if rec1.Code != http.StatusServiceUnavailable {
		t.Fatalf("expected 503, got %d", rec1.Code)
	}
	if adapter.BreakerState() != StateOpen {
		t.Fatalf("expected circuit breaker OPEN, got %s", adapter.BreakerState())
	}
	hitsAfterFirst := erp.Hits()

	// 2a chamada com breaker OPEN deve retornar fallback imediato SEM bater no ERP legado.
	req2 := httptest.NewRequest(http.MethodGet, "/v1/policies/POL-RJ-2026-002", nil)
	rec2 := httptest.NewRecorder()
	adapter.Handler().ServeHTTP(rec2, req2)

	if rec2.Code != http.StatusServiceUnavailable {
		t.Fatalf("expected 503 when circuit open, got %d", rec2.Code)
	}
	if erp.Hits() != hitsAfterFirst {
		t.Fatalf("expected ZERO extra hits on ERP while circuit is OPEN, got %d -> %d", hitsAfterFirst, erp.Hits())
	}
	var fb FallbackDTO
	_ = json.Unmarshal(rec2.Body.Bytes(), &fb)
	if !fb.Fallback || fb.BreakerState != "OPEN" {
		t.Fatalf("unexpected fallback payload: %+v", fb)
	}
}
