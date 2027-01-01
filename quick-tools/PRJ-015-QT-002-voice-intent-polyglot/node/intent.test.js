const { intent } = require("./intent");

if (intent("quero contestar") !== "contestacao") throw new Error("contestacao");
if (intent("qual o saldo") !== "saldo") throw new Error("saldo");
if (intent("oi") !== "humano") throw new Error("humano");
console.log("node_intent_ok");
