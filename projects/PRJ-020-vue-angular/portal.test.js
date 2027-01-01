const { renderVue } = require("./vue-portal");
const { renderAngular } = require("./angular-render");

async function main() {
  const vue = await renderVue();
  const angular = await renderAngular();
  for (const html of [vue, angular]) {
    if (!html.includes("DSP-001") || !html.includes("DSP-002")) {
      throw new Error("caso ausente");
    }
  }
  console.log("vue_angular_ok");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
