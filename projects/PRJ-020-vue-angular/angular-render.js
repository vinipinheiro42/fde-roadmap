require("@angular/compiler");
require("zone.js/node");
const { renderApplication, provideServerRendering } = require("@angular/platform-server");
const { bootstrapApplication } = require("@angular/platform-browser");
async function renderAngular() {
  const modulePath = require.resolve("./dist/cases.component");
  delete require.cache[modulePath];
  const { CasesComponent } = require("./dist/cases.component");
  return renderApplication(
    () => bootstrapApplication(CasesComponent, { providers: [provideServerRendering()] }),
    { document: "<html><body><app-cases></app-cases></body></html>" },
  );
}

module.exports = { renderAngular };
