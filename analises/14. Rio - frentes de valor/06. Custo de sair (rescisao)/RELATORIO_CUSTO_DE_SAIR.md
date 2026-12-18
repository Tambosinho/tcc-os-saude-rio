# RELATÓRIO — MECANISMO "A RESCISÃO ZERA O CUSTO DE SAIR"

- **Protocolo:** 00_PROTOCOLO_CUSTO_DE_SAIR.md, md5 65c3c76d1682fb0820e3f1f465c27e80, registrado em 2026-11-23T10:09:37Z.
- **Scripts:**
  - 01_caches.py;
  - 02_testes.py (R1, R3 e R4);
  - 03_R2_tempo_empregador.py;
  - não registrados: 04_sensibilidade_R1.py, 05_check_transicao_antecipada.py e 06_sens_sem_escalonadas.py.
- **Logs:** CS_log_*.txt em 02. Resultados.

## R1 (principal): a troca de gestora sem troca de empregador custa menos? SIM (REGRA R-1 SUPORTADA)
Foram 460 pares unidade × troca. Em 41 unidades (385 profissionais), a raiz do CNPJ empregador foi a mesma em s−1 e s+6. Nas demais, o empregador mudou.

| Grupo | Excesso de saída (pp) |
|---|---|
| Empregador trocado | +13,5 |
| Empregador mantido | +5,6 |
| Diferença | **+7,9**, IC 95% [+2,9; +14,3] |

- Com efeito fixo de troca (10 trocas com os dois grupos, 16 unidades mantidas), a diferença é de +8,1 pp. O IC, calculado fora do registro, vai de −0,7 a +15,8.
- A regra exigia três condições: diferença ≥ +6, IC > 0 e excesso dos mantidos abaixo da metade do excesso dos trocados (5,6 < 6,75). As três foram cumpridas.

### Sensibilidades (NÃO registradas, declaradas)
| Variante | Diferença | IC 95% |
|---|---|---|
| Sem os mantidos "PUBLICO→PUBLICO" (6 unidades) | +7,7 | [+2,2; +14,8] |
| Sem 5.1/2020 | +9,5 | [+2,9; +15,8] |
| Só mantidos com raiz de CNPJ e sem 5.1/2020 (10 unidades) | +9,6 | [+0,7; +16,2] |

- **Deixa uma troca fora:** a diferença fica entre +7,0 e +9,5.
- **Transição escalonada:**
  - 29 das 41 unidades mantidas tinham trocado de empregador entre s−7 e s−1. São as 25 de 5.1/2020, cujo empregador passou do IABAS à RioSaúde já na troca de 2019-07, e 4 de 5.1/2021.
  - Os 12 mantidos "puros" têm excesso de +2,4 (diferença de +11,0, IC [+5,0; +16,8]). As trocas de 2019 não têm dado em s−7 e entram como "puros".
  - Unidades que tinham trocado de empregador há pouco e trocaram de novo: +11,8. Unidades que tinham trocado há pouco e mantiveram o empregador: +7,7.
  - Logo, a seleção de "sobreviventes" de uma troca recente não explica o contraste.
- **Caso 5.1/2020** (IPCEP → RioSaúde na gestão, com o empregador RioSaúde mantido em 24 de 25 unidades): excesso de +7,0, contra +13,5 nas unidades trocadas das outras 19 trocas.

## R2: o risco relativo cresce com o tempo no EMPREGADOR? Na direção prevista, mas sem precisão (NÃO SUPORTADA)
Base: tbCargaHoraria, 14 trocas de 2020-03 em diante, 2.999 pessoas, comparadas a 60.750 pessoa-meses de base.

| Tempo no empregador | Saída na troca | Base | RR | Excesso (pp) |
|---|---|---|---|---|
| 0-5 meses | 28,0% | 18,8% | 1,49 | +9,3 |
| 6-11 meses | 23,1% | 12,5% | 1,85 | +10,6 |
| 12+ meses | 21,2% | 10,1% | 2,10 | +11,1 |

- RR(12+)/RR(0-5) = 1,40, com IC [0,85; 2,29].
- Entre quem tem 12+ meses na rede, o RR é 2,10 com 12+ meses no empregador e 1,80 com menos de 12.
- Por tempo na rede, o RR também cresce (1,47 → 1,59 → 2,02), mas o excesso em pp cai (11,9 → 10,0 → 9,6).

## R3: espera pela rescisão? NÃO. Indício de saída antecipada (H4)
Nos meses −6 a −4, a saída foi de 19,2%, contra 14,6% na base. A diferença é de **+4,6 pp**, com IC [+0,6; +8,9], em 19 trocas.

Quem sai antes não espera a rescisão; sai antes da troca. Isso é compatível com incerteza ou com crise da OS que sai (H5). A janela pré-troca de 2019 coincide com a crise das OS.

## R4: pausa paga pelo seguro-desemprego? NÃO
Entre os que sumiram de todo o PF do Rio, voltaram em s+4..s+12 35,1% na troca, contra 33,9% na base. A diferença é de +1,2 pp, com IC [−4,1; +7,3]. A distribuição do mês de retorno é parecida nos dois grupos.

## Desvio
No R4, a base foi limitada a s ≤ 2022-06, e não a 2022-09 como no protocolo. Só assim a janela s+12 cabe nos dados, que vão até 2023-06. É uma correção aritmética, feita antes de ver o resultado.

## Veredito (regra da seção 5)
**INCONCLUSIVO pela regra:** R-1 foi suportada, mas R-2, R-3 e R-4 não foram.

**Leitura:**
- O contraste principal é robusto. Cerca de 60% do excesso (7,9 de 13,5 pp; até 80% com os mantidos "puros") está associado à **troca do empregador**, e não à troca da gestão em si.
- Os canais financeiros específicos não se confirmam: o gradiente da multa por tempo de casa é fraco, não há espera pela rescisão e não há pausa paga pelo seguro.
- O mecanismo mais bem sustentado é, portanto, a **ruptura do vínculo empregatício**. Quando o contrato de trabalho acaba, sair deixa de ser uma decisão separada. Não está demonstrado que o motor seja o valor das verbas rescisórias.
- O excesso pré-troca (+4,6 pp) mostra um componente adicional de incerteza ou crise antes da troca.

## Implicação para a SMS
Manter o empregador na transição corta a maior parte da perda. Exemplos: a RioSaúde como empregadora estável enquanto a gestão muda (5.1/2020), ou a sucessão trabalhista sem rescisão. Isso dá base empírica à frente 4 ("separar quem gere de quem emprega").
