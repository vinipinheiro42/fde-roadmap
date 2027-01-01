use std::collections::HashSet;

fn apply_once(seen: &mut HashSet<String>, key: &str) -> bool {
    seen.insert(key.to_string())
}

fn main() {
    let mut seen = HashSet::new();
    if !apply_once(&mut seen, "k1") || apply_once(&mut seen, "k1") {
        panic!("idempotency");
    }
    println!("rust_ok");
}
