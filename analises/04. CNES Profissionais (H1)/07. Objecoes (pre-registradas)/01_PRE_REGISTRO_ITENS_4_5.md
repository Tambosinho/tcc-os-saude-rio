# Pré-registro dos testes das objeções 4 e 5 (H1)

Registrado em 20/11/2026 22:52 UTC (19:52 em Brasília; o pré-registro anterior, "22:39", também está em UTC), antes de rodar qualquer teste de resultado.
Antes deste registro só foi inspecionada a estrutura das bases (colunas e contagens), sem nenhuma estimação.
Os scripts terão os números 35 a 38 e gravarão as tabelas com prefixo T4_ e T5_ nesta pasta.

## Regras comuns

- População: médicos e enfermeiros da ESF, sem residentes (mesma base da Fase 5).
- Modelo padrão (M2): MQO com efeitos fixos de AP e de ano, controle da variação do estoque de vínculos (var_estoque),
  EP agrupado por AP (CR1, 10 clusters) e p-valor por wild cluster bootstrap restrito, pesos de Webb, 9.999 réplicas.
- Troca: lista base (25 trocas, 23 no painel com ≥ 30 vínculos). Nível de significância: 5%.
- Exclusão: célula AP × transição com menos de 30 observações na população de cada teste (20 no teste 4a).
- Todo resultado será relatado, cumprindo ou não o critério. Análises não listadas aqui serão rotuladas como exploratórias.

## Objeção 4: "a reposição é rápida e equivalente; o custo real é pequeno"

### T4a Experiência de quem entra
- Entrante: profissional presente na unidade em dez/t+1 e ausente dela em dez/t.
- Desfechos por AP × transição (ano = t+1):
  (i) % de entrantes sem nenhum dezembro anterior na ESF do Rio (desfecho principal);
  (ii) % de entrantes sem nenhum dezembro anterior no cadastro PF do Rio, em qualquer unidade ou ocupação;
  (iii) média de dezembros anteriores na ESF do Rio.
- Amostra principal: ano ≥ 2013 (ao menos três dezembros de histórico). Sensibilidade: ano ≥ 2011; médicos; enfermeiros.
- Critério: coeficiente da troca em (i) positivo e p < 0,05 ⇒ "a reposição é feita com profissionais menos experientes na ESF".
  Se não significativo ⇒ "não há evidência de reposição com menos experiência; o custo fica na ruptura do vínculo com a unidade".

### T4b Tempo de casa acumulado
- Desfechos em dez/t+1: tempo médio de casa (dezembros consecutivos na mesma unidade, contando t+1) e % do estoque com 3 anos ou mais na unidade.
- Event study com k = −2 a +2, como na etapa 5.3 (mesmos indicadores somados e referência). Amostra: ano ≥ 2013.
- Critério: coeficiente em k = 0 negativo e p < 0,05 ⇒ "a troca destrói tempo de casa acumulado".
- Recuperação (descritiva, sem teste): razão k+2 / k0. Abaixo de 0,5 ⇒ "recupera em dois anos"; 0,5 ou mais ⇒ "perda persistente".

### T4c Equipes sem médico
- Equipes: definição harmonizada da A2 (CNES-EP de dezembro, recadastramentos unificados).
- Médicos: médicos da ESF sem residentes na mesma unidade em dezembro (contagem de pessoas; variante com soma da carga, fte).
- Desfecho por AP × dezembro: % de equipes descobertas = soma, nas unidades, de max(0, equipes − médicos), dividida pelo total de equipes da AP, × 100.
- Modelo: efeitos fixos de AP e de ano, controle da variação % do número de equipes entre dez/t e dez/t+1 (no lugar de var_estoque,
  que aqui seria mecanicamente ligado ao desfecho). Indicadores de evento k = 0 e k = +1.
- Critério: coeficiente em k = 0 positivo e p < 0,05 ⇒ "a troca deixa equipes descobertas". k = +1 relatado para medir duração.

### T4d Perda líquida (retorno de quem saiu)
- Entre os vínculos de dez/t que não estão na ESF do Rio em dez/t+1, % presente na ESF do Rio (qualquer unidade) em dez/t+2.
- Amostra: transições com t+2 ≤ 2025. Mínimo de 30 saídas por célula.
- Critério: coeficiente da troca positivo e p < 0,05 ⇒ "parte da perda é temporária"; nesse caso a estimativa da B6 será recalculada como perda líquida.
  Se não significativo ⇒ "quem sai da ESF na troca não volta mais do que quem sai em outros anos; a perda da B6 é líquida".

## Objeção 5: "absorver a equipe é recomendação sem evidência"

### T5a Durabilidade da absorção
- População: vínculos que permaneceram na unidade em t → t+1.
- Desfecho por AP × transição: % desses que permanecem de novo na unidade em t+1 → t+2.
- Regressores: troca em t → t+1 (interesse) e troca em t+1 → t+2 (controle); efeitos fixos de AP e de ano; controle var_estoque de t+1 → t+2.
- Critério:
  coeficiente ≥ −3 p.p. (ou positivo) ⇒ "a absorção é durável: quem atravessa a troca fica como os demais";
  coeficiente < −3 p.p. e p < 0,05 ⇒ "a absorção só adia a saída";
  coeficiente < −3 p.p. e p ≥ 0,05 ⇒ inconclusivo, com diferença mínima detectável relatada.

### T5b Mudança de vínculo de quem fica (descritivo)
- Entre os que permaneceram na unidade, % cujo tipo de vínculo no CNES mudou entre dez/t e dez/t+1, em três grupos:
  trocas para a RioSaúde em 2020 (APs 2.1, 3.1, 5.1 e 5.2), demais trocas e transições sem troca. Também o destino do vínculo (para qual tipo).
- Leitura registrada: diferença de 20 p.p. ou mais nas trocas para a RioSaúde em relação às sem troca é compatível com contratação direta
  da equipe pelo novo gestor. Sem teste de inferência (quatro casos).

### T5c Evidência documental sobre a RioSaúde em 2020
- Busca em fontes primárias (Diário Oficial do Município, Prefeitura, RioSaúde, TCM-RJ, Câmara Municipal) e em imprensa de circulação ampla
  sobre a contratação, pela RioSaúde, de profissionais que atuavam sob gestão da Viva Rio ou de outras OS em 2020.
- Registro: fonte, data, o que afirma (absorção, processo seletivo, número de profissionais). Se nada for encontrado, isso será relatado.
- Esta evidência é qualitativa e não substitui teste causal: o pré-registro reconhece que nenhum contrato codificado na classificação documental
  tinha cláusula de absorção, então não há grupo de trocas "com absorção" para comparar.
