# PROTOCOLO PRÉ-REGISTRADO — FRENTE 4: A RIOSAÚDE É UM EMPREGADOR MAIS ESTÁVEL QUE AS OS FORA DAS TROCAS?

Registrado antes de calcular qualquer taxa de saída por tipo de empregador.

## 1 Pergunta
Fora das janelas de troca, os profissionais da ESF empregados pela RioSaúde (Empresa Pública de Saúde do Rio de Janeiro, CNPJ 19.402.975/0001-74) saem menos da unidade e da rede do que os empregados pelas OS no mesmo mês? A frente 6 (custo de sair, R1) mostrou que a troca de gestão sem troca de empregador custa menos. Esta frente pergunta se o empregador público estável também reduz a rotatividade comum.

## 2 Já visto antes deste registro (sem desfechos)
- A composição por tipo de empregador, AP e semestre (tbCargaHoraria, jun/2019 a dez/2024). Ela mostrou:
  - RioSaúde (raiz 19402975 ou vínculo 0102 sem raiz) na AP 5.1, de jul/2019 a ago/2021;
  - na 5.2, de jan/2020 a mai/2021;
  - na 2.1 e na 3.1 (esta junto com a FIOTEC), de mar/2020 a abr/2021;
  - na 3.3, junto com a Viva Rio, em 2020 e no início de 2021;
  - resíduos pequenos depois (cerca de 10 a 15 na 5.2).
- Os resultados da frente 6, incluindo o caso 5.1/2020.

## 3 Dados e amostra
- **Base de dados:** tbCargaHoraria ESF, Rio (pasta 13/04), mar/2019 a dez/2024.
- **Profissionais:** médicos e enfermeiros da ESF (CBO 225142 e 223565), sem residentes (05xx).
- **Classe do profissional em m−1:**
  - RS: raiz 19402975, ou raiz ausente com vínculo 0102;
  - OS: qualquer outra raiz;
  - excluídos: estatutários (0101), bolsistas (0701), 0601 e demais sem raiz.
- **Meses limpos:** coortes em m−1, com m de abr/2019 a set/2024, sem troca na AP em m−3..m+5.
  - Valem as 20 trocas da lista.
  - Acrescenta-se a entrada da RioSaúde na AP 3.3 em fev/2020 (resilição da Viva Rio com efeitos a partir de 20/02/2020, segundo o contrato). Ela não está na lista de 20, mas é uma transição de empregador.
- **Desfechos:**
  - **Y1 (principal):** saída da unidade, isto é, ausente da unidade em m+2 e m+3.
  - **Y2 (secundário):** saída da rede ESF do Rio, isto é, ausente de todas as unidades ESF do Rio em m+2 e m+3.

## 4 Modelos
- **Estimação:** MQO em células unidade × mês × classe, com peso igual ao número de profissionais (equivale ao modelo linear de probabilidade por pessoa-mês). Os efeitos fixos são absorvidos por projeções alternadas.
- **M1 (principal):** Y ~ RS + EF de AP + EF de mês.
- **M2:** Y ~ RS + EF de unidade + EF de mês. Compara a mesma unidade sob RioSaúde e sob OS.
- **M3:** Y ~ RS + EF de AP × mês. Compara só onde as duas classes coexistem na mesma AP e no mesmo mês (3.1 com a FIOTEC, 3.3 com a Viva Rio).
- **M4 (sensibilidade):** M1 + EF de tempo desde a última troca na AP (0-11, 12-23, 24+ meses, desconhecido). Controla efeitos tardios de trocas recentes, comuns às AP que passaram para a RioSaúde.
- **Inferência:**
  - bootstrap de pares por unidade (cluster), 999 réplicas, semente 20261123;
  - complementar: bootstrap selvagem por AP (Webb, 10 clusters, 999 réplicas), com valor p.

## 5 Regras
- **Regra F4-1 (Y1):** "RioSaúde mais estável" é **suportada** se o β de M1 for ≤ −2 pp, com IC por unidade < 0, **e** o β de M2 for ≤ −1 pp com o mesmo sinal.
  - É **forte** se, além disso, o valor p do bootstrap selvagem por AP for < 0,10.
  - É **não suportada** se o β de M1 for > −2 pp ou o IC incluir zero.
  - Um β de M1 ≥ +2 pp com IC > 0 indica RioSaúde **menos** estável.
- **Y2, M3 e M4:** são reportados com a mesma métrica, como evidência complementar.

## 6 Limitações declaradas
1. O período da RioSaúde (2020-2021) coincide com a pandemia. O EF de mês absorve o choque comum, mas não o choque diferencial por AP.
2. As AP da RioSaúde passaram por várias trocas em sequência. O M4 trata parte disso.
3. A RioSaúde assumiu em contexto de ruptura e emergência (saída do IABAS, resilições da Viva Rio). A seleção das AP não é aleatória.
4. A classe é definida pelo registro do empregador no CNES. A recodificação de RS raiz para 0102 dentro da RioSaúde (2020) não é tratada como saída.
5. A coexistência (M3) é restrita a duas AP.

## 7 Saídas
Somente agregados: F4_*.csv e RELATORIO_RIOSAUDE.md.
