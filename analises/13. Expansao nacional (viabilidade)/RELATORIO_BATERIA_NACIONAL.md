# Bateria nacional: permanência das equipes de ESF nas trocas de empregador (2019–2022)

## Arquivos
- **Registro de critérios:** `03_PRE_REGISTRO_BATERIA_NACIONAL.md` (08:58 UTC, md5 d219944a…).
- **Desvio:** `03a_DESVIO_BATERIA.md`. Os meses fora de ±12 das tratadas passaram a servir de referência, por colinearidade com o efeito fixo de unidade. A primeira execução foi descartada.
- **Scripts:** `07_painel_nacional.py`, `fe_nac.py`, `08_T0_validacao_rio.py`, `09_bateria.py` e `10_T3_T4.py`.
- **Resultados:** `03. Resultados/B_*.csv`.
- **Dados:** médicos de família e enfermeiros da ESF, 44 meses, fora do município do Rio.
- **Base de saída dos controles:** 5,1% por mês. A permanência em 12 meses nos controles é de 61,5%.

## T0, validação no Rio: REPRODUZ
O mesmo código, com as 20 trocas documentadas, dá J = +4,02 p.p./mês (p 0,006; 10 APs). A estimativa anterior, com outra base (CNES-PF), era +4,87. Não há antecipação (P3 −0,50; p 0,60).

## Amostras (blocos de 3 unidades ou mais)

| Tipo | Unidades | Blocos | Municípios |
|---|---|---|---|
| T→T (uma entidade terceira substitui outra) | 235 | 58 | 42 |
| P→T (o município passa a equipe a um terceiro) | 1.031 | 306 | 239 |
| T→P (o terceiro devolve a equipe ao município) | 537 | 201 | 138 |

## Resultados (efeito em p.p.; entre parênteses, o p)

| Teste | T→T | P→T | T→P |
|---|---|---|---|
| T1 saída nos meses 0 a +2 (J) | **+5,20 (<0,001)** | **+6,56 (<0,001)** | **+7,92 (<0,001)** |
| T2 antecipação (P3) | +1,72 (0,20) | +1,40 (0,004) | −1,78 (0,001) |
| T3 permanência em 12 meses | −4,6 (0,20) | **−15,1 (<0,001)** | **−15,5 (<0,001)** |
| T4 permutação, p (999 sorteios) | **0,001** | **0,001** | **0,001** |
| T5 saída: outra unidade do mesmo município | 2,28 | 2,42 | 1,56 |
| T5 saída: ESF de outro município | 0,41 | 0,62 | 0,75 |
| T5 saída: fora da ESF do país | 2,51 | 3,51 | 5,62 |
| % do efeito que deixa a ESF do município | **56%** | **63%** | **80%** |
| % do efeito que deixa a ESF do país | 48% | 54% | 71% |
| T6 saída de veteranos (12 meses ou mais) | +3,18 (0,14) | **+8,76 (<0,001)** | **+10,88 (<0,001)** |
| T6 saída de novatos | +4,80 (0,001) | +3,14 (0,002) | +4,54 (<0,001) |
| T6 diferença veteranos − novatos | −1,62 (0,58) | +5,63 (<0,001) | +6,34 (<0,001) |
| T7 unidade sem médico (J) | −0,46 (0,60) | −2,23 (<0,001) | **+4,54 (<0,001)** |
| T7 unidade sem médico depois (+3 a +12) | −0,47 (0,39) | −1,95 (<0,001) | +1,70 (0,08) |
| T7 quem fica muda de empregador (y3) | +19,8 (<0,001) | +8,7 (<0,001) | +2,7 (<0,001) |
| T8 Spearman absorção × excesso de saída | **−0,67 (<0,001; 50 blocos)** | −0,50 (<0,001; 279) | −0,23 (0,002; 188) |

## Critérios registrados

| Critério | T→T | P→T | T→P |
|---|---|---|---|
| T1: J > 0 e p < 0,05 | CUMPRIDO | CUMPRIDO | CUMPRIDO |
| T2: sem antecipação (p ≥ 0,05) | CUMPRIDO | não (P3 +1,4) | não (P3 −1,8: saída menor antes) |
| T3: E < 0 e p < 0,05 | não (−4,6; p 0,20) | CUMPRIDO | CUMPRIDO |
| T4: p < 0,05 | CUMPRIDO | CUMPRIDO | CUMPRIDO |
| T5: pelo menos 50% deixa a ESF do município | CUMPRIDO (56%) | CUMPRIDO (63%) | CUMPRIDO (80%) |
| T6: "veteranos também saem" | não (+3,2; p 0,14) | CUMPRIDO (saem mais) | CUMPRIDO (saem mais) |
| T7: "vacância médica curta" | não (sem vacância) | não (menos unidades sem médico) | CUMPRIDO |

- **A conclusão registrada "o custo vem da mudança de empregador em geral" fica CUMPRIDA:** T1 foi cumprido nos três tipos.

## Heterogeneidade em T→T (T9, relatada)
- **Por tamanho do bloco:** 3–4 unidades: +11,9 (p 0,005); 5 ou mais: +3,2 (p 0,13).
- **Por ano:** 2019: +6,4 (0,10); 2020: +4,6 (0,08); 2021: +1,9 (0,60); 2022: +5,6 (<0,001).
- **Por região:** os coeficientes vêm de poucos municípios por região e os erros-padrão regionais não são confiáveis. Não interpretar.
- **Event study:** pico no mês 0 (+11,5; p 0,01), sem efeito nos meses −3 a −1 e sem excesso depois de +2.
- **Trocas isoladas (32 unidades):** +5,6 (p 0,12), mesma direção, sem poder estatístico.

## Leitura (rascunho)
1. **O resultado central do Rio se repete no Brasil.** Quando uma entidade terceira substitui outra na gestão da ESF, a saída de médicos e enfermeiros da unidade sobe cerca de 5 p.p. por mês nos três primeiros meses. A base é de 5,1%, então a saída praticamente dobra.
   - O efeito não aparece em datas sorteadas (p 0,001) e é da mesma ordem do Rio (+4,0 a +4,9).
2. **Também acontece quando o município terceiriza ou reestatiza, e é maior.** Nesses casos a perda anual é de cerca de 15 p.p. de permanência. Isso reforça a tese de que o custo está na troca de empregador, e não numa entidade específica.
3. **Na troca entre terceiros, a perda anual não é significativa** (−4,6; p 0,20). A amostra é menor (58 blocos), e o choque parece concentrado no mês da troca.
4. **Para onde vão:** pouco mais da metade de quem sai a mais deixa a ESF do município, e quase metade deixa a ESF do país. No Rio, a parcela que saía da ESF da cidade era maior, cerca de 80%.
5. **Veteranos e falta de médico não se repetem igual ao Rio na troca entre terceiros.** Ficam inconclusivos (veteranos) ou sem efeito (unidade sem médico). Na devolução ao município, o padrão do Rio aparece: veteranos saem mais e há vacância médica, que se recompõe.
6. **Absorção (diferente do Rio):** nos blocos em que a nova entidade recontrata mais de quem fica, o excesso de saída é menor nos três tipos (ρ de −0,23 a −0,67). No Rio, a absorção oferecida em meio à ruptura de 2020 não evitou a perda.
   - É correlação entre blocos, não efeito causal. Mas é a primeira evidência a favor da cláusula de sucessão.
