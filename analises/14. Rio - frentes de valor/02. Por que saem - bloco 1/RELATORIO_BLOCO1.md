# Relatório: por que saem, bloco 1 (origem, destino, momento e perfil). Exploratório

- **Protocolo:** 00 (md5 f233a9af…, 08:45 UTC).
- **Adendo:** 01, realocação na rede (md5 820fd769…), registrado depois de ver o 00.
- **Scripts:** 01 a 04.
- **Resultados:** B1_ap_mes.csv, B1_resultados.csv e B1a_ap_mes_realocacao.csv.
- **Amostra:** 20 trocas (2019-2022) e 396 AP-meses de base. Médicos e enfermeiros da ESF, sem residentes, no CNES-PF do Rio, que cobre todos os estabelecimentos e todas as CBOs do município.

## Saída em 3 meses
Troca 27,1%; base padronizada 14,6%; excesso de +12,5 pp.

## Destino do excesso de saída (pp por 100 vínculos de estoque; parte do excesso, com IC 95% por bootstrap de trocas)

| Destino | m+3 | m+6 | m+12 |
|---|---|---|---|
| Outra unidade da ESF do Rio | +5,7 (45%; 35 a 55) | +6,2 (44%) | +6,1 (51%; 43 a 60) |
| — mesma AP | +2,9 (23%) | | +3,0 (24%) |
| — outra AP com troca na janela | +0,8 (6%) | | +0,9 (7%) |
| — outra AP sem troca | +2,0 (16%) | | +2,1 (17%) |
| Público sem ESF (hospital, UPA etc.) | +1,5 (12%) | +2,0 (14%) | +2,0 (16%; 13 a 21) |
| Privado | +0,3 (2%) | +0,4 (3%) | +0,4 (3%) |
| Residência | −0,2 | +0,1 | 0,0 |
| Volta à mesma unidade | 0,0 | +0,2 | +0,5 (4%) |
| Fora do cadastro do Rio | +4,9 (39%) | +4,9 (35%) | +3,0 (25%; 16 a 32) |

## Origem de quem entra (composição)

| Origem | Troca | Base |
|---|---|---|
| Novo no cadastro do Rio | 40,1% | 43,4% |
| Rede da OS que entra | 2,9% | 23,0% (na base, quase toda mudança de unidade dentro da AP) |
| ESF de outra OS: mesma AP | 18,4% | (na base, entra em "rede da OS") |
| ESF de outra OS: outra AP com troca | 4,0% | 2,6% |
| ESF de outra OS: outra AP sem troca | 7,9% | 6,6% |
| Residência | 7,0% | 7,5% |
| Público sem ESF | 10,8% | 9,6% |
| Privado | 2,8% | 3,0% |

A composição dos entrantes na troca é parecida com a da base: cerca de 21% de mudanças dentro da AP e cerca de 40% de novos no Rio.

## Momento e perfil
- **Saída tardia de quem atravessou a troca** (m+6 e m+7): 14,0% na troca contra 13,9% na base.
- **Saída em 3 meses por tempo de casa:**
  - < 6 meses: 36,5% contra 19,2%;
  - 6 a 11 meses: 29,9% contra 16,4%;
  - ≥ 12 meses: 22,8% contra 9,2%.
  - Aumento parecido em pontos percentuais em todas as faixas. A diferença em diferenças é de −3,6 (IC −7,9 a 0,4), com sinal oposto ao previsto por H3.
- **Volta à mesma unidade entre quem saiu:** 3,1% contra 4,3% em 6 meses; 4,1% contra 4,1% em 12 meses.

## Regras pré-fixadas
| Hipótese | Resultado |
|---|---|
| H1, a OS que entra traz a própria equipe | NÃO SUPORTADA (2,9% dos entrantes vêm da rede da OS que entra) |
| H3, incentivo da rescisão | NÃO SUPORTADA: sem gradiente por tempo de casa e sem retorno |
| H6, choque de gestão | NÃO SUPORTADA |
| H7, atração de outros empregos no Rio | NÃO SUPORTADA no limiar de 25%: 17% do excesso, quase todo para hospitais, UPAs e outras unidades públicas |
| H8, ponte para a residência | NÃO SUPORTADA |
| H9, saída do Rio ou do SUS | NÃO SUPORTADA no limiar de 50%: 25% do excesso em 12 meses |

## Leitura
1. **A troca é sobretudo um "reembaralhamento" da rede.** Cerca de metade do excesso de saída é de profissionais que continuam na ESF do Rio, mas em outra unidade:
   - um quarto do excesso fica na mesma AP;
   - outro quarto vai para outra AP.

   Para a cidade, eles não se perdem. Para a unidade, a perda de continuidade é real: o vínculo com aquele território e aquela população se rompe.
2. **O resto se divide** entre unidades públicas sem ESF, como hospitais e UPAs (cerca de 16%), e a saída do cadastro do Rio (cerca de 25% em 12 meses).
3. **O que não explica a saída:**
   - a OS que entra não traz a própria equipe;
   - não há um efeito de rescisão em que o profissional sai para receber os direitos e depois volta;
   - não há saída tardia por choque de gestão;
   - não há ida para a residência.

   A saída acontece no mês da troca e atinge todos os níveis de tempo de casa de forma parecida.
4. **Hipóteses que continuam abertas:**
   - H2, condições piores na nova OS (bloco 2);
   - a troca como "janela de escolha" de lotação, quando o profissional aproveita a recontratação para mudar de unidade, ou a nova OS redistribui pessoas;
   - H5, crise da OS que sai;
   - H10, violência.

   Essa "janela de escolha" pode ser testada pela direção do movimento: para unidades mais centrais, menos violentas ou mais próximas.
