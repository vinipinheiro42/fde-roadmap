use std::time::Instant;

fn redact(input: &str) -> String {
    let mut out = String::with_capacity(input.len());
    let chars: Vec<char> = input.chars().collect();
    let mut i = 0;
    while i < chars.len() {
        if chars[i].is_ascii_digit() {
            let start = i;
            let mut digits = 0;
            let mut last_digit = i;
            while i < chars.len() && (chars[i].is_ascii_digit() || chars[i] == ' ' || chars[i] == '-') {
                if chars[i].is_ascii_digit() {
                    digits += 1;
                    last_digit = i;
                }
                i += 1;
            }
            if digits >= 13 && digits <= 19 {
                out.push_str("[cartao]");
                out.extend(chars[last_digit + 1..i].iter());
            } else {
                out.extend(chars[start..i].iter());
            }
            continue;
        }
        out.push(chars[i]);
        i += 1;
    }
    out
}

fn main() {
    let mut args = std::env::args();
    if args.nth(1).as_deref() == Some("--stdin") {
        let mut input = String::new();
        std::io::Read::read_to_string(&mut std::io::stdin(), &mut input).expect("stdin");
        print!("{}", redact(&input));
        return;
    }
    let sample = "cliente cartao 4111 1111 1111 1111 pedido 42";
    let redacted = redact(sample);
    if redacted.contains("4111") || !redacted.contains("[cartao]") {
        panic!("redaction failed: {redacted}");
    }
    let mut blob = String::new();
    for _ in 0..20_000 {
        blob.push_str(sample);
        blob.push('\n');
    }
    let started = Instant::now();
    let result = redact(&blob);
    let elapsed_ms = started.elapsed().as_secs_f64() * 1000.0;
    if result.matches("[cartao]").count() != 20_000 {
        panic!("benchmark count");
    }
    println!("rust_pii_ok {elapsed_ms:.3}");
}

#[cfg(test)]
mod tests {
    use super::redact;

    #[test]
    fn redacts_card_and_keeps_short_number() {
        let text = redact("cartao 4111 1111 1111 1111 pedido 42");
        assert!(!text.contains("4111"));
        assert!(text.contains("pedido 42"));
        assert!(text.contains("[cartao] pedido"));
    }
}
