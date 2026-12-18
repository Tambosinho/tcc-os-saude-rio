# Relatório: replicação na janela estendida (09_PRE_REGISTRO_REPLICACAO_ESTENDIDA.md, md5 2cd84735…)

## R1. Placebo do Ministério da Saúde: CRITÉRIO CUMPRIDO
- **Scripts:** 15c_placebo_ext.py e 15d_placebo2_ext.py. São o código do 15 e do 15b com os dados de 05b.
- **Resultados:** EX_PL_placebo_MS.csv e EX_PL_placebo2_outros.csv.

**Principal (três tipos juntos):**
- **Estoque em k−1:** 6.969 vínculos no grupo afetado e 256 no placebo, em 3.172 unidades tratadas.
- **Diferença afetado − placebo (J × afetado):** +7,82 pp/mês (EP 1,87; p < 0,001). Na janela original era +8,96 (p 0,003).
- **J do placebo:** +3,88 (EP 1,50; p 0,010; IC de 0,9 a 6,8). Na janela original era +5,58 (p 0,026).
- **P3 × afetado:** −0,14 (p 0,89), sem diferença antes da troca.

| Recorte | Placebo em k−1 | J placebo | Diferença afetado − placebo | Na janela original |
|---|---|---|---|---|
| T→T | 68 | +1,3 (p 0,41) | **+10,1 (p 0,025)** | +10,2 (p 0,13), com 19 de placebo |
| P→T | 136 | **+12,1 (p 0,001)** | −2,1 (p 0,58) | −4,4 (p 0,54) |
| T→P | 52 | −1,6 (p 0,11) | **+21,6 (p < 0,001)** | +28,1 (p < 0,001) |
| Placebo 2 (outros empregadores), tipos juntos | 440 | +3,4 (p 0,11) | **+8,3 (p < 0,001)** | +10,0 (p < 0,001) |

## Leitura
1. O resultado principal se replica com o dobro de vínculos de placebo e magnitude semelhante: na mesma unidade e no mesmo mês, quem é da entidade que sai deixa a unidade cerca de 8 pp/mês mais que quem tem outro empregador.
2. Na troca entre terceiros, o teste agora tem poder. A diferença é de +10,1 (p 0,025) e o placebo não sai mais (+1,3, p 0,41). É o recorte mais próximo da troca entre OS e mostra um efeito limpo, específico de quem muda de empregador.
3. Na terceirização (P→T), o choque atinge a unidade inteira: os médicos do Ministério também saem (+12,1). Não há diferença em relação a quem muda de empregador.
4. O placebo tem um efeito positivo pequeno com os tipos juntos (+3,9), puxado pelo P→T.

## R2. Efeito mês a mês (k = −12 a +12)
- **Scripts:** 11b_event_study_ext.py (código do 11 com os dados de 05b e a amostra SFL) e 13b_figura_event_study_ext.py.
- **Resultados:** ES_EXT_*.csv e ES_J_EXT_*.csv.
- **Figura:** 06. Figuras/Figura N-1b - efeito mes a mes Brasil 2019-2024 (.png e .pdf).
- **Critério de pré-tendência:** algum coeficiente de k = −6 a −1 com p < 0,0083.

| Amostra | Pré-tendência | Maior desvio em k = −6 a −1 | k = 0 | J (meses 0 a +2) |
|---|---|---|---|---|
| T→T | NÃO | k−5: +1,59 (p 0,14) | +14,7 (p 0,03) | +5,7 (p 0,012) |
| SFL→SFL | NÃO | k−4: −2,46 (p 0,052) | +19,5 (p 0,08) | +6,9 (p 0,084) |
| P→T | NÃO | k−1: +1,20 (p 0,012) | +17,7 | +5,5 (p < 0,001) |
| T→P | **SIM** | k−2: −1,50 (p 0,005); k−1: −1,49 (p 0,008) | +18,7 | +7,0 (p < 0,001) |

**Leitura:**
1. Nas trocas entre terceiros e entre entidades sem fins lucrativos não há pré-tendência na janela inteira. A queda observada no E2b (só eventos novos) não aparece com todos os eventos.
2. Nas quatro amostras, o efeito se concentra no mês da troca (k = 0) e volta a cerca de zero a partir de k = +3. É um pico de saída, não uma deterioração gradual.
3. No T→P, o critério de pré-tendência foi acionado. Os coeficientes anteriores à troca ficam levemente negativos (de −0,5 a −1,6) desde k = −12, ou seja, a saída é um pouco menor antes da devolução ao município. Não é antecipação de saídas. Na comparação com esse nível pré-troca, o pico em k = 0 seria ainda maior.
4. No P→T, há uma antecipação pequena em k−1 (+1,2), abaixo do limiar de Bonferroni.

## R3. Perda permanente para a ESF (replica o 05)
- **Script:** 16c_perda_permanente_ext.py. As definições são as mesmas do 16; o cálculo das células foi vetorizado.
- **Verificação:** esf12 + fora12 = n_sai em 100% das células com t+12.
- **Resultados:** EX_PP_perda_permanente_TT_SFL.csv e EX_PP_perda_permanente_PT_TP.csv.
- **Unidades tratadas com dado de 12 meses:** T→T 386, SFL 221, P→T 1.743, T→P 678.
- **Nota técnica:** o script imprime o mesmo número de unidades tratadas para 6 e 12 meses porque usa a amostra da última medida. O número correto para 6 meses é igual ou maior.

| Tipo | Fora de toda a ESF aos 12 meses (J) | Em alguma ESF aos 12 meses (J) | Parte fora aos 12 meses | Parte fora aos 6 meses | Critério | Na janela original |
|---|---|---|---|---|---|---|
| T→T | **+3,15 (p 0,002)** | +3,42 (p 0,089) | 48% | 51% | CUMPRIDO | +2,94 (p 0,069); 73% |
| SFL→SFL | +3,12 (p 0,065) | +3,85 (p 0,16) | 45% | 50% | NÃO CUMPRIDO | não estimado |
| P→T | **+2,93 (p < 0,001)** | +2,58 (p < 0,001) | 53% | 54% | CUMPRIDO | +4,63; 58% |
| T→P | **+4,86 (p < 0,001)** | +2,94 (p < 0,001) | 62% | 57% | CUMPRIDO | +5,60; 68% |

**Leitura:**
1. Na troca entre terceiros, a perda permanente passa a cumprir o critério: 3,15 pp/mês do excesso de saída corresponde a pessoas que, um ano depois, não estão em nenhuma ESF do país.
2. A parte permanente cai de 73% para 48% na troca entre terceiros. Cerca de metade de quem sai a mais volta à ESF em outra unidade em até 12 meses, e a outra metade não volta. A estimativa de 73% era imprecisa, porque vinha de uma amostra pequena.
3. Na troca entre entidades sem fins lucrativos, a divisão é parecida (45% fora), mas sem significância a 5%.
4. **Ressalva:** "fora da ESF" não significa fora do SUS. A base cobre só médicos de família e enfermeiros da ESF.

## R4. Magnitude nacional (descritiva)
- **Script:** 28_magnitude_ext.py. **Resultado:** EX_MG_magnitude_nacional.csv.
- **Verificação da fórmula:** aplicada aos dados originais (05), reproduz exatamente as unidades e o estoque em k−1 do cálculo antigo: T→T 354 e 1.288; P→T 1.588 e 4.216; T→P 1.036 e 2.803.
- **Diferença no denominador:** pela regra do 09 (meses entre o primeiro e o último m0, mais 1), a janela antiga tem 39 meses, não os 37 usados antes. Com 39 meses, o "por ano" de 2019-2022 seria cerca de 523, e não 550.
- **Janela de eventos estendida:** 65 meses (5,4 anos).

Cenário observado (blocos de 3 ou mais, fora do Rio):

| Tipo | Unidades | Estoque em k−1 | Saídas excedentes (IC) | Por ano | Sem voltar à ESF em 12 meses |
|---|---|---|---|---|---|
| T→T | 816 | 3.452 | 588 (128 a 1.047) | 108 | 282 |
| P→T | 3.353 | 9.682 | 1.599 (1.214 a 1.985) | 295 | 849 |
| T→P | 1.766 | 5.530 | 1.157 (880 a 1.434) | 214 | 721 |
| **Total** | | | **cerca de 3.340** | **cerca de 620** | **cerca de 1.850 (cerca de 340 por ano)** |

- **Extrapolação para todos os eventos, inclusive os isolados:** cerca de 12.150 saídas excedentes (2.240 por ano) e cerca de 6.810 sem voltar à ESF. É um cenário superior, que supõe o mesmo efeito nos eventos isolados.
- **Leitura:** nas mudanças de empregador observadas em bloco, fora do Rio, cerca de 620 médicos e enfermeiros por ano deixam suas unidades a mais do que deixariam sem a troca. Cerca de 340 deles não estão em nenhuma equipe de ESF do país um ano depois.

## R5. Mecanismos na janela estendida (replica o 07)
- **Scripts:** 22b, 23b e 24c (código do 22, 23 e 24 com os dados de 05b e NJ_natureza_raizes_ext).
- **Resultados:** MC_EXT_M1.csv, MC_EXT_M2a.csv, MC_EXT_M2b.csv, MC_EXT_M3.csv e MC_EXT_M3_variaveis.csv.

### M1. Capacidade
| Tipo | Unidades | B+ em ln(estoque) | J em entradas (pp/mês) | Critérios |
|---|---|---|---|---|
| T→T | 509 | −0,007 (p 0,88) | +7,23 (p 0,001) | sem queda de capacidade; com reposição |
| P→T | 2.134 | −0,022 (p 0,36) | +7,09 (p < 0,001) | idem |
| T→P | 838 | +0,048 (p 0,095) | +8,91 (p < 0,001) | idem |
| SFL→SFL | 246 | −0,031 (p 0,58) | +7,63 (p 0,031) | idem |

M1 se replica integralmente: a troca não reduz o estoque e é seguida de reposição.

### M2a. Proporção de vínculos protegidos (B+)
| Tipo | 2019-2024 | 2019-2022 |
|---|---|---|
| T→T | −3,55 (p 0,062) | +3,84 (p 0,095) |
| P→T | +1,52 (p 0,64) | −1,60 (p 0,63) |
| T→P | **−3,71 (p < 0,001): CRITÉRIO CUMPRIDO** | −2,64 (p 0,25) |
| SFL→SFL | −1,57 (p 0,40) | +4,66 (p 0,091) |

- **Divergência:** na janela estendida, a devolução ao município (T→P) reduz a proporção de vínculos protegidos em 3,7 pp, de 3 a 12 meses depois.
- Na troca entre terceiros, o sinal se inverteu (de +3,8 para −3,5), sem significância a 5% nas duas janelas.
- Uma hipótese, não testada, é que a recontratação pelo município use contrato temporário. A conclusão "a troca não precariza" deve ser restrita: não há precarização nas trocas com terceiros como entrante; na devolução ao município, há uma redução moderada.

### M2b. Quem sai, segundo o vínculo
| Tipo | J dos sem vínculo empregatício | Protegido − sem vínculo | 2019-2022 (protegido − sem vínculo) |
|---|---|---|---|
| T→T | +2,68 (p 0,12) | +4,59 (p 0,26) | −2,01 (p 0,57) |
| P→T | +3,62 (p 0,21) | +2,03 (p 0,54) | **+7,15 (p 0,008)** |
| T→P | **+16,01 (p 0,002)** | **−12,38 (p 0,022)** | −14,70 (p 0,003) |
| SFL→SFL | +3,42 (p 0,063) | +5,88 (p 0,29) | −0,94 (p 0,81) |

- **Replica:** no T→P, saem os sem vínculo empregatício. Na troca entre terceiros, o vínculo protegido não reduz a saída; a estimativa pontual é até maior para os protegidos.
- **Não replica:** no P→T, a saída maior dos protegidos (servidores e celetistas do município) desaparece.

### M3. Desenho da transição (associação)
| Interação | T→T (2019-2024) | Três tipos (2019-2024) | Três tipos (2019-2022) |
|---|---|---|---|
| J×D0 (exposição) | −1,30 (p 0,84) | −1,95 (p 0,41) | −6,57 (p 0,11) |
| J×D1 (entrante conhecido) | +3,39 (p 0,078) | **+3,13 (p 0,001)** | +3,98 (p 0,003) |
| J×D2 (convivência) | +3,85 (p 0,091) | **+2,04 (p 0,026)** | +3,39 (p 0,03) |

No modelo conjunto dos três tipos, D1 dá +2,65 (p 0,015) e D2 +2,07 (p 0,087). M3 se replica: a hipótese da exposição não se confirma, e o entrante conhecido e a convivência se associam a mais saída, não a menos.
