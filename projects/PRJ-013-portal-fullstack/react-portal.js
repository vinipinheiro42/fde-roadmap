const React = require("react");

function Portal({ cases }) {
  return React.createElement(
    "ul",
    null,
    cases.map((item) => React.createElement("li", { key: item.id }, item.id + " " + item.status))
  );
}

module.exports = { Portal };
