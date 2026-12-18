# Relatório: a saída no mês da troca é artefato de cadastro? (10 e 10a)

- **Pré-registro:** 10 (md5 13ff46dc…, 23:37 UTC).
- **Adendo de fonte:** 10a (md5 c1ae2a4d…, 23:51 UTC). Foi feito antes de examinar qualquer dado, porque o FTP passou a limitar as conexões.
- **Scripts:** 29_pf_baixar.py e 30_artefato_cadastro.py.
- **Dados:** 08. PF teste 10, com 39 arquivos UF-mês. A pessoa é identificada só por hash do CNS; nenhum nome, CNS ou CPF foi gravado.
- **Resultados:** EX_ART_resultado.csv e EX_ART_unidades.csv.gz.
- **Cobertura (R-4):** 100% das linhas de ESF têm CNS.

## Resultado principal: CRITÉRIO CUMPRIDO
**Amostra:** a transição k = 0 dos 12 meses que concentram 71% das saídas em k = 0 da amostra T→T. São 161 unidades tratadas em 21 municípios, com estoque de 696 pessoas, e 12.840 unidades controle nas mesmas UFs e meses.

| | Tratadas | Controles |
|---|---|---|
| S1: saiu da ESF da unidade (por pessoa) | 34,5% | 5,0% |
| S2: saiu da unidade com qualquer CBO | 33,8% | 4,7% |

- **Excesso bruto:** +29,6 pp.
- **Excesso de artefato por recodificação de CBO:** +0,36 pp, ou 1% do excesso bruto.
- **Excesso corrigido:** +29,3 pp (IC 95% por bootstrap de municípios: 6,5 a 55,5).
- **Critério:** (i) o artefato é menor que 50% do excesso bruto (1%) e (ii) o IC do excesso corrigido fica acima de zero. As duas condições foram satisfeitas.

## Relatados
- **R-1, Porto Alegre 2023-03** (28 unidades, estoque de 153):
  - 86,9% das pessoas saíram da ESF da unidade e 86,3% saíram da unidade com qualquer CBO; nos controles do RS, 6,6%;
  - a recodificação explica 0,1 pp;
  - pelo painel, o estoque se recompõe no mesmo mês (cerca de 220 vínculos antes e depois);
  - houve substituição quase total da equipe por outras pessoas, não recadastramento das mesmas.
- **R-2, sem Porto Alegre 2023-03:** excesso bruto +15,4 pp; artefato +0,43 pp (3%); corrigido +14,9 pp (IC 5,8 a 29,6). Cumpriria o critério sozinho. A magnitude é compatível com o k = 0 do event study T→T (+14,7).
- **R-3, indicador indireto de "fantasmas":** entre as saídas reais, a proporção com outro vínculo em t−1 é de 44,3% nas tratadas e 49,3% nos controles.
  - Não há o excesso de vínculos múltiplos que se esperaria se o novo gestor estivesse removendo registros de quem já trabalhava em outro lugar.
  - É um indicador indireto: a hipótese dos "fantasmas" não é testada diretamente.
- **R-5, troca de identificador:** a taxa de saída do painel (por CO_PROFISSIONAL_SUS) e a S1 (por pessoa, via CNS) coincidem nas unidades tratadas, com diferença de −0,14 pp. Não há indício de que a saída venha de troca de identificador.

## Leitura
A saída no mês da troca é saída de pessoas, não artefato de cadastro:
- a mesma pessoa, identificada pelo CNS, deixa de constar na unidade com qualquer CBO;
- a recodificação de CBO explica de 1% a 3% do excesso;
- a troca de identificador não explica nada.

O caso de Porto Alegre em 2023 é uma substituição quase completa da equipe e responde por cerca de metade do excesso bruto da amostra testada. Sem ele, o excesso continua grande e significativo.

**Limite:** a remoção de registros de quem já tinha saído antes ("fantasmas") só foi avaliada de forma indireta (R-3).
