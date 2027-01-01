# PRJ-018 — Edge e offline (N5)

O posto grava a contestacao numa fila local. Sem rede, nada sobe. Com rede, cada `event_id` sobe uma vez.

Se o mesmo id chega com outro payload, a fila marca conflito e nao sincroniza esse item. Cada envio incrementa `attempts`.

Nao ha dispositivo de borda real. O teste usa um arquivo local.
