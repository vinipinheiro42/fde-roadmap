package main

import "testing"

func TestRLSHidesTheOtherTenant(t *testing.T) {
	bank, err := casesFor("banco-lab")
	if err != nil {
		t.Fatal(err)
	}
	insurer, err := casesFor("seguradora-lab")
	if err != nil {
		t.Fatal(err)
	}
	if len(bank) != 1 || bank[0].ID != "DSP-B1" {
		t.Fatalf("banco: %+v", bank)
	}
	if len(insurer) != 1 || insurer[0].ID != "DSP-S1" {
		t.Fatalf("seguradora: %+v", insurer)
	}
}
