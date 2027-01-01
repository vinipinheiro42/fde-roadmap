const { createServer } = require("./server.js");
const React = require("react");
const { renderToString } = require("react-dom/server");
const { Portal } = require("./react-portal.js");
const { renderVue } = require("./vue-portal.js");

async function main() {
  const server = createServer();
  await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
  const { port } = server.address();
  const response = await fetch("http://127.0.0.1:" + port + "/api/cases");
  const body = await response.json();
  if (body.cases.length !== 2) throw new Error("api");

  const reactHtml = renderToString(React.createElement(Portal, { cases: body.cases }));
  if (!reactHtml.includes("UNDER_REVIEW")) throw new Error("react");

  const vueHtml = await renderVue(body.cases);
  if (!vueHtml.includes("WAITING_DOCS")) throw new Error("vue");

  server.close();
  console.log("portal_ok");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
