require("@angular/compiler");
require("zone.js/node");
const { renderApplication, provideServerRendering } = require("@angular/platform-server");
const { bootstrapApplication } = require("@angular/platform-browser");
const { CasesComponent } = require("./dist/cases.component");

async function renderAngular() {
  return renderApplication(
    () => bootstrapApplication(CasesComponent, { providers: [provideServerRendering()] }),
    { document: "<html><body><app-cases></app-cases></body></html>" },
  );
}

module.exports = { renderAngular };
