const { renderVue } = require("./vue-portal");
const { renderAngular } = require("./angular-render");

async function main() {
  const vue = await renderVue();
  const vueOpen = await renderVue("aberta");
  const vueEmpty = await renderVue("fechada");
  delete process.env.CASE_FILTER;
  const angular = await renderAngular();
  process.env.CASE_FILTER = "aberta";
  const angularOpen = await renderAngular();
  process.env.CASE_FILTER = "fechada";
  const angularEmpty = await renderAngular();

  for (const html of [vue, angular]) {
    if (!html.includes("DSP-001") || !html.includes("DSP-002")) throw new Error("caso ausente");
  }
  for (const html of [vueOpen, angularOpen]) {
    if (!html.includes("DSP-001") || html.includes("DSP-002")) throw new Error("filtro falhou");
  }
  for (const html of [vueEmpty, angularEmpty]) {
    if (!html.includes("nenhum caso")) throw new Error("estado vazio ausente");
  }
  console.log("vue_angular_ok");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
