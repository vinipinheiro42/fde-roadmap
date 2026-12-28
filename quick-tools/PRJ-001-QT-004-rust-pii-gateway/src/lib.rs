use std::sync::atomic::{AtomicU64, Ordering};
use std::time::Instant;

static TRACE_SEQ: AtomicU64 = AtomicU64::new(1);

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct PiiAuditReport {
    pub trace_id: String,
    pub cpf_count: usize,
    pub email_count: usize,
    pub phone_count: usize,
    pub card_count: usize,
    pub total_redacted: usize,
    pub latency_us: u128,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct RedactionResult {
    pub redacted_text: String,
    pub audit: PiiAuditReport,
}

fn next_trace_id() -> String {
    let seq = TRACE_SEQ.fetch_add(1, Ordering::Relaxed);
    format!("trc-pii-{:06}", seq)
}

/// Redige CPF, cartao (16 digitos), e-mail e telefone brasileiro antes de o payload
/// sair da VPC do cliente. Nunca grava PII crua no PiiAuditReport.
pub fn redact_pii(input: &str) -> RedactionResult {
    let started = Instant::now();
    let bytes = input.as_bytes();
    let len = bytes.len();

    let mut out = String::with_capacity(len);
    let mut i = 0;

    let mut cpf_count = 0;
    let mut email_count = 0;
    let mut phone_count = 0;
    let mut card_count = 0;

    while i < len {
        // 1. CPF formatado: NNN.NNN.NNN-NN (14 bytes)
        if let Some(end) = match_cpf(bytes, i) {
            out.push_str("[CPF_REDACTED]");
            cpf_count += 1;
            i = end;
            continue;
        }

        // 2. Cartao de credito: 16 digitos (continuos ou grupos de 4 com espaco/hifen)
        if let Some(end) = match_card(bytes, i) {
            out.push_str("[CARD_REDACTED]");
            card_count += 1;
            i = end;
            continue;
        }

        // 3. E-mail: local@domain.tld
        if let Some(end) = match_email(bytes, i) {
            out.push_str("[EMAIL_REDACTED]");
            email_count += 1;
            i = end;
            continue;
        }

        // 4. Telefone brasileiro: (+55 )?(XX) 9XXXX-XXXX ou XX 9XXXX-XXXX
        if let Some(end) = match_br_phone(bytes, i) {
            out.push_str("[PHONE_REDACTED]");
            phone_count += 1;
            i = end;
            continue;
        }

        // Avanca um caractere UTF-8 valido
        let ch = input[i..].chars().next().unwrap();
        out.push(ch);
        i += ch.len_utf8();
    }

    let latency_us = started.elapsed().as_micros();
    let total_redacted = cpf_count + email_count + phone_count + card_count;

    RedactionResult {
        redacted_text: out,
        audit: PiiAuditReport {
            trace_id: next_trace_id(),
            cpf_count,
            email_count,
            phone_count,
            card_count,
            total_redacted,
            latency_us,
        },
    }
}

fn is_boundary_before(b: &[u8], idx: usize) -> bool {
    if idx == 0 {
        return true;
    }
    !b[idx - 1].is_ascii_alphanumeric()
}

fn is_boundary_after(b: &[u8], idx: usize) -> bool {
    if idx >= b.len() {
        return true;
    }
    !b[idx].is_ascii_alphanumeric()
}

fn match_cpf(b: &[u8], i: usize) -> Option<usize> {
    if !is_boundary_before(b, i) || i + 14 > b.len() {
        return None;
    }
    let s = &b[i..i + 14];
    let ok = s[0].is_ascii_digit()
        && s[1].is_ascii_digit()
        && s[2].is_ascii_digit()
        && s[3] == b'.'
        && s[4].is_ascii_digit()
        && s[5].is_ascii_digit()
        && s[6].is_ascii_digit()
        && s[7] == b'.'
        && s[8].is_ascii_digit()
        && s[9].is_ascii_digit()
        && s[10].is_ascii_digit()
        && s[11] == b'-'
        && s[12].is_ascii_digit()
        && s[13].is_ascii_digit();
    if ok && is_boundary_after(b, i + 14) {
        Some(i + 14)
    } else {
        None
    }
}

fn match_card(b: &[u8], i: usize) -> Option<usize> {
    if !is_boundary_before(b, i) || !b[i].is_ascii_digit() {
        return None;
    }
    // Caso 1: 4 grupos de 4 digitos separados por espaco ou hifen (19 bytes)
    if i + 19 <= b.len() {
        let sep = b[i + 4];
        if (sep == b' ' || sep == b'-') && b[i + 9] == sep && b[i + 14] == sep {
            let groups = [
                &b[i..i + 4],
                &b[i + 5..i + 9],
                &b[i + 10..i + 14],
                &b[i + 15..i + 19],
            ];
            if groups.iter().all(|g| g.iter().all(|c| c.is_ascii_digit()))
                && is_boundary_after(b, i + 19)
            {
                return Some(i + 19);
            }
        }
    }
    // Caso 2: 16 digitos seguidos
    if i + 16 <= b.len()
        && b[i..i + 16].iter().all(|c| c.is_ascii_digit())
        && is_boundary_after(b, i + 16)
    {
        return Some(i + 16);
    }
    None
}

fn is_email_local(c: u8) -> bool {
    c.is_ascii_alphanumeric() || matches!(c, b'.' | b'_' | b'-' | b'+')
}

fn is_email_domain(c: u8) -> bool {
    c.is_ascii_alphanumeric() || matches!(c, b'.' | b'-')
}

fn match_email(b: &[u8], i: usize) -> Option<usize> {
    if !is_boundary_before(b, i) || !b[i].is_ascii_alphanumeric() {
        return None;
    }
    let mut j = i;
    while j < b.len() && is_email_local(b[j]) {
        j += 1;
    }
    if j == i || j >= b.len() || b[j] != b'@' {
        return None;
    }
    let at_pos = j;
    j += 1;
    let domain_start = j;
    let mut has_dot = false;
    while j < b.len() && is_email_domain(b[j]) {
        if b[j] == b'.' {
            has_dot = true;
        }
        j += 1;
    }
    // Remove ponto final de frase, se houver
    while j > domain_start && b[j - 1] == b'.' {
        j -= 1;
    }
    if has_dot && j > at_pos + 3 && b[domain_start..j].contains(&b'.') {
        Some(j)
    } else {
        None
    }
}

fn match_br_phone(b: &[u8], i: usize) -> Option<usize> {
    if !is_boundary_before(b, i) {
        return None;
    }
    let mut j = i;

    // Prefixo opcional +55 seguido de espaco
    if j + 4 <= b.len() && &b[j..j + 3] == b"+55" && b[j + 3] == b' ' {
        j += 4;
    }

    // DDD: (11) ou 11
    if j + 4 <= b.len()
        && b[j] == b'('
        && b[j + 1].is_ascii_digit()
        && b[j + 2].is_ascii_digit()
        && b[j + 3] == b')'
    {
        j += 4;
        if j < b.len() && b[j] == b' ' {
            j += 1;
        }
    } else if j + 3 <= b.len()
        && b[j].is_ascii_digit()
        && b[j + 1].is_ascii_digit()
        && b[j + 2] == b' '
    {
        j += 3;
    } else {
        return None;
    }

    // Numero: 9XXXX-XXXX (10 bytes) ou XXXX-XXXX (9 bytes)
    let first_digits_start = j;
    while j < b.len() && b[j].is_ascii_digit() {
        j += 1;
    }
    let first_len = j - first_digits_start;
    if !(first_len == 4 || first_len == 5) || j >= b.len() || b[j] != b'-' {
        return None;
    }
    j += 1;

    if j + 4 <= b.len()
        && b[j..j + 4].iter().all(|c| c.is_ascii_digit())
        && is_boundary_after(b, j + 4)
    {
        Some(j + 4)
    } else {
        None
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_redacts_all_pii_types_without_leaking_raw_values() {
        let raw = "Segurado CPF 123.456.789-00, e-mail maria.silva@exemplo.com.br,                    telefone (11) 98765-4321, cartao 4532 1100 9988 7766.";
        let res = redact_pii(raw);

        assert!(res.redacted_text.contains("[CPF_REDACTED]"));
        assert!(res.redacted_text.contains("[EMAIL_REDACTED]"));
        assert!(res.redacted_text.contains("[PHONE_REDACTED]"));
        assert!(res.redacted_text.contains("[CARD_REDACTED]"));

        // Zero PII crua sobrevivendo na saida
        for secret in [
            "123.456.789-00",
            "maria.silva@exemplo.com.br",
            "98765-4321",
            "4532 1100 9988 7766",
        ] {
            assert!(!res.redacted_text.contains(secret), "leaked: {}", secret);
        }

        assert_eq!(res.audit.cpf_count, 1);
        assert_eq!(res.audit.email_count, 1);
        assert_eq!(res.audit.phone_count, 1);
        assert_eq!(res.audit.card_count, 1);
        assert_eq!(res.audit.total_redacted, 4);
    }

    #[test]
    fn test_preserves_non_pii_business_identifiers() {
        let raw = "Apolice POL-SP-2026-001 com reserva de R$ 14.250,50 referente ao Art. 4.2.";
        let res = redact_pii(raw);

        assert_eq!(res.redacted_text, raw);
        assert_eq!(res.audit.total_redacted, 0);
    }

    #[test]
    fn test_audit_trail_generates_unique_trace_ids() {
        let r1 = redact_pii("CPF 111.222.333-44");
        let r2 = redact_pii("CPF 555.666.777-88");

        assert!(r1.audit.trace_id.starts_with("trc-pii-"));
        assert_ne!(r1.audit.trace_id, r2.audit.trace_id);
        assert_eq!(r1.audit.cpf_count, 1);
    }

    #[test]
    fn test_sub_millisecond_latency_on_realistic_payload() {
        let payload = "Atendimento apolice POL-RJ-2026-002 | Cliente CPF 987.654.321-10 |                        Contato +55 21 99123-4567 | Email joao.costa@segurado.com |                        Cartao 5412-7500-8899-1122 | Sinistro CLM-RJ-201 aberto em 2026-10-19.";
        let res = redact_pii(payload);

        assert_eq!(res.audit.total_redacted, 4);
        assert!(
            res.audit.latency_us < 1000,
            "expected < 1000us, got {}us",
            res.audit.latency_us
        );
        println!(
            "BENCH_PII_GATEWAY trace_id={} total_redacted={} latency_us={}",
            res.audit.trace_id, res.audit.total_redacted, res.audit.latency_us
        );
    }
}
