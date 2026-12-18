# PROTOCOLO PRÉ-REGISTRADO — CUSTO DAS TROCAS EM REAIS, SEPARANDO A PARTE DA TROCA DE EMPREGADOR

É um modelo de custo, não um teste de hipótese. Todos os parâmetros, cenários e regras de atribuição foram fixados antes de qualquer cálculo de custo.

## 1 Escopo
- As 20 trocas de 2019 a 2022.
- Valores em R$ de 2025. O fator IPCA de 2021 para 2025 é 1,2528, o mesmo usado na pasta 12 (68.380 / 54.581,95).
- **Componentes:**
  - **C1, desembolso rescisório coletivo.** Só existe quando muda o empregador e é atribuído 100% a essa mudança.
  - **C2, vacância médica.** É o valor do atendimento não prestado; não é desembolso.
  - **C3, reposição dos profissionais que saem em excesso.** Recrutamento, integração e curva de aprendizado. Não há fonte brasileira verificada, por isso entra em cenários.

## 2 Parâmetros e fontes
- **Salário mensal médio (vínculos de 40 h em OS, naturezas 3999 e 3069, Rio, CBO da ESF):** RAIS Vínculos pública 2021 (PDET/MTE; arquivo RAIS_VINC_PUB_MG_ES_RJ.7z, baixado em 23/11/2026). O filtro está em 00_filtra_rais.py e não contém identificadores pessoais.

  | CBO | Salário nominal 2021 | Tempo de emprego médio |
  |---|---|---|
  | Médico ESF (225142) | R$ 16.505 | 8,1 meses |
  | Enfermeiro ESF (223565) | R$ 6.051 | 8,4 meses |
  | Técnico de enfermagem ESF (322245) | R$ 2.384 | 8,5 meses |
  | ACS (515105) | R$ 1.707 | 32,7 meses |

- **Custo do empregador:** salário × 1,23636 (total de provisões da planilha 2021, relatório da pasta 08). É um piso: não inclui encargos patronais que possam existir além das provisões.
- **Alíquotas rescisórias (planilha 2021):** 4,00% da folha (só a multa do FGTS; cenário baixo) e 7,06% (todos os itens ligados à demissão; cenário alto).
- **Estoque por CBO:** PF Rio, nas unidades ESF da AP em s−1. Inclui médico, enfermeiro, técnico e ACS; exclui residentes.
- **Tempo no empregador que sai (T):**
  - cenário baixo: T = mín(tempo médio RAIS da CBO, D);
  - cenário alto: T = mín(D, 60);
  - D é o número de meses desde que o empregador que sai assumiu a AP, conforme a cronologia de contratos (contratos_gestao_aps_por_ap.md), considerando que renovação com a mesma OS não interrompe o vínculo.

  | Troca | D (meses) |
  |---|---|
  | 5.2/2019, 5.1/2019, 4.0/2019 | ≥60 (IABAS desde 2011) |
  | 1.0/2019 | ≥60 (SPDM, nov/2013) |
  | 5.2/2020 | 6 (IPCEP) |
  | 5.1/2020 | 0 (empregador mantido) |
  | 2.1/2020 e 3.1/2020 | ≥60 (Viva Rio desde 2009) |
  | 4.0/2020 | 12 |
  | 5.3/2020 | ≥60 |
  | 2.2/2021 | ≥60 |
  | 2.1/2021 e 3.1/2021 | 13 |
  | 3.3/2021 | 15 |
  | 5.2/2021 | 16 |
  | 5.1/2021 | 25 |
  | 5.3/2021 | 10 |
  | 3.2/2021 | ≥60 |
  | 4.0/2022 | 21 |
  | 1.0/2022 | 31 |

- **C1 por troca:** Σ_CBO (estoque nas unidades com empregador trocado × salário × T) × alíquota. A classificação das unidades vem do R1 da pasta 06.
- **Fração evitável de C1 com continuidade do empregador (v):** entre os desligamentos de médicos e enfermeiros ESF em OS (RAIS 2021) nos meses sem troca (jan, fev, jun, out, nov, dez), v é a parcela de pedidos de demissão (motivo 21). Com sucessão sem rescisão, os que sairiam por iniciativa própria não receberiam multa nem aviso indenizado.
  - C1 evitável = C1 × v. É uma aproximação de longo prazo, que ignora o valor do tempo.
- **C2:**
  - perda de 5,6% das horas médicas nos meses 0 a +2 (adendo de vacância, pasta 09);
  - C2 = 0,056 × 3 × estoque de médicos × salário médico × 1,23636.
- **C3 (cenários):** saídas em excesso × M meses de custo do empregador, com M = 1, 3 e 6. É hipotético e assim será rotulado.
  - Saídas em excesso por troca = Σ_unidade (saídas − rotatividade de base × estoque), como no R1, para médicos e enfermeiros.
  - A divisão entre médico e enfermeiro segue a proporção do estoque.
- **Atribuição de C2 e C3 à troca de empregador:** s = (13,5 − 5,6) / 13,5 = 0,585 (R1 registrado); sensibilidade s = 0,815 (mantidos "puros", não registrado na pasta 06). Aplica-se só às trocas com empregador trocado.

## 3 Saídas
- Tabela por troca e totais (2019-2022) em três colunas: custo total, parte da troca de empregador e parte evitável com continuidade.
- Escala de comparação: despesa média de R$ 2.054 mil por equipe-ano (R$ 2025, pasta 12) × equipes da AP no mês da troca.
- **Validação descritiva:** C1 alto nas AP 2.1, 3.1 e 3.3 em 2020, comparado com os repasses finais documentados da Viva Rio (R$ 20,9 / 44,9 / 45,0 milhões), que cobrem também pessoal fora da ESF e as UPA.

## 4 Limitações declaradas
1. Os salários são de 2021 e foram aplicados a todos os anos, deflacionados.
2. O cenário alto supõe que o vínculo médio dura tanto quanto o empregador. Isso superestima o custo em contratos longos com alta rotatividade.
3. A RAIS usa CBO declarada pelo empregador; parte das OS registra a ESF como clínico (225125) ou enfermeiro genérico (223505), e esses vínculos não entram.
4. C2 não é desembolso.
5. C3 não tem fonte nacional.
6. O valor do tempo (antecipação de pagamentos) é ignorado.
