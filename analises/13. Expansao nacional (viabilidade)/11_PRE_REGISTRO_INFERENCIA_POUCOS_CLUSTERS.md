# Pré-registro: inferência com poucos municípios tratados (objeção 2 da banca)

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer estatística abaixo.

## Já visto antes do registro
- O J de E1 (2019-2024) com CR1 por município:
  - T→T +5,67 (p 0,012; 93 municípios tratados);
  - P→T +5,51 (p < 0,001; 449);
  - T→P +6,97 (p < 0,001; 209);
  - SFL→SFL +6,91 (p 0,084; 34).
- A permutação de datas (p 0,001 nos quatro) e a retirada de um município por vez no SFL.
- Nenhum bootstrap e nenhum agrupamento por UF foram calculados.

## Problema
O CR1 por município soma cerca de 5.200 clusters, mas a maioria são controles. A inferência depende dos poucos municípios tratados e pode ser otimista (MacKinnon e Webb).

## Desenho
- **Modelo:** as mesmas amostras e o mesmo modelo de E1 (25_extensao_testes.py, dados 05b), para T→T, P→T, T→P e SFL→SFL:
  - regressores J, P3, B− e B+;
  - efeitos fixos de unidade e de mês, eliminados por demeaning ponderado, como no fe_nac;
  - peso igual ao estoque em t−1.
- **Principal, WCR:** wild cluster bootstrap restrito, com H0: J = 0 imposta.
  - Pesos de Webb (6 pontos), clusters por município, 9.999 réplicas, semente 20261123.
  - Estatística: t com o erro CR1. p bicaudal = proporção de |t*| ≥ |t|.
  - Implementação no espaço já demeanado, com o algoritmo rápido por agregados de cluster (Roodman et al., 2019).
- **Secundário 1:** CR1 agrupado por UF (cerca de 26 a 27 clusters), com t(G−1).
- **Secundário 2:** WCR agrupado por UF, com pesos de Webb e 9.999 réplicas.

## Critério
- **Por amostra:** "efeito robusto a poucos clusters tratados" se J > 0 e p do WCR por município < 0,05.
- O critério é aplicado separadamente a T→T, P→T, T→P e SFL→SFL.
- Os secundários são relatados sem critério.

## Interpretação
- Se o SFL→SFL cumprir o critério, a evidência sobe de moderada para forte.
- Se o T→T não cumprir, o passo 1 do argumento perde a classificação de forte para a troca entre terceiros.
