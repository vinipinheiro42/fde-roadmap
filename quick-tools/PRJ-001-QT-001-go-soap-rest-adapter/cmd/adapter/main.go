package main

import (
	"log"
	"net/http"
	"os"
	"time"

	soapadapter "seguradora/soap-adapter"
)

func main() {
	endpoint := os.Getenv("SOAP_ENDPOINT")
	if endpoint == "" {
		endpoint = "http://127.0.0.1:8090/soap"
	}
	listen := os.Getenv("LISTEN_ADDR")
	if listen == "" {
		listen = "127.0.0.1:8081"
	}

	adapter := soapadapter.NewRESTToSOAPAdapter(soapadapter.AdapterConfig{
		SOAPEndpoint:     endpoint,
		Timeout:          800 * time.Millisecond,
		MaxRetries:       2,
		BaseBackoff:      50 * time.Millisecond,
		FailureThreshold: 3,
		ResetTimeout:     10 * time.Second,
	})

	log.Printf("adapter listening on %s -> %s", listen, endpoint)
	if err := http.ListenAndServe(listen, adapter.Handler()); err != nil {
		log.Fatal(err)
	}
}
