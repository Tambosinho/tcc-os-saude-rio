# Relatório da Fase 2 (Revisão 5.0), itens 2.1 a 2.4

Execução em 24/11/2026. Cada item tem protocolo registrado antes do download e da estimação:

| Protocolo | Registro (UTC) | md5 |
|---|---|---|
| 00_PROTOCOLO_FASE2_item21.md | 2026-11-24T11:00:23Z | 68a44012698348a6683fa9da5c00f0f0 |
| 00_PROTOCOLO_FASE2_itens22_23.md | 2026-11-24T11:18:53Z | 8e5c0a9465e63e1a9db94f371b412fcf |
| 00_PROTOCOLO_FASE2_item24.md | 2026-11-24T12:00:48Z | 74ad999f071bff518eada33da77b3998 |

Inferência em todos os modelos: EF de AP e de mês, CR1 por AP (10 clusters), WCR restrito com pesos de Webb, 9.999 réplicas, semente 20261124. Scripts em `01. Scripts/`, resultados em `02. Resultados/`. O texto do TCC não foi alterado.

## Síntese

| Item | Pergunta | Resultado | Critério |
|---|---|---|---|
| 2.1 | A prorrogação com a mesma entidade (2023–2026) produz pico de saída? | Não: J_P = 0,44 p.p. (p 0,092; DMD 0,81). Na troca, 4,97 (p 0,004). Diferença 4,53 (p 0,001) | C2.1a e C2.1b atingidos |
| 2.2 | A troca rompe a equipe? | Sim. Perda do médico +7,1 p.p./mês (p 0,007); perda do par +2,4 (p 0,001); equipes sem médico +10,0 (p 0,008). Prorrogação sem efeito | C2.2a, C2.2b e C2.2c atingidos |
| 2.3 | Quem fica na unidade muda de empregador? | Inviável no CNES: CNPJ do empregador vazio em 45% dos médicos e enfermeiros da ESF e em 100% dos vínculos CLT | Regra de viabilidade acionada |
| 2.4 | A prorrogação gera rescisão em massa na folha? | Não: 1,16% da folha por mês em k 0 a +2, contra 1,03% nos demais meses; máximo de 8,8% num mês | C2.4 atingido |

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

- A regra de viabilidade registrada foi acionada.
- Em tbCargaHorariaSus (mar/2021, membro baixado só para o teste), o CNPJ do empregador está vazio em 45% das linhas de médicos e enfermeiros de equipes de saúde da família. O limite registrado era 30%.
- O CNPJ só é preenchido nos vínculos autônomos e intermediados (0% vazio). Nos vínculos CLT, está vazio em 100% das linhas.
- Assim, a mudança de empregador de quem fica não é observável no CNES para a maioria dos trabalhadores. O item não foi executado.
- O dado necessário é o item A1 do pedido à SMS (admissões e desligamentos com o mesmo pseudônimo entre entidades).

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
4. A recontratação de quem fica pela nova entidade não é observável em dados públicos. Ela depende do pedido à SMS (item A1).
5. Registrar o artefato de 2026 (CBO 225130) como cuidado para quem usar o CNES-PF recente.

## Pendentes da Fase 2
- 2.5 RAIS (motivos de transferência, série por entidade): exploratório, cerca de 0,7 GB por ano.
- 2.6 Validação do proxy nacional: conferência documental de 20 a 30 mudanças de empregador.
