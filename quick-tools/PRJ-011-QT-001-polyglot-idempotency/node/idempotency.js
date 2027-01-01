function applyOnce(seen, key) {
  if (seen.has(key)) return false;
  seen.add(key);
  return true;
}

module.exports = { applyOnce };
