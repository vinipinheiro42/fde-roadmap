package main

import (
	"context"
	"database/sql"
	"encoding/json"
	"fmt"
	"net/http"
	"os"

	_ "github.com/lib/pq"
)

type Case struct {
	ID     string `json:"id"`
	Status string `json:"status"`
}

func casesFor(tenant string) ([]Case, error) {
	db, err := sql.Open("postgres", "postgres://case_app:case_app@127.0.0.1:5432/sharing?sslmode=disable")
	if err != nil {
		return nil, err
	}
	defer db.Close()
	conn, err := db.Conn(context.Background())
	if err != nil {
		return nil, err
	}
	defer conn.Close()
	if _, err := conn.ExecContext(context.Background(), "select set_config('app.tenant', $1, false)", tenant); err != nil {
		return nil, err
	}
	rows, err := conn.QueryContext(context.Background(), "select case_id, status from tenant_cases order by case_id")
	if err != nil {
		return nil, err
	}
	defer rows.Close()
	var out []Case
	for rows.Next() {
		var item Case
		if err := rows.Scan(&item.ID, &item.Status); err != nil {
			return nil, err
		}
		out = append(out, item)
	}
	return out, rows.Err()
}

func main() {
	http.HandleFunc("/cases", func(w http.ResponseWriter, r *http.Request) {
		tenant := r.URL.Query().Get("tenant")
		items, err := casesFor(tenant)
		if err != nil {
			http.Error(w, err.Error(), 500)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(items)
	})
	http.HandleFunc("/events", func(w http.ResponseWriter, r *http.Request) {
		tenant := r.URL.Query().Get("tenant")
		items, err := casesFor(tenant)
		if err != nil {
			http.Error(w, err.Error(), 500)
			return
		}
		w.Header().Set("Content-Type", "text/event-stream")
		payload, _ := json.Marshal(items)
		fmt.Fprintf(w, "data: %s\n\n", payload)
	})
	addr := ":8094"
	if port := os.Getenv("PORT"); port != "" {
		addr = ":" + port
	}
	http.ListenAndServe(addr, nil)
}
