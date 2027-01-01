# Criterios de sucesso

| ID | Criterio | Como medir |
| --- | --- | --- |
| SC-01 | Atendente recebe status, transacoes e politica em uma resposta | teste `test_unified_answer_includes_status_transactions_and_policy` |
| SC-02 | Legado fora do ar nao gera status inventado | teste `test_legacy_down_does_not_invent_status` |
| SC-03 | Atendente nao ve carteira alheia | teste `test_attendant_cannot_see_other_portfolio` |
| SC-04 | Logs de teste sem CPF, e-mail, telefone ou cartao em claro | teste `test_logs_redact_pii` |
| SC-05 | Pergunta "e fraude?" usa o kind gravado no legado | testes de fraude comercial e nao reconhecida |
| SC-06 | Segundo cliente sobe so com outra configuracao | `PRJ-002-QT-005` e gerador com prefixo `SER` |
