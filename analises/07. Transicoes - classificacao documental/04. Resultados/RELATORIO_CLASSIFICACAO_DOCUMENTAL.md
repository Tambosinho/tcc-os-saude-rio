# Classificação documental das transições e teste da afirmação B (20/11/2026)

**Afirmação testada (B):** transições desorganizadas custam mais permanência que transições organizadas.

**Procedimento:**
1. O livro de códigos (`00_LIVRO_DE_CODIGOS.md`, registrado às 22:10, md5 11a047d6…) foi gravado antes de abrir os documentos.
2. As 25 trocas foram codificadas com evidência documental (`D3_codificacao_25_trocas.csv`).
3. A codificação foi fechada às 22:26 (md5 84ba967f…), antes do teste.
4. Rodou-se o teste definido no livro.

## Documentos usados
- 61 extratos de PDFs da CTGOS/SMS-Rio (contratos, aditivos, termos de resilição, rescisão e encerramento), com OCR em português: `02. Paginas extraidas` e `03. Textos OCR`.
- Relatório de monitoramento da RioSaúde (Controladoria, jun/2022), para as vigências dos convênios.
- Mapa dos documentos: `02. Paginas extraidas/00_mapa_documentos.csv`.

## Codificação (regra principal: desorganizada = término antecipado OU seleção emergencial)

| Classe | Trocas |
|---|---|
| Organizada (8) | 1.0/2019, 2.2/2015, 2.2/2021, 3.2/2021, 4.0/2020, 5.1/2020, 5.2/2020, 5.3/2020 |
| Desorganizada (13) | 1.0/2022, 2.1/2020, 2.1/2021, 2.2/2011, 3.1/2020, 3.1/2021, 3.3/2021, 4.0/2011, 4.0/2019, 4.0/2022, 5.1/2021, 5.2/2021, 5.3/2021 |
| Indeterminada (4) | 1.0/2011 e 1.0/2013 (sem documentos de término e sem forma de seleção); 5.1/2019 e 5.2/2019 (IPCEP: contrato de 180 dias sem declaração de emergência nem número de convocação nas páginas lidas) |

Achados documentais relevantes por si:
- **Saídas do IABAS em 2019 terminaram no prazo.** Os contratos de 2015 tinham vigência até 30/06/2019 (APs 5.1 e 5.2) e 31/07/2019 (AP 4.0). O que caracteriza essas trocas é a entrada: contrato emergencial de 180 dias na AP 4.0 (CEP 28, CPEMERG 021/2019) e contratos de 180 dias do IPCEP nas APs 5.1 e 5.2, com um dia sem contrato (01/07/2019).
- **Resiliações da Viva Rio em 2020** (CG 019/2014, 030/2014 e 146/2014, art. 79, II, da Lei 8.666): previam "o aviso prévio de seus profissionais" a partir de 21/01/2020, um mês antes da saída. Ou seja, a troca é feita com o desligamento formal das equipes pela OS que sai.
- **Prorrogações "excepcionais" como ponte.** Em seis trocas, o contrato que saía foi prorrogado excepcionalmente por 12 a 24 meses, com cláusula de encerramento ao concluir o chamamento: 1.0/2019, 1.0/2022, 2.2/2021, 3.2/2021, 5.3/2020 e, antes, 3.1 (60 dias).
- **Nenhuma previsão de absorção do pessoal** do gestor anterior apareceu nas páginas lidas dos contratos que entram.
- **2011:** as duas transições do CIAP (APs 2.2 e 4.0) foram feitas sob intervenção judicial federal na OS que saía.

## Teste (D4; `D4_teste_permanencia.csv`)
Efeito sobre a permanência na unidade (p.p.), modelo M2; trocas indeterminadas fora da amostra na regra principal.

| Variante | Desorganizada | Organizada | Diferença (p) |
|---|---|---|---|
| **Principal (pré-registrada)** | **−8,04 (p 0,019; 11)** | **−6,65 (p 0,077; 8)** | **−1,39 (0,78)** |
| Sem as trocas de 2019 com corte | −5,59 (0,009; 10) | −6,25 (0,16; 8) | +0,66 (0,88) |
| S1: convênio conta como desorganizado | −7,65 (0,017; 13) | −6,95 (0,092; 6) | −0,70 (0,89) |
| S2: vigência curta conta como desorganizada | −10,25 (< 0,001; 13) | −7,01 (0,065; 8) | −3,23 (0,39) |
| Indeterminadas como organizadas | −8,16 (0,026; 11) | −8,29 (0,033; 12) | +0,13 (0,97) |
| Indeterminadas como desorganizadas | −9,06 (0,007; 15) | −6,62 (0,073; 8) | −2,44 (0,55) |
| S3: escore 0–3 (por ponto, além da troca) | | | −2,85 (0,33) |
| *Exploratória, não pré-registrada:* fins antecipados deduzidos de datas ou previstos no aditivo contados como regulares | −12,85 (0,031; 4) | −5,92 (0,040; 15) | −6,93 (0,060) |

## Leitura
1. **A afirmação B não se confirma com a definição documental pré-registrada.** Trocas organizadas e desorganizadas reduzem a permanência em magnitude parecida, e nenhuma variante pré-registrada mostra diferença significativa.
2. **Mesmo as trocas organizadas** (término no prazo e seleção por convocação pública) custam cerca de 6 a 7 p.p. de permanência. O custo está na troca de empregador em si (B4: renovação com o mesmo gestor não tem efeito), não na forma da transição.
3. **O episódio de 2019 continua excepcional** (−22 a −30 p.p., B3), mas não é captado pelos critérios documentais. Os contratos do IABAS terminaram no prazo; o que houve foi entrada emergencial ou de curta duração, num contexto de cortes. É um episódio de crise, não um tipo de transição que os documentos permitam generalizar.
4. **Pista exploratória.** Quando se separam as rupturas formais (resilição ou rescisão documentadas, ou contratação emergencial: 2.1/2020, 3.1/2020, 4.0/2019 e 5.3/2021) das demais, a diferença é de −6,9 p.p. (p 0,06). A variante foi definida depois de ver os dados e tem só quatro casos. Pode entrar no texto apenas como hipótese para pesquisa futura.

## Limites
- Codificação feita por quem já conhecia os resultados agregados; a evidência de cada valor está registrada para auditoria.
- Leitura parcial dos documentos (primeiras e últimas páginas, aditivos finais).
- Fins antecipados de convênios e do CG 008/2020 deduzidos das datas, sem termo de rescisão.
- Grupos pequenos (8 e 11 trocas).
