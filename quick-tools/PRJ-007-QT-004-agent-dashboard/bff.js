const http = require("http");
const metrics = { sessions: 12, containment: 0.67, escalation: 0.33, p95_ms: 180 };

const server = http.createServer((req, res) => {
  if (req.url === "/metrics") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(metrics));
    return;
  }
  res.writeHead(404);
  res.end();
});

if (require.main === module) {
  server.listen(8095, "127.0.0.1");
}

module.exports = { metrics };
