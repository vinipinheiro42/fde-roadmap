package main

import (
	"fmt"
	"strings"
)

func intent(text string) string {
	lowered := strings.ToLower(text)
	if strings.Contains(lowered, "contest") {
		return "contestacao"
	}
	if strings.Contains(lowered, "saldo") {
		return "saldo"
	}
	return "humano"
}

func main() {
	if intent("quero contestar") != "contestacao" || intent("qual o saldo") != "saldo" || intent("oi") != "humano" {
		panic("intent")
	}
	fmt.Println("go_intent_ok")
}
