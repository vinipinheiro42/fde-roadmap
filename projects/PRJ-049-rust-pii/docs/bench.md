# Benchmark

20 mil linhas sinteticas, nesta maquina.

| Implementacao | Tempo |
| --- | --- |
| Rust release, primeira medicao | 3.787 ms |
| Python `re`, primeira medicao | 20.702 ms |
| Rust release, depois do ajuste de espaco | 3.654 ms |
| Python `re`, depois do ajuste | 21.152 ms |

O numero vale so para esta execucao. Nao e um benchmark de producao.
