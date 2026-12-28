use rust_pii_gateway::redact_pii;
use std::env;
use std::io::{self, Read};

fn escape_json(s: &str) -> String {
    let mut out = String::with_capacity(s.len());
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c => out.push(c),
        }
    }
    out
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.iter().any(|a| a == "--stdin") {
        let mut buf = String::new();
        io::stdin().read_to_string(&mut buf).expect("failed to read stdin");
        let res = redact_pii(&buf);
        println!(
            "{{\"redacted_text\":\"{}\",\"audit\":{{\"trace_id\":\"{}\",\"cpf\":{},\"email\":{},\"phone\":{},\"card\":{},\"total\":{},\"latency_us\":{}}}}}",
            escape_json(&res.redacted_text),
            res.audit.trace_id,
            res.audit.cpf_count,
            res.audit.email_count,
            res.audit.phone_count,
            res.audit.card_count,
            res.audit.total_redacted,
            res.audit.latency_us
        );
        return;
    }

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
