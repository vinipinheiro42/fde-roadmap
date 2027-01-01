import * as http from "node:http";

const cases = [
  { id: "DSP-2026-001", status: "UNDER_REVIEW" },
  { id: "DSP-2026-002", status: "WAITING_DOCS" },
];

export function createServer() {
  return http.createServer((req, res) => {
    if (req.url === "/api/cases") {
      res.writeHead(200, { "Content-Type": "application/json" });
      res.end(JSON.stringify({ cases }));
      return;
    }
    res.writeHead(404);
    res.end();
  });
}

if (require.main === module) {
  createServer().listen(8096, "127.0.0.1");
}
