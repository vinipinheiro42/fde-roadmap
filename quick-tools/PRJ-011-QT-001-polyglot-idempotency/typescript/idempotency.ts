export function applyOnce(seen: Set<string>, key: string): boolean {
  if (seen.has(key)) return false;
  seen.add(key);
  return true;
}

const seen = new Set<string>();
if (!applyOnce(seen, "k1") || applyOnce(seen, "k1")) {
  throw new Error("idempotency");
}
console.log("typescript_ok");
