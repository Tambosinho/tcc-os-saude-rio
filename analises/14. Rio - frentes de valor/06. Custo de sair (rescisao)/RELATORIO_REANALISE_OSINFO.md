# RELATÓRIO — REANÁLISE DECLARADA DO R1 COM A RESCISÃO OBSERVADA NO OSINFO (NÃO CONFIRMATÓRIA)

- **Método:** 01_REANALISE_RESCISAO_OSINFO.md, md5 fee5a65e2689d4e129e951a2581628c2, declarado em 2026-11-23T15:11:28Z, antes do cálculo.
- **Script:** 07_reanalise_osinfo.py.
- **Log:** RE_osinfo_log.txt.

## Resultado pelo método declarado
- **Classificação:** rescisão coletiva quando as pessoas rescindidas na janela m0±2 somam pelo menos 50% do estoque ESF.

| Grupo | Trocas | Unidades | Excesso de saída |
|---|---|---|---|
| COM rescisão coletiva | 8 (2.1/2020, 3.1/2020, 4.0/2020, 2.2/2021, 2.1/2021, 5.1/2021, 5.3/2021, 4.0/2022) | 152 | **+12,1 pp** |
| SEM rescisão coletiva | 4 (3.1/2021, 3.3/2021, 5.2/2021, 5.1/2020) | 122 | **+1,6 pp** |

- **Diferença:** +10,5 pp, com IC 95% de +5,3 a +16,2 (bootstrap por troca).
- **Pares dentro da mesma AP:**
  - 3.1: 2020, com rescisão coletiva, teve +14,0; 2021, sem, teve +4,0. O par vai na direção esperada.
  - 5.1: 2021, com rescisão coletiva, teve +6,7; 2020, sem (empregador mantido), teve +7,0. **O par não vai na direção esperada.**

## Verificação de mensuração (não declarada antes): três casos do grupo SEM tiveram rescisão em massa depois da janela
Pessoas rescindidas por mês de competência nos contratos da RioSaúde em 2021:

| Contrato | Troca (m0) | Pico de rescisões |
|---|---|---|
| 017/2020 | 3.1, abr/2021 | **574 em ago/2021** (m0+4) |
| 016/2020 | 3.3, mai/2021 | **504 em ago/2021** (m0+3) |
| 061/2019 | 5.2, mai/2021 | **518 em ago/2021** (m0+3) |
| 013/2020 | 2.1, abr/2021 | 269 em mai/2021 (m0+1) |
| 062/2019 | 5.1, ago/2021 | 586 em out/2021 (m0+2) |

**Conclusões da verificação:**
- A RioSaúde rescindiu coletivamente em **todas** as suas saídas de 2021. Em três casos, a rescisão veio **3 ou 4 meses depois** da troca e por isso ficou fora da janela.
- A classificação "SEM" desses três casos é um artefato da janela. A estimativa de +10,5 pp **não pode** ser lida como "sem rescisão, não há perda".

## Leitura exploratória (hipótese, não evidência)
Os três casos em que a rescisão veio meses depois da troca são justamente os que não tiveram excesso de saída: 3.1/2021 (+4,0), 3.3/2021 (−2,0) e 5.2/2021 (−2,7). As saídas da RioSaúde com rescisão no mês da troca ou logo depois tiveram excesso: 2.1/2021 (+18,0) e 5.1/2021 (+6,7).

Isso é compatível com uma hipótese: quando a nova OS absorve a equipe **antes** de o vínculo antigo ser rescindido, a transição não perde gente. O que pesaria seria a **ruptura no momento da troca**, e não a rescisão em si.

Ressalvas:
- são cinco casos, todos da RioSaúde;
- a hipótese foi formulada depois de ver os dados;
- a data de competência pode refletir só o lançamento contábil, e não a data real do desligamento.

Para checar, seria preciso ver a data real dos desligamentos (RAIS 2021, mas a RioSaúde aparece pouco com CBO da ESF) ou documentos da transição.

## O que fica para o TCC
1. **Robusto:** há rescisão coletiva nas trocas. Isso aparece no OSINFO, em todas as OS que identificam o trabalhador no documento, inclusive a RioSaúde, e na RAIS 2022 (confirmatório).
2. **Não demonstrado:** que manter o vínculo evita a perda. O caso 5.1/2020 tem empregador mantido e excesso de +7,0. O contraste do R1 depende de premissas frágeis: o CNPJ (enfraquecido pelo controle C2 do OSINFO) e a janela da rescisão (enfraquecida por esta verificação).
3. **Hipótese para a agenda futura e para a SMS:** a sequência da transição, absorver a equipe antes de rescindir, como possível fator de proteção.
