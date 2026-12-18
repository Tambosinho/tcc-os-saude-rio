# Relatório da Fase 1 (Revisão 5.0): robustez da evidência central

Execução em 24/11/2026, conforme `00_PROTOCOLO_FASE1.md`, registrado antes dos testes (2026-11-24T01:03:26Z; SHA-256 9886812b…f3fd; md5 064cfe1d…ce61).

Base comum de todos os testes:
- painel CNES-PF mensal por AP-mês (jul/2018–mai/2023; 590 observações; 20 trocas de 2019–2022);
- efeitos fixos de AP e de mês;
- erro-padrão CR1 agrupado por AP;
- bootstrap selvagem restrito (WCR) com pesos de Webb, 9.999 réplicas e semente 20261124.

Scripts em `01. Scripts/`; resultados em `02. Resultados/`. O texto do TCC não foi alterado.

## Síntese

| Item | Pergunta | Resultado | Leitura |
|---|---|---|---|
| 1.1 | Em que mês a saída acontece? | Pico em k 0 pela datação principal; em k −1 pelo último mês presente | Quem sai foi visto pela última vez no mês anterior à entrada da nova entidade |
| 1.2 | O resultado depende da sobreposição de eventos? | E1 3,40 (p 0,065); E2 4,46 (p 0,006); E3 3,92 (p 0,046). IC 95% de J de 2,71 a 6,75 | **Critério não atingido:** a estimativa depende em parte da sobreposição |
| 1.3 | Há tendência prévia? | Testes conjuntos com p 0,14, 0,30 e 0,73. Ajustado pela reta dos leads: 4,10 (IC 2,31 a 5,95). Excesso por unidade de 13,0 a 13,6 com bases mais limpas | Sem evidência conjunta de tendência prévia; o excesso não vem dos meses anteriores à troca |
| 1.4 | A renovação com a mesma entidade reproduz o pico? | J_renov 1,41 (p 0,082); com a mesma pessoa jurídica, 1,46 (p 0,138) | Critério formal atingido, mas pouco informativo: no mesmo painel, as trocas de 2011–2015 também não mostram pico (J 0,34) |
| 1.5 | As rescisões coincidem com a saída? | Regra registrada: 6 de 19 na janela. Variante posterior: 10 de 19 em k −1 a +2; 3 com pico tardio, que são justamente as trocas sem excesso | Coincidência parcial, com uma regra que precisou de ajuste depois de ver os dados (declarado) |
| 1.6 | Os resultados resistem à correção por múltiplos testes? | F1, F2 e F4: todos rejeitam com Holm e BH. F3: nenhum | A conclusão sobre permanência e o mecanismo não dependem de testes isolados; os indicadores de saúde continuam sem efeito |

## 1.1 Datação da saída

Arquivos: `F1_11_datacao.csv` e `F1_11_pico_rescisao_x_saida.csv`.

| k | D0, primeiro mês de ausência (principal) | D1, último mês presente | D2, ausência só em t |
|---|---|---|---|
| −3 | 0,12 | 1,02 | 0,11 |
| −2 | 0,92 | 0,87 | 0,82 |
| −1 | 0,79 | **9,02** (p 0,013) | 0,79 |
| 0 | **8,90** (p 0,014) | 4,31 | 9,10 |
| +1 | 4,15 (p 0,011) | 2,11 | 4,11 |
| +2 | 2,09 (p 0,055) | 1,39 | 2,04 |
| +3 | 1,48 | 0,30 | 1,40 |

- D1 é D0 deslocado em um mês, como previsto. O pico de D1 em k −1 diz que a pessoa que sai estava na unidade até o mês anterior a m0 e desaparece do cadastro no mês em que a nova entidade assume.
- No cruzamento com as rescisões do OSINFO (18 eventos com série), o pico de documentos de rescisão cai em k 0 em 10 eventos.
- Leitura pré-registrada confirmada: a saída é de quem estava no vínculo antigo até a véspera da transição e deixa de aparecer quando ele é encerrado.

**Correção a levar ao texto.** A descrição de y1 deve dizer "datada no primeiro mês de ausência". O pico em k 0 equivale a "último mês presente em k −1". Não se trata de saída antecipada.

## 1.2 Janelas exclusivas e IC da estimativa principal

Arquivos: `F1_12_janelas.csv` e `F1_12_ic_J.csv`.

| Especificação | J | p (WCR) | % de 4,87 |
|---|---|---|---|
| E0, principal (eventos somados) | 4,87 | 0,0042 | 100% |
| E1, sem AP-mês perto de mais de um evento (n = 484) | 3,40 | **0,065** | 70% |
| E2, só o evento mais próximo | 4,46 | 0,006 | 91% |
| E3, só eventos isolados (14 eventos) | 3,92 | 0,046 | 80% |

- **Critério registrado não atingido.** Ele exigia p < 0,05 em E1 e E2. Em E1, p = 0,065, embora o coeficiente fique em 70% do principal.
- Conclusão a relatar: "a magnitude se mantém (70% a 91% do principal), mas a significância depende em parte das AP-mês com eventos sobrepostos".
- E3 descarta os pares 5.1 2019/2020, 5.2 2019/2020 e 5.3 2020/2021.
- **IC 95% de J por inversão do WCR:** de 2,71 a 6,75 p.p.
- Nota técnica: o p de E0 recalculado aqui (0,0042) difere do registrado em `M_resultados_mensal.csv` (0,0027). A diferença está nos sorteios do bootstrap da nova implementação vetorizada; o coeficiente e o EP são idênticos (4,872; 0,863). Nas tabelas do texto vale o valor registrado; a Fase 1 usa 0,0042 nas comparações internas.

## 1.3 Pré-tendências

Arquivos: `F1_13_pretendencias.csv`, `F1_13_event_study_k-12_k+12.csv`, `F1_13_T4_base_unidade.csv` e `F1_13_T4_ap_mes.csv`.

| Teste | Estatística | p (WCR) | Critério |
|---|---|---|---|
| T1, P3 = Bpre = 0 | Wald 7,35 | 0,143 | sem evidência conjunta |
| T2, 12 leads (k −12 a −1) | — | 0,302 | sem evidência conjunta |
| T2b, 6 leads (k −6 a −1) | — | 0,734 | sem evidência conjunta |

**Estudo de evento (k −12 a +12):**
- k 0 = 8,60; k +1 = 4,51; k +2 = 1,81.
- Alguns leads isolados são positivos (k −10 = 3,35; k −8 = 2,23; k −6 = 2,26; k −4 = 3,08), mas não formam padrão conjunto.

**T3, extrapolação linear dos leads:**
- Média de k 0 a +2: 4,97 sem ajuste e **4,10 depois de subtrair a reta dos leads** (IC 2,31 a 5,95; inclinação dos leads 0,007).
- Desvio declarado: o IC foi feito por bootstrap selvagem não restrito, por percentil, e não pelo WCR restrito. O protocolo não define a restrição a impor numa média ajustada.

**T4, base por unidade (bootstrap de trocas, 9.999):**

| Base | Excesso (p.p.) | IC 95% | AP-mês na base | Taxa de base |
|---|---|---|---|---|
| B0, original (sem troca de k −5 a +3) | 12,49 | 8,17 a 16,96 | 396 | 14,6 |
| B1 (sem troca de k −6 a +5) | 13,00 | 8,81 a 17,47 | 344 | 14,1 |
| B2 (12 meses ou mais de qualquer troca) | 13,57 | 9,05 a 18,19 | 184 | 13,5 |

- B0 reproduz os números da v4.0 (27,11 contra 14,62).
- A saída nos meses −6 a −4 é de 19,5%, acima de todas as bases.
- **Retirar da base os meses próximos de trocas aumenta o excesso**, porque a base fica mais baixa.
- Desvio declarado: a redação de B1 no protocolo era ambígua. O texto literal dizia "sem troca entre m−6 e m+5"; o parêntese dizia "exclui −6 a −1 e 0 a +5". Foi implementada a janela k −6 a +5, a do parêntese.

**Retratação a levar ao texto.** O argumento da v4.0 de que "a base subestima por conter meses de pré-troca" estava na direção errada. Os meses pré-troca têm saída acima da base. Excluí-los aumenta o excesso, e a estimativa de +12,5 é a mais conservadora das três.

## 1.4 Renovações de 2014–2015 no painel mensal

Arquivos: `F1_14_renovacoes_mensal.csv` e `log_renovacoes.txt`.

**Datação (pré-condição cumprida).** As 8 renovações foram datadas pelo Termo de Encerramento do contrato anterior, lido por OCR em 24/11/2026 na pasta `02. Documentos Claude/01. Contratos OS (PDFs)`.

| AP | Contrato anterior | Termo final | Início da renovação | m0 |
|---|---|---|---|---|
| 2.1 | CG 006/2009 | 31/10/2014 | 01/11/2014 (CG 019/2014) | nov/2014 |
| 3.1 | CG 005/2009 | 31/10/2014 | 01/11/2014 (CG 030/2014) | nov/2014 |
| 3.3 | CG 004/2009 | 31/10/2014 | 01/11/2014 (CG 146/2014) | nov/2014 |
| 5.3 | CG 001/2009 (SPDM) | 06/10/2014 | 07/10/2014 (CG 020/2014) | out/2014 |
| 3.2 | CG 020/2010 (SPDM) | 31/08/2015 | 01/09/2015 (CG 025/2015) | set/2015 |
| 4.0 | CG 004/2011 (IABAS) | 30/07/2015 | 31/07/2015 (CG 016/2015) | ago/2015 (regra do dia 15) |
| 5.1 | CG 002/2011 (IABAS) | 30/06/2015 | 01/07/2015 (CG 014/2015) | jul/2015 |
| 5.2 | CG 003/2011 (IABAS) | 30/06/2015 | 01/07/2015 (CG 007/2015) | jul/2015 |

- Uma primeira rodada usou o primeiro mês com despesa no OSINFO. Ela coincidia com os documentos em 7 de 8 casos; a exceção era a 5.3 (nov/2014 contra out/2014). O resultado registrado é o da datação documental.
- O CG 032/2014 da AP 3.1 é da FIOTEC (Manguinhos/TEIAS), assinado em 01/12/2014. Não é renovação da Viva Rio e fica fora do teste.

**Resultados (M-J no painel 2010–2016, com indicadores separados para renovações e para as trocas de 2011–2015):**

| Amostra | J_renov, y1 | p | J_troca, y1 | p |
|---|---|---|---|---|
| 8 renovações | 1,41 (EP 0,83) | 0,082 | 0,34 | 0,65 |
| 5 renovações, mesma pessoa jurídica | 1,46 (EP 0,84) | 0,138 | 0,33 | 0,72 |

- Em y3 (vínculos), J_renov é −0,64 (p 0,60) e −0,24 (p 0,85).
- **Critério formal atingido:** p ≥ 0,05 e coeficiente menor que 2,44 nas duas amostras. Pela regra registrada, "a renovação não reproduz o pico de saída".
- **Limite que impede usar isto como reforço.** No mesmo painel, as cinco trocas de 2011–2015 também não mostram pico: J = 0,34, menor que o das renovações. Isso já constava do Adendo 2 do item 09.
- O teste não separa renovação de troca no período 2010–2016. Os estoques eram pequenos (16 a 112 pessoas por AP), e o DMD a 80% é de cerca de 2,6 p.p.
- Leitura honesta: a renovação não produz pico, mas a troca daquele período também não. O contraste que sustenta o argumento continua sendo o B4 anual (troca − renovação = −6,40; p 0,03) e o R1 (empregador trocado contra mantido, na mesma troca).
- Ressalva adicional: nas três renovações de 2014 da Viva Rio, a entidade é "sucessora por incorporação" da Viva Comunidade. Por isso elas ficam fora da amostra "mesma pessoa jurídica".

## 1.5 Rescisões por evento

Arquivos: `F1_15_rescisoes_por_evento.csv`, `F1_15_rescisoes_serie_k.csv` e `F1_15b_rescisoes_variante_posterior.csv`.

**Regra registrada** (pico ≥ 3 vezes a média de k −3 a −1 e ≥ 50; lançamento por pessoa quando pessoas/documentos ≥ 0,25):

| Classe | Eventos |
|---|---|
| Na janela | 6 |
| Sem pico | 5 |
| Sem medida por pessoa | 5 |
| Pico tardio | 3 |

**Problema identificado na regra.** Ela classificou mal dois tipos de caso:
- Nas resilições da Viva Rio em 2020 (passagem em 21/02), a regra do dia 15 desloca m0 para março. O pico cai em k −1, dentro da média de comparação.
- A RioSaúde 2.1/2021 lança muitos documentos por pessoa e ficou como "sem medida por pessoa".

**Variante posterior** (declarada no cabeçalho de `03b`):
- Referência: média de k −9 a −4.
- Lançamento por pessoa se houver ao menos 50 pessoas únicas.
- Nova classe "pico em k −1".

| Classe | Eventos |
|---|---|
| Pico em k 0 a +2 | 6: 2.1/2021 RioSaúde, 2.2/2021, 4.0/2020, 4.0/2022, 5.1/2021, 5.3/2021 |
| Pico em k −1 | 4, todos com passagem no próprio mês: 2.1/2020, 3.1/2020, 3.3/2020-R1 (Viva Rio, 21/02/2020) e 4.0/2019 (IABAS, 119 pessoas) |
| Pico tardio | 3: RioSaúde 3.1/2021 (k +4; 574 pessoas), 3.3/2021 (k +3; 504) e 5.2/2021 (k +3; 518). São as trocas sem excesso de saída |
| Sem pico | 2: IABAS 5.1/2019 e 5.2/2019 (cerca de 65 pessoas por mês, contra estoques de cerca de 1.000) |
| Lançamento agregado | 4: SPDM 1.0/2019, 3.2/2021 e 5.3/2020; IDEIAS 1.0/2022. Exigem a CODESP (Fase 2) |

Leitura:
- Em 10 de 15 eventos com medida por pessoa, a rescisão concentra-se entre k −1 e k +2, junto com a saída.
- Onde a rescisão veio tarde (as três da RioSaúde em 2021), não há excesso de saída. Isso é coerente com o mecanismo: a pessoa só sai do cadastro quando o vínculo é encerrado.
- Por ter sido construída depois de ver os dados, a variante é evidência descritiva, não confirmatória.

## 1.6 Multiplicidade

Arquivo: `F1_16_multiplicidade.csv`. Holm (FWER) e BH (FDR) a 5% dentro de cada família, com p-valores lidos dos arquivos já gravados.

| Família | Teste | p | p Holm | p BH | Rejeita (Holm / BH) |
|---|---|---|---|---|---|
| F1 | Painel anual principal (M2) | 0,0072 | 0,014 | 0,009 | sim / sim |
| F1 | Mensal, J em y1 | 0,0027 | 0,014 | 0,008 | sim / sim |
| F1 | Mensal, J em y2 | 0,0032 | 0,014 | 0,008 | sim / sim |
| F1 | Mensal, J em y3 | 0,0141 | 0,014 | 0,014 | sim / sim |
| F1 | Rotatividade no trimestre da troca | 0,0046 | 0,014 | 0,008 | sim / sim |
| F2 | RAIS 2022 (Poisson) | < 10⁻¹⁰⁰ | < 10⁻¹⁰⁰ | < 10⁻¹⁰⁰ | sim / sim |
| F2 | R1, trocado − mantido | só IC (+2,9 a +14,3) | — | — | sim, por limite* |
| F3 | Segunda etapa permanência → ICSAP | 0,737 | 1,000 | 0,827 | não / não |
| F3 | Salto da ICSAP | 0,357 | 1,000 | 0,714 | não / não |
| F3 | Pré-natal P-1 | 0,166 | 0,666 | 0,666 | não / não |
| F3 | Pré-natal P-2 (cluster AP) | 0,827 | 1,000 | 0,827 | não / não |
| F4 | Nacional PT | < 0,0001 | 0,0004 | 0,0002 | sim / sim |
| F4 | Nacional TP | < 0,0001 | 0,0004 | 0,0002 | sim / sim |
| F4 | Nacional TT | 0,0056 | 0,011 | 0,007 | sim / sim |
| F4 | Nacional SFL | 0,0253 | 0,025 | 0,025 | sim / sim |

Notas:
- \*R1 só tem IC bootstrap gravado. Com a RAIS no menor posto, Holm exige p_R1 < 0,05, e o IC 95% percentil exclui zero. O p exato não foi registrado e não foi recalculado, como manda o protocolo.
- O placebo y4 (J −0,35; p 0,18) fica fora do ajuste, como teste de não rejeição.
- Com o p recalculado de y1 (0,0042), F1 continua toda rejeitada.
- Em F4, com cluster por UF (31 grupos), TT e SFL não seriam significativos (p 0,064 e 0,118). O protocolo fixou o cluster por município.

## Desvios em relação ao protocolo (todos declarados)

1. **T3:** IC por bootstrap selvagem não restrito, por percentil, em vez do WCR restrito.
2. **T4/B1:** implementada a janela k −6 a +5, a do parêntese do protocolo.
3. **1.5:** variante posterior criada depois de ver os dados e rotulada como tal. O resultado registrado é mantido.
4. **T2:** com 12 restrições e 10 clusters, a matriz V_JJ não tem posto cheio. O teste usa pseudoinversa, e o bootstrap aplica a mesma regra, então o p continua válido como distribuição de referência. T2b (6 leads) é bem-posto e dá a mesma conclusão.
5. **1.4:** uma rodada preliminar usou datas do OSINFO. O resultado registrado usa as datas documentais.
6. **E0:** o p da reimplementação (0,0042) difere do registrado (0,0027) por sorteio do bootstrap.

## Implicações para o texto (a aplicar só quando a edição for liberada)

1. Descrever y1 como "datada no primeiro mês de ausência" e explicar que o pico em k 0 corresponde ao último mês na unidade em k −1.
2. Relatar que a significância depende em parte dos eventos sobrepostos (E1, p 0,065). A magnitude fica entre 70% e 91% do principal.
3. Incluir o IC 95% de J (2,71 a 6,75).
4. Incluir os testes conjuntos de pré-tendência (p 0,14 / 0,30 / 0,73) e a estimativa ajustada pela reta dos leads (4,10).
5. Retirar o argumento de que "a base subestima". Dizer que bases mais limpas elevam o excesso para 13,0 a 13,6, e que +12,5 é a estimativa conservadora.
6. Não usar a renovação mensal como reforço. Manter o B4 anual e o R1 como contrastes, e citar o 1.4 como limite (sem poder para separar renovação de troca em 2010–2016).
7. Relatar a coincidência entre rescisão e saída como descritiva, com as três trocas da RioSaúde de 2021 como contraexemplo coerente.
8. Incluir a correção por multiplicidade (F1, F2 e F4 resistem; F3 segue nula).
