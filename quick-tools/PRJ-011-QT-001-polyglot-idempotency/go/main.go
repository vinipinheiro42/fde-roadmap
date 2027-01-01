package main

import "fmt"

func applyOnce(seen map[string]bool, key string) bool {
	if seen[key] {
		return false
	}
	seen[key] = true
	return true
}

func main() {
	seen := map[string]bool{}
	if !applyOnce(seen, "k1") || applyOnce(seen, "k1") {
		panic("idempotency")
	}
	fmt.Println("go_ok")
}
