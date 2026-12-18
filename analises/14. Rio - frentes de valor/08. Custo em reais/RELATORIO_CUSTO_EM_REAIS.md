# RELATÓRIO — CUSTO DAS TROCAS EM REAIS, SEPARANDO A PARTE DA TROCA DE EMPREGADOR

- **Protocolo:** 00_PROTOCOLO_CUSTO_EM_REAIS.md, md5 d8b9681d7060607e1be5bf7d437cf19d, registrado em 2026-11-23T13:06:21Z.
- **Scripts:** 00_filtra_rais.py e 01_custo.py.
- **Log:** 02. Resultados/CR_log.txt.
- **Valores:** R$ milhões de 2025, somados nas 20 trocas de 2019 a 2022.

## Parâmetros obtidos
- **RAIS 2021, vínculos de 40 h em OS no Rio:**

  | Categoria | Salário médio | Tempo médio no emprego |
  |---|---|---|
  | Médico ESF | R$ 16.505 | 8,1 meses |
  | Enfermeiro ESF | R$ 6.051 | 8,4 meses |
  | Técnico de enfermagem ESF | R$ 2.384 | 8,5 meses |
  | ACS | R$ 1.707 | 32,7 meses |

- **v:** nos meses sem troca, os pedidos de demissão são **51,2%** dos desligamentos de médicos e enfermeiros ESF em OS (n = 256). Os demais são dispensas sem justa causa (74) e términos de contrato (48).
- **Saídas em excesso:** 552 médicos e enfermeiros nas 20 trocas.

## Resultados (soma das 20 trocas)

| Componente | Baixo | Alto |
|---|---|---|
| C1 desembolso rescisório (só com troca de empregador) | 37,1 | 202,8 |
| C2 vacância médica (atendimento não prestado) | 8,3 | 8,3 |
| C3 reposição das saídas em excesso (1 / 3 / 6 meses) | 9,5 | 57,3 (com 3 meses: 28,6) |

| Cenário (s = 0,585) | Total | Ligado à troca de empregador | Evitável com continuidade do vínculo | Em % da despesa anual da AP afetada |
|---|---|---|---|---|
| Baixo (C1 baixo, M = 1) | 54,9 | 47,4 | 29,3 | 1,2% |
| Central* (média de C1, M = 3) | 156,8 | 141,3 | 82,7 | 3,4% |
| Alto (C1 alto, M = 6) | 268,3 | 240,7 | 141,6 | 5,9% |

*O cenário central não estava no protocolo. É uma interpolação declarada entre os cenários baixo e alto, que estavam registrados.

- Com s = 0,815 (mantidos "puros"), a parte ligada ao empregador passa a 51,5 / 149,7 / 255,6. Ela é pouco sensível a s, porque C1 domina.
- Por troca, o custo médio no cenário central é de cerca de R$ 7,8 milhões.
- C2 + C3 equivalem a cerca de R$ 67 mil por saída em excesso no cenário central.
- Ao todo, **cerca de 90% do custo está ligado à troca de empregador**: C1 inteiro mais 58,5% a 81,5% de C2 e C3.

## Validação descritiva
- No modelo, o C1 alto da ESF é de R$ 9,0 milhões na 2.1/2020 e de R$ 30,3 milhões na 3.1/2020.
- Os repasses finais documentados nas resiliações da Viva Rio foram de R$ 20,9 milhões e R$ 44,9 milhões. Eles incluem a UPA, o pessoal fora da ESF e outros itens.
- O modelo é da mesma ordem de grandeza e fica abaixo do documentado, como esperado para uma estimativa restrita à ESF.

## Exploratório não registrado: a rescisão aparece na RAIS
Desligamentos de médicos e enfermeiros ESF em OS no Rio em 2021, por mês:

| Mês | Dispensas sem justa causa | Pedidos de demissão | Contexto |
|---|---|---|---|
| Jan | 0 | 13 | sem troca |
| Fev | **67** | 13 | antes da troca 2.2 de março |
| Mar a jun | 0 a 15 | 13 a 26 | |
| Jul | **98** | 22 | trocas da CEPP na 5.3 e da RioSaúde na 5.1, em agosto |
| Ago | **87** | 19 | |
| Set a dez | 0 a 2 | 26 a 31 | |

- Nos meses sem troca, as dispensas são quase nulas. Nas trocas, há dispensa em massa: é a rescisão observada diretamente.
- A RioSaúde (natureza 2011) não entra nesse filtro, e a 3.2/2021 (setembro) não aparece. Isso é possível por causa da CBO declarada.

## Leitura e limitações
- O custo é dominado pelo **desembolso rescisório coletivo**, que só existe porque o empregador muda.
- Cerca de metade dele seria evitável com sucessão do vínculo. Com sucessão, quem pede demissão depois não recebe multa nem aviso indenizado (v = 51%).
- A perda de profissionais (vacância mais reposição) é a menor parte em reais, mas é o canal de efeito sobre o cuidado.
- **Limitações:**
  - salários de 2021 aplicados a todos os anos;
  - o T alto superestima o tempo de casa em contratos longos;
  - a CBO declarada na RAIS omite parte da ESF;
  - C2 não é desembolso;
  - C3 não tem fonte nacional;
  - o valor do tempo não entra.
