const { createSSRApp } = require("vue");
const { renderToString } = require("vue/server-renderer");

const cases = [
  { id: "DSP-001", status: "aberta" },
  { id: "DSP-002", status: "em_analise" },
];

async function renderVue(status = "") {
  const visible = status ? cases.filter((item) => item.status === status) : cases;
  const app = createSSRApp({
    data: () => ({ cases: visible }),
    template:
      '<p v-if="cases.length === 0">nenhum caso</p><ul v-else><li v-for="item in cases" :key="item.id">{{ item.id }} {{ item.status }}</li></ul>',
  });
  return renderToString(app);
}

module.exports = { renderVue };
