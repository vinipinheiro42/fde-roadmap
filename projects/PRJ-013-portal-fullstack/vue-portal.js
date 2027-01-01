const { createSSRApp } = require("vue");
const { renderToString } = require("vue/server-renderer");

async function renderVue(cases) {
  const app = createSSRApp({
    data: () => ({ cases }),
    template: "<ul><li v-for=\"item in cases\" :key=\"item.id\">{{ item.id }} {{ item.status }}</li></ul>",
  });
  return renderToString(app);
}

module.exports = { renderVue };
