use rust_pii_gateway::redact_pii;

fn main() {
    let sample = "Apolice POL-SP-2026-001 | CPF 123.456.789-00 | Email ana.cliente@exemplo.com | Tel (11) 98765-4321 | Cartao 4532 1100 9988 7766";
    let res = redact_pii(sample);
    println!("REDACTED: {}", res.redacted_text);
    println!(
        "AUDIT: {{\"trace_id\":\"{}\",\"cpf\":{},\"email\":{},\"phone\":{},\"card\":{},\"total\":{},\"latency_us\":{}}}",
        res.audit.trace_id,
        res.audit.cpf_count,
        res.audit.email_count,
        res.audit.phone_count,
        res.audit.card_count,
        res.audit.total_redacted,
        res.audit.latency_us
    );
}
