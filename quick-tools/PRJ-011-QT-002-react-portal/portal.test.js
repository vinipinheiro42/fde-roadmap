const React = require("react");
const { renderToString } = require("react-dom/server");

const html = renderToString(React.createElement("h1", null, "Portal do atendente"));
if (!html.includes("Portal do atendente")) {
  throw new Error("render");
}
console.log("react_render_ok");
