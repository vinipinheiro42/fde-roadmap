const { createElement } = require("react");
const { renderToString } = require("react-dom/server");

function Portal({ cases }) {
  return createElement(
    "ul",
    null,
    cases.map((item) => createElement("li", { key: item.id }, item.id + " " + item.status)),
  );
}

const html = renderToString(createElement(Portal, { cases: [{ id: "DSP-B1", status: "aberta" }] }));
if (!html.includes("DSP-B1")) throw new Error("caso ausente");
if (html.includes("DSP-S1")) throw new Error("vazou outro tenant");
console.log("react_portal_ok");
