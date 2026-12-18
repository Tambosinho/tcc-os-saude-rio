# Pré-registro dos testes de objeções (itens 1, 2, 3 e 6)
Registrado em 20/11/2026 22:39, ANTES de rodar qualquer um dos testes abaixo.

Modelo de referência (salvo indicação): M2 da Fase 5. Painel AP × transição dez/t → dez/t+1, médicos e enfermeiros da ESF sem residentes, EF de AP e ano, variação do estoque, transições com 30 ou mais vínculos, EP agrupado por AP, WCR Webb (9.999 repetições nos testes principais, 999 nas variantes). Resultado de partida: troca −8,24 p.p. (p 0,007); modelo de três grupos: trocas de 2019 com corte (4.0, 5.1, 5.2) −22,01; emergencial sem corte −6,15; demais −5,54.

## Teste 1. Mais Médicos e outros vínculos de bolsa (objeção: a crise de 2019 seria a saída dos médicos cubanos do programa, no fim de 2018)
- 1a (descritivo): participação dos vínculos de bolsa (código 07: 070101 e 070102) entre médicos e entre enfermeiros da ESF, por AP, em dez/2017, dez/2018 e dez/2019; permanência de 2018 para 2019 dos bolsistas e dos demais, nas APs 4.0, 5.1 e 5.2 e no resto.
- 1b: modelo de três grupos sem os vínculos de bolsa (07) e de estágio (06) no denominador, em todos os anos.
- 1c: modelo de três grupos só com enfermeiros (que não eram do programa).
- Decisão: a afirmação 2 (crise de 2019, três a quatro vezes maior) é reescrita se, em 1b, o efeito das trocas de 2019 com corte ficar menor que 11 p.p. em módulo (metade do original). Se em 1c o efeito das trocas de 2019 entre enfermeiros for de 11 p.p. ou mais em módulo, o episódio de 2019 não é explicado pelo programa.

## Teste 2. Artefato de cadastro (objeção: a troca só atrasa o registro; os profissionais não saem de fato)
- Medida: "sai e volta" = vínculo que não está na unidade em dez/t+1 e reaparece na mesma unidade em dez/t+2 (volta_t2). Transições até 2023→2024 (é preciso t+2).
- 2a: efeito da troca sobre o percentual de "sai e volta" (modelo M2).
- 2b: efeito da troca sobre a permanência ajustada = fica na unidade em t+1 OU volta em t+2 (modelo M2, mesma amostra).
- Decisão: a afirmação 1 se mantém se o efeito na permanência ajustada for significativo (p < 0,05) e ficar em pelo menos 75% do efeito na permanência original estimado na mesma amostra.

## Teste 3. Seleção (objeção: a troca seria sintoma de gestão que já ia mal) – desenho do fim de prazo contratual
- Eventos de fim de prazo (datas fixadas na assinatura do contrato):
  - fim de prazo COM troca (término regular, V1 = regular na classificação documental): 1.0/2019, 2.2/2015, 2.2/2021, 3.2/2021, 4.0/2019, 4.0/2020, 5.1/2019, 5.1/2020, 5.2/2019, 5.2/2020, 5.3/2020;
  - fim de prazo SEM troca (renovação com o mesmo gestor; lista da etapa B4): 2.1/2014, 3.1/2014, 3.3/2014, 5.3/2014, 3.2/2015, 4.0/2015, 5.1/2015, 5.2/2015.
  - As demais trocas (término antecipado ou indeterminado) entram como um terceiro regressor, para não contaminar a referência.
- 3a (principal): modelo M2 com os três regressores; teste da diferença "fim de prazo com troca − renovação".
- 3b: o mesmo sem as trocas de 2019 com corte (4.0, 5.1 e 5.2 em 2019) no grupo com troca.
- 3c (equilíbrio): na transição anterior ao evento (t−1 → t), comparar os dois grupos em permanência na unidade, variação do estoque e ICSAP por 10 mil hab. (Parte 2), com efeitos fixos de ano; diferença e p-valor (WCR 999).
- Decisão: a afirmação 1 é apoiada por este desenho se a diferença em 3a for negativa, de pelo menos 4 p.p. em módulo, com p < 0,05. A seleção é considerada pouco provável se, em 3c, a diferença prévia de permanência for menor que 3 p.p. em módulo e não significativa (p ≥ 0,10).

## Teste 6. Trocas perto da virada do ano
- Trocas cuja data de início fica a até 60 dias de 31 de dezembro (antes ou depois) são identificadas pela tabela 3.1.
- 6a: modelo M2 sem essas transições.
- 6b: modelo M2 marcando a troca tanto na transição do ano da troca quanto na seguinte, para essas trocas.
- Decisão: a afirmação 1 se mantém se o coeficiente da troca continuar significativo (p < 0,05) e em pelo menos 75% do original.

## Compromisso
Todos os resultados serão relatados, inclusive os desfavoráveis. Qualquer análise não listada aqui será identificada como exploratória.
