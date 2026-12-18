# MÉTODO DECLARADO (EXPLORATÓRIO) — ORDEM DA TRANSIÇÃO: ABSORVER ANTES DE RESCINDIR

**Natureza: exploratório.** A hipótese nasceu dos próprios dados. Os excessos por troca e as datas de rescisão da RioSaúde em 2021 já eram conhecidos. Este documento fixa a medida antes de calculá-la para todas as trocas mensuráveis, para evitar ajuste caso a caso.

## Medidas por troca
- **Mês de absorção (A):** primeiro k ≥ −1 em que menos de 50% dos médicos e enfermeiros ESF presentes em s−1 nas unidades da AP, e ainda registrados na AP, estão com o empregador antigo. O empregador antigo é a raiz modal em s−1. Fonte: tbCargaHoraria.
- **Mês de rescisão (Rk):** mês de competência com o maior número de pessoas rescindidas no contrato que sai, entre k = −3 e k = +6. Fonte: OSINFO, pasta 15.
- **Ordem:** L = Rk − A.
  - L ≥ 1: a rescisão vem depois da absorção ("absorver antes").
  - L ≤ 0: a rescisão vem junto com a absorção ou antes dela.
- **Trocas mensuráveis:** as OS que lançam a rescisão por pessoa (Viva Rio, Gnosis, FAS/CEPP, RioSaúde). São 11 trocas, com 3.3/2020 fora da lista de 20.
- **Desfecho:** excesso de saída por unidade (o mesmo do R1), agregado por troca e ponderado pelo estoque.

## Leitura prevista (sem teste formal, porque n é pequeno)
- Excesso médio para L ≥ 2, para L = 1 e para L ≤ 0.
- Correlação de Spearman entre L e o excesso.
- Contraste dentro da RioSaúde (as 5 saídas de 2021), para manter fixo o empregador que sai.
