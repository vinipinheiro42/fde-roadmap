import { Component } from "@angular/core";
import { NgFor, NgIf } from "@angular/common";

@Component({
  selector: "app-cases",
  standalone: true,
  imports: [NgFor, NgIf],
  template: `
    <p *ngIf="visible.length === 0">nenhum caso</p>
    <ul *ngIf="visible.length > 0">
      <li *ngFor="let item of visible">{{ item.id }} {{ item.status }}</li>
    </ul>
  `,
})
export class CasesComponent {
  filter = process.env.CASE_FILTER ?? "";
  cases = [
    { id: "DSP-001", status: "aberta" },
    { id: "DSP-002", status: "em_analise" },
  ];

  get visible() {
    return this.filter ? this.cases.filter((item) => item.status === this.filter) : this.cases;
  }
}
