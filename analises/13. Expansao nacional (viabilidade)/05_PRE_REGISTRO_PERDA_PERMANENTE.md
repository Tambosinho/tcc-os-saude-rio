# Pré-registro: a saída na troca é perda permanente para a ESF?

Data: 22/11/2026 (UTC), antes de calcular as medidas abaixo.

## Medidas (célula unidade × mês, com base no estoque em t−1)
- **y_esf6 / y_esf12:** proporção do estoque que sai da unidade em t e está em alguma unidade de ESF do país (inclusive o Rio e a própria unidade) em t+6 / t+12.
- **y_fora6 / y_fora12:** proporção do estoque que sai da unidade em t e está ausente de toda a ESF do país em t+6 / t+12.
- As duas medidas somam y1 (saída total) para cada horizonte.
- Células sem t+6 (ou t+12) disponível são excluídas da respectiva regressão.

## Modelo
O da bateria: J, P3, B− e B+; efeitos fixos de unidade e de mês; peso = estoque; erro por município. Amostras principais T→T, P→T e T→P.

## Critério
- **"Parte da perda é permanente para a ESF":** J(y_fora12) > 0 com p < 0,05.
- **Relatado:** a proporção J(y_fora12) / [J(y_fora12) + J(y_esf12)], que é a parte do excesso de saída que, um ano depois, não está em nenhuma ESF do país. Idem para 6 meses.
