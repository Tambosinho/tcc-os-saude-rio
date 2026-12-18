# Relatório da Fase 2 (Revisão 5.0), itens 2.1 a 2.6

Execução em 24/11/2026. Cada item tem protocolo registrado antes do download e da estimação:

| Protocolo | Registro (UTC) | md5 |
|---|---|---|
| 00_PROTOCOLO_FASE2_item21.md | 2026-11-24T11:00:23Z | 68a44012698348a6683fa9da5c00f0f0 |
| 00_PROTOCOLO_FASE2_itens22_23.md | 2026-11-24T11:18:53Z | 8e5c0a9465e63e1a9db94f371b412fcf |
| 00_PROTOCOLO_FASE2_item24.md | 2026-11-24T12:00:48Z | 74ad999f071bff518eada33da77b3998 |
| 00_PROTOCOLO_FASE2_item26.md | 2026-11-24T13:10:09Z | 90946a71dac4ba7ad36e15a5a7cbfa0d |
| 00_PROTOCOLO_FASE2_item25.md | 2026-11-24T13:14:34Z | 8dad82d06389a9ed1a721cddd77796ef |
| 00_ADENDO_FASE2_item23.md | 2026-11-24T14:03:03Z | c9c6b66238b07097e0c828831cc4ebe3 |
| 00_ADENDO2_FASE2_item23.md | 2026-11-24T14:03:21Z | ff1441174a8e7b23e3b33ff16f98dd2c |

Inferência em todos os modelos: EF de AP e de mês, CR1 por AP (10 clusters), WCR restrito com pesos de Webb, 9.999 réplicas, semente 20261124. Scripts em `01. Scripts/`, resultados em `02. Resultados/`. O texto do TCC não foi alterado.

## Síntese

| Item | Pergunta | Resultado | Critério |
|---|---|---|---|
| 2.1 | A prorrogação com a mesma entidade (2023–2026) produz pico de saída? | Não: J_P = 0,44 p.p. (p 0,092; DMD 0,81). Na troca, 4,97 (p 0,004). Diferença 4,53 (p 0,001) | C2.1a e C2.1b atingidos |
| 2.2 | A troca rompe a equipe? | Sim. Perda do médico +7,1 p.p./mês (p 0,007); perda do par +2,4 (p 0,001); equipes sem médico +10,0 (p 0,008). Prorrogação sem efeito | C2.2a, C2.2b e C2.2c atingidos |
| 2.3 | Quem fica na unidade muda de empregador? | Sim: em k +3, 77% dos que seguem na unidade já estão com o novo empregador, contra 0,1% nas prorrogações (diferença de 0,77; IC 0,64 a 0,88). Na troca, 53% do estoque é recontratado na mesma unidade, 11% vai para outra unidade e 17% sai da ESF do município | C2.3 e C2.3-base atingidos |
| 2.4 | A prorrogação gera rescisão em massa na folha? | Não: 1,16% da folha por mês em k 0 a +2, contra 1,03% nos demais meses; máximo de 8,8% num mês | C2.4 atingido |
| 2.5 | A RAIS mostra demissão em massa nas prorrogações de 2023? | Não: no máximo 11 demissões sem justa causa por mês em 2023, contra 214 num mês de troca em 2022 | R2.5 atingida |
| 2.6 | O proxy nacional corresponde a trocas reais? | Em parte: 1 C, 3 P, 3 X (artefato de CNPJ municipal) e 17 N; 8 de 24 envolvem programas federais. Sem os eventos públicos, J se mantém (TT 6,79; PT 5,55; TP 7,31) | C2.6a e C2.6b não atingidos |

## 2.1 Placebo contemporâneo das prorrogações

**Dados.** CNES-PF de jul/2023 a out/2026 baixado com o mesmo script do painel mensal (40 arquivos PFRJ). O painel AP-mês ampliado (jul/2018 a set/2026, 990 AP-mês) reproduz exatamente o painel original nos 590 meses comuns (diferença máxima de y1 = 0).

**Resultados (M-JP; arquivo F2_21_placebo_prorrogacoes.csv).**

| Desfecho | J_T (trocas) | p | J_P (prorrogações) | p | DMD 80% de J_P |
|---|---|---|---|---|---|
| y1, saída da unidade | 4,97 | 0,004 | 0,44 | 0,092 | 0,81 |
| y1, diferença J_T − J_P | 4,53 | 0,001 | — | — | — |
| y2, saída da ESF do município | 2,70 | 0,004 | 0,15 | 0,58 | — |
| y3, mudança do tipo de vínculo | 3,96 | 0,019 | 0,01 | 0,99 | — |

- **C2.1a atingido:** J_P tem p ≥ 0,05 e fica bem abaixo de 2,44. O teste tem poder: o DMD é de 0,81 p.p., um sexto do efeito da troca.
- **C2.1b atingido:** a saída na troca é maior que na prorrogação (diferença de 4,53; p 0,001).
- Na prorrogação, o tipo de vínculo de quem fica não muda (y3 = 0,01). Na troca, muda (3,96).
- O J_T no painel ampliado (4,97) praticamente repete o original (4,87).

**Sensibilidades (arquivo F2_21_sensibilidades.csv).**

| Variante | J_P | p |
|---|---|---|
| S1, só prorrogações de 24 meses | 0,62 | 0,23 |
| S2, sem eventos de 2026 | 0,05 | 0,86 |
| S3, sem as prorrogações de 2023 do painel original | 0,42 | 0,45 |

**Estudo de evento e um artefato identificado (diagnóstico posterior, descritivo).**
- O estudo de evento das prorrogações é plano em k −3 a +1 (de −0,67 a 0,87). Em k +2, porém, aparece 2,28 (p 0,021).
- Esse valor vem de um único AP-mês: AP 2.2 em mai/2026, com y1 = 33,8%.
- A causa é uma recodificação de CBO. Ali, 42 médicos passaram de 225142 (médico da ESF) para 225130 (médico de família e comunidade), na mesma unidade e com o mesmo vínculo.
- No município, o CBO 225130 em unidades com ESF passou de 1 a 5 registros por mês (2018–2025) para 50 em mar/2026 e 90 em mai/2026.
- Portanto, o resultado principal inclui um artefato que joga contra a previsão e, mesmo assim, atende ao critério. Sem 2026 (S2, pré-registrada), J_P cai para 0,05.
- Nota: o arquivo PF de set/2024 tem menos linhas que os vizinhos (224 mil contra cerca de 243 mil). O EF de mês absorve o choque comum.

## 2.2 Estabilidade da equipe (BASE_DE_DADOS_CNES)

**Dados.**
- Foram baixados só os membros rlEstabEquipeProf e tbEquipe do ZIP mensal, por leitura parcial, para jun/2018 a out/2026 (101 meses, cerca de 2 GB transferidos em vez de 55 GB).
- Os arquivos guardados contêm só o Rio, sem nome, registro em conselho ou usuário operador.
- O identificador da pessoa (CO_PROFISSIONAL_SUS) é estável entre meses: 97% de sobreposição de um mês para o seguinte.
- O CBO de médico usa os grupos 2251 a 2253, o que torna a medida imune à recodificação de 2026.
- Desvio declarado: foi aplicado o corte de AP-mês com pelo menos 10 equipes, análogo ao estoque ≥ 10 do painel original. O protocolo não o mencionava.

**Resultados (arquivos F2_22_equipes_a.csv e F2_22_equipes_b.csv; médias do painel entre 2018 e 2026).**

| Desfecho (% por AP-mês) | Média | J_T | p | J_P | p |
|---|---|---|---|---|---|
| z1, equipe perde todos os médicos de t−1 | 4 a 9 | **7,08** | 0,007 | 0,55 | 0,20 |
| z1, diferença J_T − J_P | — | 6,53 | 0,005 | — | — |
| z2, perde médico e enfermeiro juntos | 0,1 a 1,4 | **2,41** | 0,001 | 0,06 | 0,61 |
| z2, diferença J_T − J_P | — | 2,36 | 0,0004 | — | — |
| z3, equipes sem médico (nível) | 6 a 18 | **9,98** | 0,008 | 0,84 | 0,66 |
| z4, ACS de t−1 que saem da equipe | 1 a 9 | **4,25** | 0,002 | −1,37 | 0,064 |
| z5, equipe desativada | ~0 | 0,00 | 0,97 | 0,04 | 0,22 |

Leitura:
- Em cada mês da janela da troca, 7 p.p. a mais das equipes perdem todos os seus médicos. Nos três meses, isso dá cerca de 21 p.p. das equipes.
- A perda simultânea do médico e do enfermeiro, rara fora das trocas (cerca de 0,5% ao mês), sobe 2,4 p.p. ao mês.
- A parcela de equipes sem nenhum médico sobe 10 p.p.
- Os ACS também saem (+4,2 p.p.).
- A equipe como estrutura permanece: o INE não é desativado. O que se perde são as pessoas.
- A prorrogação não produz nada disso.
- Os três critérios (C2.2a, C2.2b e C2.2c) foram atingidos. Com Holm sobre os cinco testes confirmatórios de 2.1 e 2.2 (p de 0,0004 a 0,0072), todos seguem abaixo de 0,05.

**Vacância (arquivo F2_22_vacancia.csv): meses até haver de novo médico na equipe que perdeu os seus.**

| Grupo | Perdas | Reposto no mesmo mês | Mediana | 3 meses ou mais | P90 |
|---|---|---|---|---|---|
| Troca, k 0 a +2 | 705 | 43% | 1 | 29,5% | 9 |
| Prorrogação, k 0 a +2 | 419 | 66% | 0 | 6,5% | 2 |
| Fora de ±12 de qualquer evento | 813 | 50% | 1 | 20,8% | 6 |

Na troca, quase um terço das equipes que perdem o médico fica três meses ou mais sem médico, e 10% ficam nove meses ou mais. Isso qualifica a afirmação anterior de "vacância médica curta": a mediana é curta, mas a cauda é longa.

## 2.3 Trajetória individual

**Protocolo e adendos.**
- Adendo 1: corrige a viabilidade e troca a fonte para o extrato da pasta 13/04.
- Adendo 2: registrado 18 segundos depois e antes de qualquer contagem. O extrato vai até dez./2024, não até out./2022, o que permite manter a comparação original com 9 prorrogações (2023–2024).
- Arquivos: F2_23_trajetoria_por_evento.csv, F2_23_janelas_base.csv, F2_23_criterio.csv e F2_23_viabilidade_cnpj.csv.

**Viabilidade.** Fora dos vínculos empregatícios (tratados como empregador público), o CNPJ vazio fica entre 0% e 5,4% em todos os meses k −1. O item segue.

**Situação em k +3 de quem estava na AP em k −1 (médicos e enfermeiros da ESF, não residentes; média entre eventos):**

| | Trocas (20) | Prorrogações (9) | Janelas-base (66) |
|---|---|---|---|
| A, mesma unidade, novo empregador | **52,8%** | 0,1% | 0,6% |
| B, mesma unidade, mesmo empregador | 15,7% | **85,5%** | 83,5% |
| Mesma unidade, empregador indeterminado | 3,3% | 1,0% | 1,4% |
| C, outra unidade do município | 10,9% | 5,4% | 4,9% |
| D, fora da ESF do município | 17,2% | 7,9% | 9,6% |
| A/(A+B) | **0,77** | 0,001 | 0,006 |

- **C2.3 atingido:** a diferença A/(A+B) entre trocas e prorrogações é de 0,77 (IC 95% de 0,64 a 0,88).
- **C2.3-base atingido:** a diferença entre troca e base da mesma AP é de 0,78 (IC de 0,59 a 0,93). Só cinco APs têm janelas-base limpas, porque entre 2019 e 2024 os eventos são densos.
- **Em k +6:** nas trocas, A = 49%, C = 15% e D = 22%. Nas prorrogações, B = 79% e D = 13%.
- **Momento da mudança:** nas trocas, a maioria dos que ficam aparece com o novo empregador já em k +1 ou k +2 (primeiro k com A > B: mediana de 0 a 1).

Exceções que confirmam o desenho:
- **5.1/2020 (IPCEP → RioSaúde):** A = 0 e B = 69%, isto é, o empregador não mudou no cadastro. É o caso já conhecido de empregador mantido.
- **1.0/2019 (A/(A+B) = 0,19) e 3.1/2020 (0,42):** o cadastro do novo empregador atrasou, como já observado na frente "ordem da transição".

**Leitura.**
- Na troca, a maior parte de quem fica é recontratada pela nova entidade na mesma unidade. A ruptura do vínculo atinge quase todos, inclusive quem fica.
- Uma parte maior do que o normal sai: para outra unidade, o dobro da prorrogação, ou para fora da ESF do município, de 17% contra 8%.
- Na prorrogação, quem fica mantém o empregador.
- Isso fecha o elo do mecanismo: troca → mudança de empregador de praticamente toda a equipe → nova decisão de permanência → saída acima do normal.
- O pedido à SMS (item A1) continua útil para o motivo do desligamento, que o CNES não registra.

## 2.4 Rescisões na folha (CODESP)

**Dados.** Foram baixados 426 relatórios de CAP (prorrogações de k −9 a +9 e trocas de 2021–2022 de k −3 a +3). Os relatórios combinados de CAP com UPA (2.1 Rocinha e 3.1 Alemão) entraram porque cobrem o contrato da AP. É um desvio declarado: o protocolo excluía relatórios de UPA.

**Prorrogações (24 de 24 com relatório em k −1; arquivos F2_24_taxa_rescisao_por_evento.csv e F2_24_criterio.csv).**
- A taxa média de rescisão em k 0 a +2 é de 1,16% da folha por mês, contra 1,03% nos meses de referência (razão de 1,13).
- Nenhum evento passa de 10% num mês. O máximo é de 8,8%, na AP 5.1 em set/2025 (k +2 da prorrogação de jul/2025), um mês isolado.
- **C2.4 atingido:** a prorrogação não gera rescisão em massa.

**Trocas de 2021–2022.** Não há relatório da entidade que sai a partir do mês da troca em nenhum dos 10 eventos. Isso confirma a lacuna já vista em 14/11, e o mês da rescisão coletiva segue sem relatório público. Nos três meses anteriores, a entidade que sai rescinde de 0% a 6,1% da folha por mês, sem rescisão antecipada em massa.

## Implicações (a aplicar quando a edição do texto for liberada)

1. O placebo contemporâneo resolve o limite do item 1.4. Em 2023–2026, com estoques grandes e poder alto, a prorrogação não produz pico de saída, não muda o vínculo, não desfaz a equipe e não gera rescisão. A troca produz tudo isso.
2. A perda tem tradução no nível do cuidado. A equipe perde o seu médico (+21 p.p. em três meses) e o par médico–enfermeiro. Quase um terço dessas equipes fica três meses ou mais sem médico. Esse é o elo entre a saída de pessoas e a longitudinalidade.
3. A frase "vacância médica curta" deve ser substituída pela distribuição: mediana de 1 mês, mas 29,5% com três meses ou mais e P90 de 9 meses.
4. Na troca, 77% dos que seguem na unidade são recontratados pela nova entidade até k +3, contra 0,1% nas prorrogações (item 2.3). A ruptura do vínculo é geral, e a saída acima do normal acontece sobre essa ruptura. O motivo do desligamento depende do pedido à SMS (item A1).
5. Registrar o artefato de 2026 (CBO 225130) como cuidado para quem usar o CNES-PF recente.

## 2.6 Validação documental do proxy nacional

Protocolo 00_PROTOCOLO_FASE2_item26.md (registro 2026-11-24T13:10:09Z, md5 90946a71dac4ba7ad36e15a5a7cbfa0d). Arquivos: F2_26_amostra_blocos.csv, F2_26_classificacao.csv e F2_26_reestimacao_sem_PUB.csv.

**Amostra.** Foram sorteados 24 blocos, 8 por tipo (TT, PT e TP), da amostra principal da réplica estendida.

**Classificação.**

| Classe | TT | PT | TP | Total |
|---|---|---|---|---|
| C, confirmado | 1 | 0 | 0 | 1 |
| P, parcial | 2 | 1 | 0 | 3 |
| X, contradito | 0 | 1 | 2 | 3 |
| N, não localizado | 5 | 6 | 6 | 17 |

- **C2.6a não atingido:** a parcela C entre os conclusivos é de 1 em 4 (25%).
- **C2.6b não atingido:** C ou P em 4 de 24 blocos (17%).
- **C (Porto Alegre, nov./2020).** A extinção do IMESF levou à assunção das unidades pela Santa Casa, Divina Providência e Vila Nova, com avisos prévios em out./2020 e demissões em dez./2020.
- **P.**
  - Porto Alegre, 2023: as duas entidades geriam a APS no período.
  - Nova Iguaçu, 2024: chamamento de OS para a APS em 2023, mas sem a empresa B.
  - Cariacica, 2024: a AgSUS passou a contratar médicos do Mais Médicos pela CLT, mas sem menção ao município.
- **X.** Três casos (Caxias, Francisco Beltrão e Januária) não são troca. O "empregador" muda entre o CNPJ do próprio município e o campo vazio, que o método lê como "próprio". É artefato de cadastro.
- **Programas federais.** Oito dos 24 blocos envolvem o Ministério da Saúde como empregador (SGTES, FNS ou AgSUS), isto é, programas de provimento federais como o Mais Médicos. São mudanças reais de empregador, mas não trocas de gestão por organização social.
- **Limites.**
  - A busca na web tem baixo rendimento em municípios pequenos.
  - Dez blocos ficaram sem busca específica: os três X, classificados pelo próprio cadastro, e sete sem busca, quase todos de programa federal.
  - A ausência de documento não prova ausência de mudança.

**Reestimação (protocolo).** Com 1 bloco C e 4 blocos C ou P, a reestimação restrita prevista no protocolo não é informativa e não foi feita.

**Teste posterior, não registrado, motivado pelos achados X e federais.** Reestimei a réplica estendida excluindo todos os eventos em que A ou B é ente público (grupo PUB): Ministério da Saúde, FNS, AgSUS e CNPJ de município.

| Tipo | J, amostra completa | Blocos PUB | J sem PUB | p | Blocos restantes |
|---|---|---|---|---|---|
| TT | 5,67 (p 0,012) | 35% | **6,79** | 0,011 | 88 |
| PT | 5,51 (p < 0,001) | 49% | **5,55** | < 0,001 | 330 |
| TP | 6,97 (p < 0,001) | 69% | **7,31** | < 0,001 | 100 |

(CR1 por município; o painel de controle permanece.)

**Leitura.**
- O proxy nacional mistura trocas reais de gestão com programas federais e alguns artefatos de cadastro. A validação documental não confirma a precisão registrada.
- Mesmo assim, o efeito não vem dessas fontes: ao retirá-las, J se mantém ou aumenta nos três tipos.
- O texto deve descrever o evento nacional como "mudança do empregador principal dos vínculos de ESF", e não como "troca de OS". Deve também apresentar a especificação sem PUB como robustez, rotulada como posterior.

## 2.5 RAIS 2023 (exploratório, com regra registrada)

Protocolo 00_PROTOCOLO_FASE2_item25.md (registro 2026-11-24T13:14:34Z, md5 8dad82d06389a9ed1a721cddd77796ef). Arquivos: F2_25_rais_series.csv e F2_25_regra.csv.

**Desvio declarado.**
- Só 2023 foi baixado. O servidor do PDET entregou cerca de 0,4 MB/s, e cada arquivo tem 0,7 GB. 2024 e 2025 exigiriam dezenas de execuções.
- O ano de 2023 concentra seis dos meses de prorrogação.
- O layout de 2023 mudou (vírgula e aspas), então foi escrito um filtro equivalente (08_filtra_rais2023.py): 47.930 vínculos no Rio com CBO de ESF e correlatos.

**Demissões sem justa causa (motivo 11), médicos e enfermeiros da ESF em OS, por mês:**

| Mês | 2021 | 2022 | 2023 |
|---|---|---|---|
| jan | 0 | 4 | 2 |
| fev | 67 | 6 | 9 |
| mar | 0 | 8 | 8 |
| abr | 3 | **53** | 11 |
| mai | 15 | **70** | 6 |
| jun | 3 | 5 | 3 |
| jul | **98** | **214** | 1 |
| ago | **87** | 11 | 11 |
| set | 2 | 18 | 4 |
| out | 0 | 19 | 4 |
| nov | 2 | 20 | 6 |
| dez | 2 | 7 | 0 |

- **R2.5 SUPORTADA:** em 2023, ano de seis meses de prorrogação, nenhum mês passa de 11 demissões sem justa causa.
- Em 2022, nas trocas de abr. a jul., chegaram a 214 num mês. Em 2021, a RioSaúde rescindiu em jul. e ago.
- Os pedidos de demissão (motivo 21) de 2023 ficam entre 37 e 53 por mês, com pico de 122 em março, um mês de prorrogação, e sem demissão sem justa causa associada.
- Transferências entre empregadores (motivos 30/31) são raras em todos os anos (de 0 a 43 por ano): as transições não usam a transferência.
- A série por entidade com o bairro da sede não foi feita, como previsto no protocolo.

## Correção ao item 2.3 (erro meu, identificado durante o 2.6)

- A regra de viabilidade do 2.3 foi avaliada num único mês, mar./2021. É um mês atípico: a RioSaúde, empresa pública, empregava as equipes das APs 2.1, 3.1, 5.1 e 5.2, e seus vínculos empregatícios aparecem sem CNPJ. Os residentes também entraram nessa conta.
- No extrato de ESF já baixado (13/04, 2019–2022), os vínculos das OS do Rio aparecem como "intermediado" (08), com o CNPJ da OS preenchido.
- O campo vazio atinge 17% a 18% de todas as linhas em dez./2019, mar./2020, dez./2021 e jun./2022, residentes incluídos. Sem os residentes, a conta aproximada de dez./2019 dá cerca de 7%, abaixo do limite de 30%; o valor exato será calculado no adendo.
- Portanto, a conclusão "inviável" estava errada. O 2.3 foi executado com o extrato de 2019–2024 (adendos 1 e 2), tratando o CNPJ vazio com vínculo 01 como empregador público (RioSaúde ou município).
- A viabilidade foi recalculada em todos os meses k −1: o máximo foi de 5,4%.

## Pendentes
- RAIS 2024 e 2025, se a banda do PDET permitir.
