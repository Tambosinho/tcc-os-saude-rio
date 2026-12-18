# Relatório: estimador robusto à adoção escalonada (12_PRE_REGISTRO, md5 c7cb61da…, 01:29 UTC)

- **Script:** 32_imputacao_bjs.py.
- **Resultados:** EX_IMP_TT.csv, EX_IMP_PT.csv, EX_IMP_TP.csv e EX_IMP_SFL.csv.
- **Verificação:** os efeitos fixos convergiram. A soma ponderada dos resíduos em Ω0 por mês e por unidade ficou abaixo de 1e-5.
- **Método:** imputação de Borusyak, Jaravel e Spiess.
  - O contrafactual é estimado só com observações não tratadas: os controles e as tratadas com k ≤ −4.
  - IC por bootstrap de municípios tratados, com 2.000 réplicas.

## Principal (Ω0 = controles + tratadas com k ≤ −4)
| Amostra | Unidades / municípios | J_imp (IC 95%) | J_TWFE | Diferença | P3_imp (IC) | B+_imp (IC) | Critério |
|---|---|---|---|---|---|---|---|
| T→T | 476 / 90 | +6,09 (2,63 a 11,02) | +5,67 | +7% | +0,56 (−1,02 a 1,76) | +1,47 (0,22 a 2,79) | CUMPRIDO |
| SFL→SFL | 231 / 31 | +8,01 (1,89 a 15,70) | +6,91 | +16% | −0,17 (−1,90 a 1,81) | +1,26 (−0,56 a 4,49) | CUMPRIDO |
| P→T | 2.000 / 439 | +5,31 (3,89 a 6,82) | +5,51 | −4% | +0,43 (−0,19 a 1,07) | −0,63 (−1,56 a 0,30) | CUMPRIDO |
| T→P | 769 / 205 | +7,43 (5,78 a 9,34) | +6,97 | +6% | −0,18 (−1,06 a 0,76) | +1,01 (0,42 a 1,62) | CUMPRIDO |

**Unidades tratadas excluídas por não terem linha em Ω0** (eventos no início da janela): 33 no T→T, 15 no SFL, 134 no P→T e 69 no T→P.

## Secundário (Ω0 inclui também as tratadas com k > 12)
- **J_imp:**
  - T→T +5,75 (2,23 a 10,94);
  - SFL +7,20 (1,11 a 14,99);
  - P→T +5,43 (4,19 a 6,76);
  - T→P +7,17 (5,52 a 8,85).
- **Diferença em relação ao TWFE:** de −1% a +4%.

## Leitura
1. O estimador de imputação, robusto à heterogeneidade de efeitos e às datas escalonadas, confirma o efeito nos quatro recortes. A diferença em relação ao TWFE fica entre −4% e +16%, abaixo do limite de 50%. O texto mantém o TWFE como estimativa principal e cita a imputação como robustez.
2. **Antecipação (P3_imp):** não há antecipação significativa em nenhum recorte. A leve "pré-tendência" do T→P no event study por TWFE (R2) não aparece com a imputação: P3_imp é −0,18, com IC de −1,06 a 0,76.
3. **De 3 a 12 meses depois:** há um excedente pequeno e significativo no T→T (+1,5) e no T→P (+1,0). O SFL→SFL fica em +1,3, sem significância. A saída extra não se encerra totalmente no trimestre da troca; ela se prolonga um pouco, o que é coerente com a permanência em 12 meses (R3/T3).
