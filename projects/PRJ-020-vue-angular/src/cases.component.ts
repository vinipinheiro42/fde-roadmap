import { Component } from "@angular/core";
import { NgFor } from "@angular/common";

@Component({
  selector: "app-cases",
  standalone: true,
  imports: [NgFor],
  template: `<ul><li *ngFor="let item of cases">{{ item.id }} {{ item.status }}</li></ul>`,
})
export class CasesComponent {
  cases = [
    { id: "DSP-001", status: "aberta" },
    { id: "DSP-002", status: "em_analise" },
  ];
}
