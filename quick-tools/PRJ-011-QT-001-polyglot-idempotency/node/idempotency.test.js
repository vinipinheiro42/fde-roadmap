const { applyOnce } = require("./idempotency");
const seen = new Set();
if (!applyOnce(seen, "k1")) throw new Error("first");
if (applyOnce(seen, "k1")) throw new Error("duplicate");
console.log("node_ok");
