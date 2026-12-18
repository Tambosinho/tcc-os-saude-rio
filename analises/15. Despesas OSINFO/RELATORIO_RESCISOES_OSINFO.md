# RELATÓRIO — RESCISÕES PAGAS NAS TROCAS (OSINFO / CONTAS TRANSPARENTES)

- **Protocolo:** 00_PROTOCOLO_RESCISOES_OSINFO.md, md5 b8adb998d15814a1049dfe002041cda9, registrado em 2026-11-23T15:00:18Z.
- **Scripts:** 00_perfil, 01_agrega, 02_testes e 03_complementos (este último com a parte não registrada).
- **Resultados:** OS_resultados_por_evento.csv, OS_resultados_com_estoque.csv e OS_serie_docs_rescisao_m-6_m+6.csv.
- **Dados:** três exportações feitas por João em 23/11/2026, com 7,73 milhões de linhas. Ficam fora as linhas de UPA, hospital, maternidade, CER e coordenação. Nenhum nome é exportado.

## Veredito pelas regras registradas
- **R-Q1 (rescisão coletiva): NÃO SUPORTADA.** Só 8 das 18 trocas têm RC ≥ 5 e pelo menos 30 pessoas.
- **R-Q2 (controles): REFUTADA.**
  - C1 (5.1/2020, a RioSaúde já era a empregadora) cumpre a previsão: 13 pessoas, RC 1,4.
  - C2 (AP 4.0 em jan/2020, CEP 28 → CEPP, mesmo CNPJ) não cumpre: 154 pessoas rescindidas, com base zero.

## Diagnóstico (não registrado): a métrica de pessoas e documentos não é comparável entre as OS
A forma de lançar a rescisão no OSINFO muda de uma OS para outra:

| OS | Como lança | Pessoas distintas na janela | Valor médio por documento |
|---|---|---|---|
| Viva Rio, Gnosis, FAS/CEPP | **Um documento por trabalhador** (1,0 a 2,2 documentos por pessoa) | | R$ 3,2 mil a R$ 10,2 mil |
| SPDM | **Documento agregado** sob um único nome | 1 por janela | |
| IDEIAS | Documento agregado | 24 | |
| IABAS | Documento agregado | cerca de 100, com R$ 18 milhões | |
| RioSaúde | **Vários documentos por pessoa** (5,8 a 15,3), de valor baixo | | |

A RioSaúde também tem muitas rescisões fora das trocas, o que eleva a base. Com isso, a contagem de pessoas e a razão de concentração (RC) só medem bem a rescisão nas OS que lançam um documento por trabalhador.

## O que os dados mostram nas OS que lançam por trabalhador (exploratório)
Pessoas rescindidas na janela da troca, comparadas ao estoque ESF do CNES (todas as CBOs) nas unidades que trocaram de empregador:

| Troca | OS que sai | Pessoas rescindidas | Estoque ESF | Pessoas/estoque | RC |
|---|---|---|---|---|---|
| 2.1/2020 | Viva Rio | 782 | 404 | 1,94 | 14,6 |
| 3.1/2020 | Viva Rio | 1.915 | 1.352 | 1,42 | 19,0 |
| 3.3/2020 (resilição) | Viva Rio | 1.559 | — | — | 14,6 |
| 4.0/2020 | FAS/CEPP | 556 | 583 | 0,95 | 962 |
| 2.2/2021 | Gnosis | 315 | 247 | 1,28 | 16,2 |
| 5.3/2021 | FAS/CEPP | 1.124 | 722 | 1,56 | 41,3 |
| 4.0/2022 | Gnosis | 1.079 | 701 | 1,54 | 58,1 |

**Leitura:** nas sete trocas em que é possível contar pessoas, **toda a força de trabalho foi rescindida**. A razão fica entre 1 e 2 porque o contrato cobre também quem não está nas CBOs da ESF. Nos meses normais, as rescisões são poucas.

**Os controles:**
- **C1 (5.1/2020):** a gestão mudou, mas o empregador RioSaúde foi mantido, e só houve 13 rescisões. Isso é compatível com a ideia de que, sem mudança de empregador, não há rescisão coletiva.
- **C2 (AP 4.0 em jan/2020):** mesmo CNPJ, mas com contrato novo, e houve 154 rescisões. O número de equipes não mudou (91), e médicos e enfermeiros caíram de 224 para 208.
  - **Conclusão:** um contrato novo da mesma entidade também pode gerar rescisões, ainda que parciais. Logo, o CNPJ não garante continuidade do vínculo. Isso enfraquece a premissa usada na frente 6 (R1).

## Valores pagos (registrado como descritivo Q3)
- **Soma bruta** das rescisões nas janelas das 18 trocas: **R$ 164,5 milhões** (R$ de 2025).
  - O valor inclui as rescisões normais do período; o excesso sobre a base não foi registrado.
  - Nas OS com lançamento agregado, o valor inclui tudo o que foi lançado na janela.
- **Excesso de FGTS** na janela em relação à base: R$ 91,4 milhões.
- **Viva Rio, 2020 (APs 2.1, 3.1 e 3.3):** R$ 57,7 milhões em rescisões nas janelas, mais R$ 38,2 milhões de excesso de FGTS. Para comparação, os repasses finais documentados somam R$ 110,8 milhões nominais.

## Implicações para o TCC
1. **Pode afirmar:**
   - nas trocas com mudança de empregador em que o lançamento é por trabalhador (sete casos), a OS que sai rescindiu toda a força de trabalho, com valores pagos documentados;
   - no caso em que o empregador foi mantido (5.1/2020), não houve rescisão coletiva.
2. **Não pode afirmar:**
   - que todas as trocas tiveram rescisão coletiva, porque as regras registradas não foram cumpridas e a mensuração falha em SPDM, IDEIAS, IABAS e RioSaúde;
   - que o mesmo CNPJ garante a continuidade do vínculo (controle C2).
3. **Custo:** use só os valores pagos documentados, troca a troca e com a ressalva da soma bruta. Não use o modelo de premissas.
