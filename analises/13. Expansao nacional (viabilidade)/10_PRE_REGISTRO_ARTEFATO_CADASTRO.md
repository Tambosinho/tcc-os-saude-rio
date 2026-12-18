# Pré-registro: a saída no mês da troca é artefato de cadastro? (objeção 1 da banca)

Data: 22/11/2026 (UTC). Registrado antes de baixar qualquer dado novo para este teste.

## Já visto antes do registro
- Todos os resultados de 03 a 09.
- A distribuição das saídas em k = 0 na amostra T→T (2019-2024, blocos de 3 ou mais, fora do Rio): 389 saídas sobre um estoque de 1.898.
  - 132 dessas saídas (34%) ocorrem em um único mês e município: Porto Alegre, 2023-03, com 155 vínculos em k−1.
  - Sem Porto Alegre, o J do SFL→SFL cai para +2,8 (verificação 27).
- Nenhum dado de CBO fora da ESF nem de identificação civil (CPF, nome) foi examinado para este teste.

## Hipótese alternativa (artefato)
A saída medida no mês da troca seria só cadastral:
- **(a) Recodificação:** o mesmo CO_PROFISSIONAL_SUS continua na mesma unidade em t, com outra CBO.
- **(b) Novo identificador:** a mesma pessoa (mesmo CPF; na falta dele, mesmo nome e data de nascimento) aparece na mesma unidade em t com outro CO_PROFISSIONAL_SUS.

Um terceiro mecanismo, a remoção de "fantasmas" (registros de quem já tinha saído), não é testável diretamente com estes dados. O item R-3 dá uma medida indireta.

## Meses analisados (regra fixada agora)
- **Seleção:** os meses m0 da amostra T→T que, ordenados pelo número de saídas em k = 0, somam pelo menos 70% dessas saídas.
- **Lista resultante:** 2023-03, 2019-11, 2022-08, 2019-12, 2019-06, 2020-11, 2024-09, 2024-05, 2020-01, 2024-07, 2020-10 e 2023-02, que somam 71%.
- **Transição usada:** só k = 0, ou seja, os meses m0−1 e m0 de cada m0 listado. São 20 meses distintos.
- **Dados:** tbCargaHorariaSus completa (todas as CBOs) desses meses, restrita às unidades do painel nacional. Também a tbDadosProfissionalSus (snapshot mais recente disponível) para obter o CPF, ou o nome e a data de nascimento, de cada CO_PROFISSIONAL_SUS.
- **Privacidade:** a identificação civil só é usada para o pareamento, em memória. Nada com nome ou CPF é gravado fora da pasta do autor, e os resultados são agregados.

## Medidas (em cada transição t−1 → t, com t = m0)
- **Saída:** o vínculo (unidade, profissional) da ESF está presente em t−1 e ausente da ESF da unidade em t. É a definição do painel.
- **Artefato:** saída classificada como (a) ou (b).
- **Taxas por 100 vínculos de estoque em t−1:**
  - nas unidades tratadas da amostra T→T com aquele m0;
  - nas unidades controle (sem nenhum evento, fora do Rio) no mesmo mês.

## Critério principal
- **Excesso bruto** = taxa de saída nas tratadas − taxa de saída nos controles, agregando os meses selecionados com peso pelo estoque.
- **Excesso de artefato** = mesma conta com a taxa de artefato.
- **Excesso corrigido** = excesso bruto − excesso de artefato.
- **"A saída do mês da troca não é artefato de cadastro"** se as duas condições forem satisfeitas:
  - (i) o excesso de artefato é menor que 50% do excesso bruto;
  - (ii) o IC 95% do excesso corrigido, por bootstrap de municípios tratados com 2.000 reamostragens, fica acima de zero.

## Relatados sem critério
- **R-1:** Porto Alegre 2023-03, separadamente, com a parte de (a) e de (b).
- **R-2:** o resultado sem Porto Alegre.
- **R-3, indireto para "fantasmas":** entre as saídas reais (não artefato) em k = 0, a proporção que em t−1 já tinha vínculo em outro estabelecimento de qualquer CBO, contra a mesma proporção nos controles.
- **R-4:** a cobertura do pareamento, isto é, a proporção de CO_PROFISSIONAL_SUS com CPF (ou nome e data de nascimento) encontrado.
  - Se a cobertura nas saídas tratadas ficar abaixo de 80%, a parte (b) é relatada como inconclusiva.
  - Se o CPF vier mascarado, usam-se nome e data de nascimento.

## Interpretação
- Se o critério não for cumprido, a magnitude do efeito no mês da troca será revista no texto.
- Os resultados anteriores não são alterados; serão reinterpretados.
