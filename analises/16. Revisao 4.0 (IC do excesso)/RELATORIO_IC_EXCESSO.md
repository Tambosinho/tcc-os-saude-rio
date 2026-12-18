# Relatório: intervalo de confiança do excesso de saída em três meses

- **Protocolo:** 00_PROTOCOLO_IC_EXCESSO.md (md5 5b5a487b…, 2026-11-23T23:34:42Z), registrado antes de rodar.
- **Script:** 01. Scripts/01_ic_excesso.py.
- **Resultado:** 02. Resultados/IC_excesso.csv.

| Medida | Ponto (p.p.) | IC 95% (bootstrap por troca, 9.999 réplicas) |
|---|---|---|
| E1, excesso agregado (27,1% contra 14,6%) | +12,5 | +8,2 a +17,0 |
| E2, excesso por unidade-troca, ponderado | +12,7 | +8,4 a +17,1 |

## Leitura, pela regra registrada
- O IC de E1 exclui o zero.
- A Versão 4.0 passa a apresentar o resultado como "+12,5 p.p. (IC 95% de 8,2 a 17,0; bootstrap por troca)".
- A estimativa principal continua sendo a do painel AP-mês.

## Limitações
- O bootstrap usa 20 conglomerados.
- A base fica fixa.
