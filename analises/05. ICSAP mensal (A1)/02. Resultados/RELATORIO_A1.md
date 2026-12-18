# Relatório da A1: ICSAP mês a mês em torno das trocas de gestor (20/11/2026)

**Pergunta.** A associação anual entre troca de gestor e mais ICSAP, encontrada na Parte 2 (+7,84 por 10 mil hab.; p = 0,006), aparece como um salto da ICSAP logo depois da data da troca?

**Resposta curta.** Não. A ICSAP já está elevada nas APs desde cerca de dois anos antes da troca, chega ao máximo pouco antes dela e cai nos meses seguintes. Não há salto no início do novo gestor em nenhuma especificação. A associação anual reflete o fato de as trocas acontecerem em períodos em que a ICSAP da AP já estava alta, e não uma piora provocada pela troca. Além disso, essa elevação é sensível a tendências próprias de cada AP e às trocas de 2011.

## A1.1 Série mensal (`03. Bases/icsap_ap_mes.csv`)
- Fonte: microdados do SIH/RD já usados na Parte 2 (residentes no Rio, AIH normais), agregados pela **data de internação** (não pela competência), jan/2008–set/2025. São 10 APs × 213 meses = 2.130 AP-meses.
- Mesmas regras da Parte 2: lista de ICSAP da Portaria SAS/MS 221/2008 e AP pelo CEP de residência. População anual interpolada mês a mês. Taxa anualizada (× 12), na escala da Parte 2.
- Conferência: as taxas anuais por data de internação têm correlação de 0,995 com as da Parte 2 (diferença média de 0,11 por 10 mil).
- Diagnóstico da base: `0_diagnostico_SIH_mensal.md`.

## A1.2 Calendário (`03. Bases/eventos_trocas.csv`)
- 25 trocas, com o mês de início do novo gestor.
- Variantes: R1 (+ AP 3.3 em fev/2020; 26), R2 (sem 4.0 em jul/2020; 24), R3 (sem as trocas de 2011; 22), primeira de cada grupo (21) e só trocas isoladas, sem outra troca a menos de 12 meses (17).

## A1.3 Event study (`A1.3_event_study_mensal.csv`)
Efeitos fixos de AP e de ano-mês, EP agrupado por AP, wild cluster bootstrap restrito com pesos de Webb (9.999 repetições). A referência são os AP-meses fora de qualquer janela; média de 43,4 ICSAP por 10 mil hab./ano.

| Modelo | Antes da troca | Depois da troca |
|---|---|---|
| E1, trimestres (−12 a −1 / 0 a 11) | +5,0; +6,0; +6,6; +5,8 (p 0,005–0,013) | +5,6; +3,8; +4,8; +3,1 (p 0,012–0,053) |
| E2, agregado 12 meses | **+5,79 (p 0,006)** | **+4,30 (p 0,030)** |
| E3, salto (depois − antes) | **−1,49 (p 0,36)** | |
| E4, semestres em 24 meses | +6,3; +7,0; +7,4; +7,8 (p ≤ 0,007) | +6,0 (0,010); +4,8 (0,027); +2,6 (0,27); +2,9 (0,21) |

- Em % das internações, o padrão é o mesmo, mas sem significância (antes +0,35, p 0,15; depois +0,20, p 0,46; salto −0,15, p 0,34).

## A1.4 Robustez (`A1.4_robustez_parte1.csv`, `_parte2_LOO.csv`, `_parte3_permutacao.csv`, `A1.4_desvio_por_troca.csv`)

| Teste | Antes | Depois | Salto |
|---|---|---|---|
| Principal (999 rep.) | +5,79 (0,006) | +4,30 (0,028) | −1,49 (0,357) |
| R1 | +6,02 (0,004) | +4,58 (0,038) | −1,44 (0,369) |
| R2 | +6,31 (0,003) | +4,65 (0,023) | −1,65 (0,334) |
| **R3 (sem 2011)** | **+2,83 (0,187)** | **+0,97 (0,692)** | −1,86 (0,090) |
| Primeira de cada grupo | +6,45 (0,014) | +5,05 (0,041) | −1,40 (0,608) |
| Só isoladas | +7,36 (0,032) | +4,90 (0,060) | −2,45 (0,371) |
| Sem mar/2020–dez/2021 | +4,38 (0,042) | +3,45 (0,103) | −0,93 (0,718) |
| Até dez/2019 | +3,49 (0,103) | +4,73 (0,019) | +1,24 (0,646) |
| **Tendência linear por AP** | **+2,16 (0,012)** | **+1,10 (0,369)** | −1,06 (0,501) |
| Sazonalidade por AP | +5,79 (0,006) | +4,30 (0,028) | −1,49 (0,357) |
| Ponderado pela população | +4,52 (0,011) | +3,33 (0,044) | −1,20 (0,141) |
| Deixa uma AP fora (10) | +4,35 a +6,39 (p ≤ 0,022) | +3,07 a +4,89 (p 0,014–0,150) | −2,25 a −0,21 |
| Permutação (2.000 datas falsas) | p = 0,009 | p = 0,044 | p = 0,206 |

- Na especificação com sazonalidade por AP, os números quase não mudam porque cada janela de 12 meses cobre cada mês do calendário exatamente uma vez.
- Troca a troca (descritivo): a ICSAP está acima do esperado nos 12 meses antes em 19 de 25 trocas e nos 12 meses depois em 20 de 25; cai depois da troca em 13 de 25. As maiores elevações prévias estão em 1.0/2011 (+30,8), 5.3/2021 (+31,6), 5.2/2021 (+21,0), 5.3/2020 (+20,4), 5.1/2021 (+20,1) e 3.2/2021 (+19,5).

## Leitura

1. **Não há efeito de salto.** Em nenhuma das 23 especificações (12 variantes, 10 rodadas sem uma AP e a permutação) a ICSAP sobe de forma significativa na passagem para o novo gestor. A diferença entre depois e antes é negativa em 22; a única positiva (até dez/2019, +1,24) está longe de significância (p 0,65). Só a R3 passa de 10% de significância (−1,86, p 0,09), na direção de queda.
2. **A ICSAP está elevada em torno das trocas, sobretudo antes.** A elevação começa pelo menos 24 meses antes, cresce até a troca e se dissipa no segundo ano. É o padrão esperado se as **trocas ocorrem em AP-períodos de pior desempenho** (implantação em 2011; crise de 2019–2021), e não se a troca piora a atenção. É compatível com a troca ser resposta a uma crise da gestão anterior, ou parte dela, e com alguma recuperação depois.
3. **Essa elevação é frágil.** Ela encolhe muito com tendência linear por AP (antes +2,2; depois +1,1, sem significância) e desaparece sem as trocas de 2011 (R3). Parte dela vem de diferenças de trajetória entre APs: as que receberam ESF e OS depois tinham ICSAP mais alta no início. É o mesmo motivo pelo qual o resultado anual da Parte 2 cai de 7,84 para 3,09 com tendência por AP.
4. **Consequência para o texto.** A associação entre troca e ICSAP não deve ser apresentada como piora após a troca. A formulação defensável é: as trocas de gestor ocorrem em períodos de ICSAP mais alta na AP, e a ICSAP não sobe depois da troca. Combinado com a Fase 5 da H1, a instabilidade contratual desorganiza as equipes (−8 p.p. de permanência), mas não há evidência de que piore as internações evitáveis.

## Limites
- 10 APs (clusters).
- A AP de residência dilui efeitos locais.
- A ICSAP depende também da rede hospitalar e da regulação de leitos, que o modelo não controla.
- Covid-19 em 2020–2021: os efeitos fixos de ano-mês descontam o choque comum, mas não as diferenças de intensidade entre APs.
- O desenho é observacional.
