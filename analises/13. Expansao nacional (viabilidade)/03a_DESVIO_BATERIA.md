# Desvio declarado em relação a 03_PRE_REGISTRO_BATERIA_NACIONAL.md

Data: 22/11/2026 (UTC). O desvio foi identificado na primeira execução, antes de qualquer interpretação.

## Problema
- O registro restringia as unidades tratadas aos meses de −12 a +12. Nesses meses, os indicadores J, P3, B− e B+ somam 1 em toda linha tratada.
- Essa soma é perfeitamente colinear com o efeito fixo de unidade, e os coeficientes ficam não identificados.
- Sinais na primeira execução:
  - erros-padrão inválidos;
  - P3 mudando de sinal só porque J foi dividido em categorias.
- Os números dessa execução foram descartados.

## Correção
- Os meses das unidades tratadas fora de [−12, +12] são mantidos como referência, como no modelo mensal do Rio, em que os meses fora das janelas eram a base.
- Saem os meses a até 12 de qualquer outro evento da mesma unidade.
- Nada mais muda: definições, critérios e amostras seguem iguais.
