# PRJ-001-QT-007 — Runner Formal de UAT & Sign-off (Python)

Executa **9 critérios formais de aceite (UAT)** ponta a ponta mapeados para os **3 sign-offs obrigatórios** da seguradora:

1. **Diretoria de Sinistros (Negócio / Operações)**
2. **Jurídico / Compliance / LGPD**
3. **TI / Infraestrutura / CISO**

## Como rodar

```bash
python3 uat_runner.py
pytest -v
```

Gera automaticamente `uat_signoff_report.json` e `UAT_SIGNOFF_REPORT.md`.
