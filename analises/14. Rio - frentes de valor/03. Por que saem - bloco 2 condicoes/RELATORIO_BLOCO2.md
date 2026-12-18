# Relatório: por que saem, bloco 2. As condições pioram na nova OS? (H2). Exploratório

- **Protocolo:** 00 (md5 0d90843d…, 09:31 UTC).
- **Script:** 01_condicoes.py.
- **Resultado:** B2a_por_troca.csv.
- **Limite central:** o CNES não traz salário. As condições observadas são o tipo de vínculo e as horas.

## B2-a, por troca (n = 20): NÃO SUPORTADA

Spearman com o excesso de saída:

| Medida entre quem fica | Todas | 2019-2020 | 2021-2022 |
|---|---|---|---|
| Muda de VINCULAC | +0,04 | +0,56 | −0,24 |
| Piora de vínculo (01xx para 02/03/04/09) | sem variação: zero em todas as trocas | | |
| Redução de pelo menos 4 h | +0,28 | +0,36 | −0,01 |
| Variação das horas totais no Rio | +0,08 | +0,08 | −0,37 |

- **Problema de definição, declarado:** a regra de "piora" partia de 01xx (empregatício). Mas quase toda a ESF do Rio é 080400 (intermediado celetista), então a medida não varia.
- **Observação não registrada:** em 5.3/2020 (entrada da CEPP), 96% de quem ficou passou de 080400 para 020900 (autônomo, pessoa jurídica). O VINCULAC modal da AP virou 020900. Essa troca tem o maior excesso de saída das 20 (+27,9 pp).
  - É o único caso nítido de troca de CLT por PJ. É sugestivo, mas é um caso só.
- **Mudanças de VINCULAC em massa** também ocorreram em 3.3/2021 (89%), 2.1/2021 (78%) e 3.1/2021 (61%), na saída da RioSaúde ou da Viva Rio. Duas delas têm excesso baixo.

## B2-b, descasamento de vínculo por pessoa: NÃO SUPORTADA
- 27,1% do estoque tinha vínculo diferente do modal pós-troca.
- O efeito sobre a saída foi de −4,8 pp (p 0,19; permutação 0,10): os descasados saíram menos (22,8% contra 28,7%).

## B2-c, preço de RH por equipe da OS que entra (7 trocas, descritivo)
- Spearman de +0,11.
- As trocas mais baratas (3.3/2021 e 5.3/2021, cerca de R$ 50 mil por equipe-mês) tiveram excessos de −2,1 e +17,8.
- Não há relação aparente entre preço e saída.

## B2-d, quem sai para outra unidade da ESF do Rio: NÃO INDICA busca de condições

| Grupo | n | Variação média das horas totais | Ganha horas | Perde horas | Muda de vínculo |
|---|---|---|---|---|---|
| Troca | 461 | −2,8 h | 9% | 17% | 15% |
| Base | 4.539 | −2,3 h | 10% | 16% | 9% |

## Leitura
- Com o que o CNES permite medir (vínculo, horas e preço contratado), não há evidência de que a saída seja uma reação à piora das condições.
- Quem migra para outra unidade da ESF não ganha horas.
- **Ressalvas:**
  - salário e benefícios não são observados;
  - o caso 5.3/2020 (troca de CLT por PJ e o maior excesso) mantém H2 viva como explicação de casos extremos, não como regra.
- **Para fechar H2,** seria preciso:
  - tabelas salariais das propostas e contratos, por exemplo os anexos de RH;
  - ou documentos e notícias sobre redução salarial nas trocas.
