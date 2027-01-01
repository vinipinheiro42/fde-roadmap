const { createSSRApp } = require("vue");
const { renderToString } = require("vue/server-renderer");

const cases = [
  { id: "DSP-001", status: "aberta" },
  { id: "DSP-002", status: "em_analise" },
];

async function renderVue() {
  const app = createSSRApp({
    data: () => ({ cases }),
    template: '<ul><li v-for="item in cases" :key="item.id">{{ item.id }} {{ item.status }}</li></ul>',
  });
  return renderToString(app);
}

module.exports = { renderVue };
