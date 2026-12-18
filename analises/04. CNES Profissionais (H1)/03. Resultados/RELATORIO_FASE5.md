# Relatório da Fase 5 (H1): troca de gestor, permanência das equipes e indicadores

Data: 20/11/2026. Scripts 15 a 20 em `01. Scripts`; funções de estimação em `est_fase5.py`.

## Especificação comum

- Unidade de análise: AP × transição (dez/t → dez/t+1), 2011–2025, 10 APs.
- Medida principal: permanência na unidade de médicos e enfermeiros da ESF, sem residentes (etapa 4.3).
- Tratamento: a transição recebe troca = 1 quando houve troca de gestor no ano t+1 (lista base de 25 trocas).
- Exclusão: transições com menos de 30 vínculos em dez/t (4 casos: 2.2, 3.2 e 4.0 na transição 2010→2011 e 2.2 na 2011→2012; dois deles com troca, 2.2 e 4.0 em 2011). Amostra: 146 transições, 23 com troca.
- Modelo: MQO com efeitos fixos de AP e de ano, EP agrupado por AP (CR1) e p-valor por wild cluster bootstrap restrito com pesos de Webb (9.999 repetições na 5.2, 5.3 e nos desfechos principais da 5.5; 999 na robustez).
- Controle principal: variação do estoque de vínculos entre dez/t e dez/t+1, em %.

## 5.1 Comparação descritiva troca a troca (`5.1_descritiva_troca_a_troca.csv`)

Nas 23 trocas com pelo menos 30 vínculos:

| Referência | Diferença média | Mediana | Trocas abaixo da referência |
|---|---|---|---|
| Média da própria AP nas transições sem troca | −12,5 p.p. | −11,6 | 22 de 23 |
| Média das APs sem troca no mesmo ano | −6,4 p.p. | −6,1 | 17 de 23 |
| Valor esperado por AP + ano (modelo aditivo só sem troca) | −6,6 p.p. | −6,7 | 18 de 23 |

- As maiores quedas são as trocas de 2019 com corte de estoque (4.0: −25,3; 5.1: −23,6; 5.2: −21,1 em relação ao esperado) e a 3.2 em 2021 (−12,3).
- Sem as três trocas com corte de pelo menos 20% do estoque, a diferença média em relação ao esperado cai para −4,1 p.p., com 15 de 20 trocas abaixo.
- Trocas acima do esperado: 2.2/2021 (+9,4), 3.3/2021 (+6,2), 5.1/2021 (+6,8), 3.1/2021 (+1,6) e 5.1/2020 (+0,6). Quatro delas são de 2021, ano em que a média das APs sem troca já era baixa (51,6%).

## 5.2 Painel principal (`5.2_painel_principal.csv`)

| Modelo | Coeficiente da troca (p.p.) | EP | p (WCR) |
|---|---|---|---|
| M1 sem controle | −8,48 | 2,95 | 0,008 |
| **M2 + variação do estoque (principal)** | **−8,24** | **2,78** | **0,007** |
| M3 + só o corte do estoque | −7,68 | 1,98 | 0,006 |

- Média nas transições sem troca: 61,9%. A troca equivale a uma redução de cerca de 13% da permanência habitual, ou um desvio-padrão (8,6 p.p.).
- A variação do estoque como um todo não é significativa (0,06; p = 0,37), mas o corte é (cada 1 p.p. de corte reduz a permanência em 0,61 p.p.; p = 0,001). Mesmo controlando o corte, a troca mantém −7,7 p.p.

## 5.3 Event study (`5.3_event_study.csv`; Figura H1-2)

Indicadores de distância à troca, de −2 a +2. Como há APs com trocas em anos seguidos, cada indicador vale 1 quando qualquer troca da AP está àquela distância; a referência são as 71 transições a mais de dois anos de qualquer troca.

| Distância | Coeficiente (p.p.) | EP | p (WCR) |
|---|---|---|---|
| 2 anos antes | +0,3 | 2,37 | 0,906 |
| 1 ano antes | −5,6 | 2,84 | 0,112 |
| **Ano da troca** | **−8,7** | **2,68** | **0,004** |
| 1 ano depois | +2,4 | 2,26 | 0,385 |
| 2 anos depois | −1,0 | 2,13 | 0,656 |

Leitura:
- Sem tendência prévia dois anos antes.
- O efeito se concentra no ano da troca e não persiste: a permanência volta ao padrão da AP no ano seguinte.
- Há uma queda menor no ano anterior (−5,6 p.p., não significativa a 10%). É compatível com saídas antecipadas quando o fim do contrato ou as dificuldades da OS que sai já são conhecidos, mas a medida anual não permite confirmar; os meses em torno das trocas (D1(b)) resolveriam isso. No texto, deve ser descrita como possível antecipação, não como tendência prévia.

## 5.4 Robustez (`5.4_robustez.csv`)

Especificação M2, 999 repetições.

| Grupo | Teste | Coef. | p |
|---|---|---|---|
| Medida | permanência na AP | −8,57 | 0,001 |
| | permanência na ESF do Rio | −7,08 | 0,004 |
| | saída do cadastro do Rio | +3,92 | 0,006 |
| | entrada na unidade | +7,96 | 0,017 |
| População | com residentes | −6,61 | 0,028 |
| | só médicos | −8,14 | 0,078 |
| | só enfermeiros | −11,33 | 0,003 |
| Trocas | R1 (+ AP 3.3 em 2020) | −9,37 | 0,010 |
| | R2 (sem troca parcial 4.0/2020) | −8,57 | 0,006 |
| | R3 (sem trocas de 2011) | −9,11 | 0,005 |
| Amostra | sem APs 5.1 e 5.2 em 2020 | −8,49 | 0,005 |
| | sem trocas com corte ≥ 20% | −5,59 | 0,027 |
| | sem 2020 e 2021 (pandemia; restam 9 trocas) | −10,96 | 0,008 |
| | inclui transições com < 30 vínculos | −6,95 | 0,005 |
| Modelo | ponderado por vínculos | −10,41 | 0,003 |
| | tendência linear por AP | −7,85 | 0,015 |
| Deixa uma AP fora | 10 rodadas | −10,45 a −7,25 | máx. 0,016 |

Leitura:
- O resultado não depende de nenhuma AP, da classificação dos casos ambíguos, da pandemia nem da limpeza tardia de cadastro nas APs 5.1 e 5.2.
- A queda aparece também na permanência na AP e na ESF do Rio: a troca não só realoca profissionais dentro da AP, mas também tira parte deles da ESF do município (saída do cadastro +3,9 p.p.).
- Enfermeiros respondem mais que médicos em pontos percentuais; a estimativa para médicos é menos precisa (p = 0,08), em parte porque a rotatividade de médicos já é alta sem troca.

## 5.5 Segunda etapa: permanência e indicadores (`5.5_segunda_etapa.csv`)

Painel AP-ano, permanência da transição dez/t−1 → dez/t (coeficiente por +10 p.p.), efeitos fixos de AP e ano.

| Desfecho | Em t | p | Em t+1 | p |
|---|---|---|---|---|
| ICSAP (/10 mil hab.) | −0,35 | 0,737 | +0,09 | 0,937 |
| ICSAP (% das internações) | −0,07 | 0,237 | −0,03 | 0,868 |
| Pré-natal 7+ consultas (%) | −0,23 | 0,659 | −0,42 | 0,304 |

- Os resultados não mudam com controle de cobertura nem com a permanência na AP (todos com p > 0,18).
- Ao pôr troca e permanência juntas, o coeficiente da troca sobre a ICSAP não diminui (6,0 → 6,5 por 10 mil). Nesta especificação a troca conta só no ano t, e por isso não é significativa (p = 0,29), ao contrário da Parte 2, que usa t e t+1.
- Ordem de grandeza: o intervalo de 95% para a permanência na ICSAP (/10 mil) vai de cerca de −2,9 a +2,2 por 10 p.p. Como a troca reduz a permanência em cerca de 8 p.p., o canal da permanência explicaria no máximo cerca de 2,4 internações por 10 mil hab., perto de um terço do efeito da troca estimado na Parte 2 (7,84). É uma conta aproximada, para dimensionar, não um teste de mediação.

## Leitura para a H1

1. **Primeiro elo confirmado.** A troca de gestor reduz a permanência das equipes na unidade em cerca de 8 p.p. no ano da troca. O resultado é robusto a todas as variações testadas e não é explicado só por cortes de equipe, pela pandemia ou por artefatos de cadastro.
2. **O efeito é transitório.** A permanência volta ao padrão no ano seguinte, com sinal de antecipação no ano anterior.
3. **Segundo elo não confirmado.** No nível de AP-ano, a permanência não se associa a ICSAP nem a pré-natal, e não explica a associação entre troca e ICSAP encontrada na Parte 2. A explicação mais provável para essa associação é outro canal da troca (descontinuidade de serviços, de insumos ou de gestão), e não a perda de vínculo das equipes, ou um efeito de rotatividade pequeno demais para ser medido com 10 APs.
4. **Limites.** Só 10 clusters; permanência medida uma vez por ano (dezembro); agregação por AP, que dilui efeitos locais; a permanência não é aleatória, então a 5.5 é associação.

## Próximos passos possíveis (para decisão)

- Fase 6: registro e parágrafo de método para a seção 3 do texto e redação dos resultados.
- D1(b): como a 5.2 mostrou sinal, a extração dos meses em torno das trocas ficou elegível. Ela permitiria medir a antecipação e a recuperação com mais precisão.
- Segunda etapa no nível da unidade (CNES), com ICSAP por unidade de referência: não é possível com os dados atuais, porque a ICSAP está por AP de residência.
