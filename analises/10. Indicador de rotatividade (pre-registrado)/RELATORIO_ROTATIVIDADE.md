# Indicador contratual de rotatividade: presença nos contratos e cumprimento estimado

Pré-registro: `00_PRE_REGISTRO_ROTATIVIDADE.md` (23:05 UTC de 21/11/2026, md5 b25cbebd…), antes da busca e do cálculo.
Todo resultado está relatado. O que não estava no registro está marcado como exploratório.

## R1: o indicador existe em cada geração de contrato?

| Geração | Contratos lidos | Indicador de rotatividade da ESF | Meta | Ligação com pagamento |
|---|---|---|---|---|
| 2009–2011 | 15 (3 PDFs incompletos) | não (0 de 12 verificáveis) | – | – |
| 2013–2015 | 11 | sim (11 de 11) | máx. 15% por trimestre | parte variável 01 |
| 2019–2020 | 7 | não (0 de 7) | – | – |
| 2021–2022 | 10 | sim (9 de 10) | máx. 15% em 6 contratos; ≤ 5% em 3 | parte variável 01 |

**2009–2011.**
- O indicador não existe. A "análise da rotatividade dos profissionais de saúde" aparece só como um dos métodos de acompanhamento da Comissão Técnica de Acompanhamento (CTA), sem fórmula nem meta.
- Os contratos de 2011 já têm parte variável 01, mas sem esse indicador. No 002/2011 (AP 5.1) são 15 indicadores, e um deles é o cadastro dos profissionais no SCNES, com meta de 90% (fim do quadro conferido na imagem).

**2013–2015.**
- O indicador 18 tem fonte CNES, apuração trimestral e meta máxima de 15%.
- Nos 11 contratos, ele está no quadro da parte variável 01, que paga até 2% do valor por faixas: 80 a 100% das metas cumpridas dão o valor integral; 60 a 79%, a metade.

**2019–2020 (emergenciais e contratos da crise).**
- O modelo muda para Partes 1, 2 e 3, com avaliação mensal. A renovação exige cumprir 80% das metas. Não há indicador de rotatividade.
- Em 025/2019 (AP 1.0), conferido na imagem, a Parte 1 traz:
  - monitoramento da vacância médica (eSF com médico, meta 100%, mensal);
  - regularidade cadastral dos profissionais no SCNES (meta 90%).
- A Parte 3 traz a "reserva financeira destinada ao provisionamento", com meta de 100% e peso de 2,25%.
- Os demais seis contratos têm o mesmo modelo (texto de vacância médica encontrado no OCR) e nenhuma ocorrência do indicador.

**2021–2022.** O indicador volta à parte variável 01, que passa a exigir também equipes completas no SCNES para o pagamento integral.
- Meta "Máx 15%", conferida na imagem: 003/2021 (2.2), 007/2021 (3.2), 002/2021 (3.3), 009/2021 (5.1), 004/2021 (5.3) e 002/2021 (5.2).
- Meta "≤ 5%", conferida na imagem: 001/2021 (3.1), 006/2022 (1.0) e 001/2022 (4.0).
- O 002/2021 (2.1, Gnosis) só tem a taxa de *turnover* da UPA: meta ≤ 3,5, mensal, com peso de 0,24% do contrato. Não há indicador para a ESF.

**Leitura.**
- O indicador foi criado com a segunda geração de contratos (2013).
- Ele sumiu dos contratos assinados nas trocas de 2019–2020, justamente quando a troca concentrou as saídas, e voltou em 2021–2022, em parte com meta mais rígida.
- Isso é um fato documental. Não se testou por que a SMS mudou o modelo.

## R2: rotatividade trimestral calculada no CNES (cumprimento estimado, não oficial)

A fórmula do contrato foi aplicada aos médicos e enfermeiros da ESF de cada AP. A taxa é a média de demissões e admissões no trimestre, dividida pelo estoque no fim do trimestre anterior.

| Período | AP-trimestres | Média | Mediana | Acima de 15% |
|---|---|---|---|---|
| 2010–2015 | 240 | 18,3% | 13,2% | 39,6% |
| 2018–2023 | 200 | 13,1% | 12,2% | 28,0% |
| 2018–2023, sem troca no trimestre nem no anterior | 160 | 11,6% | 11,3% | 19% |
| 2018–2023, trimestre da troca (T0) | 20 | 20,4% | 19,6% | 75% |
| 2018–2023, trimestre seguinte (T1) | 20 | 17,4% | 15,8% | 55% |

- Nos 25 trimestres de troca (2011–2022), 80% passaram de 15%. Exemplos: AP 5.3 em 2020T4, 34,9%; AP 2.1 em 2020T1, 31,7%; AP 1.0 em 2019T4, 30,4%.
- As médias de 2010–2011 sofrem com estoques pequenos (14 a 49 profissionais), o que infla a AP 3.2 (média de 38,7%).

## R3: a troca eleva a rotatividade contratual? Critério C-R3 cumprido.

Modelo com efeitos fixos de AP e de trimestre e p-valor por *wild cluster bootstrap*.

| Regressor | Coeficiente (p.p.) | EP | p (WCR) |
|---|---|---|---|
| T0, trocas de 2019–2022 | **+10,46** | 2,23 | **0,005** |
| T1, trocas de 2019–2022 | +6,70 | 2,24 | 0,001 |
| T0, trocas de 2011–2015 | −19,57 | 26,01 | 0,45 (DMD 82; sem informação) |
| T1, trocas de 2011–2015 | −7,62 | 7,52 | 0,32 |

- **Leitura:** uma troca de 2019–2022 acrescenta cerca de 10 p.p. à rotatividade contratual no trimestre em que ocorre. Isso equivale a quase toda a folga entre a média sem troca (11,6%) e a meta de 15%.
- **2011–2015:** o teste não informa, por causa do ruído dos estoques pequenos de 2010–2011.

**Exploratório (fora do registro).**
- 97,5% dos AP-trimestres de 2018–2023 passam de 5%.
- Nas APs com meta ≤ 5%, todos os trimestres medidos depois do contrato novo passaram da meta: 9 de 9 na AP 3.1 desde 2021T2; 8 de 8 nas APs 1.0 e 4.0 desde 2022T3.
- Nas seis APs com meta de 15%, 30% dos trimestres entre 2021T2 e 2023T2 passaram de 15%.

## Limites
- O contrato inclui técnicos, ACS e saúde bucal (a equipe mínima), que ficaram fora do cálculo.
- O CNES não mostra licenças nem entradas e saídas dentro do mesmo trimestre.
- O valor oficial apurado pela CTA não está disponível.
- Numa troca, a apuração oficial pode contar como admissão quem foi recontratado pela nova OS. O CNES, que segue o CPF, não conta. Nos trimestres de troca, a medida aqui é provavelmente conservadora.
- A presença do indicador foi conferida na imagem em 13 contratos. Nos demais, pelo OCR (tesseract, 130–200 dpi).
  - A ausência nos contratos de 2019–2020 foi conferida na imagem só no 025/2019. Nos outros seis, pelo OCR.

## Arquivos
- Tabelas:
  - `02. Resultados/R1_indicador_por_contrato.csv`
  - `02. Resultados/R2_rotatividade_ap_trimestre.csv`
  - `02. Resultados/R3_resultados.csv`
- Script: `01. Scripts/01_rotatividade_trimestral.py`
- Textos de OCR:
  - `04. Textos OCR/ocr_contratos_2009_2011.zip`
  - `04. Textos OCR/ocr_contratos_2019_2022_130dpi.zip`
- Páginas conferidas: `03. Paginas conferidas`.
