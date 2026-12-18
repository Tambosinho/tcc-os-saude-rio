# Relatório: extensão da janela nacional para 2019-03 a 2024-12 (08_PRE_REGISTRO_EXTENSAO.md)

## Pré-registro e dados
- **Pré-registro:** md5 0315e8da…, 22/11/2026 13:06 UTC.
- **Download:** 26 meses novos, de 2022-11 a 2024-12, com o mesmo script (05). Nenhum mês ficou faltando; a janela tem 70 meses no total.
- **Painel:** 07c_painel_estendido_etapas.py, saída em 05b. A lógica é a mesma do 07, só dividida em etapas.
- **Validação:** os 12.681 eventos da janela original foram reproduzidos exatamente (100%) na janela estendida.
- **Natureza jurídica:** as 331 raízes de blocos de 3 ou mais foram classificadas, nenhuma sem código. A regra de grupos reproduz os 206 grupos antigos sem nenhuma divergência.

## Resultados pré-registrados
| Teste | Unidades / blocos / municípios | J (meses 0 a +2) | p | Critério |
|---|---|---|---|---|
| E1 T→T | 509 / 136 / 93 | +5,67 | 0,012 | CUMPRIDO |
| E1 P→T | 2.134 / 643 / 449 | +5,51 | < 0,001 | CUMPRIDO |
| E1 T→P | 838 / 319 / 209 | +6,97 | < 0,001 | CUMPRIDO |
| E2 SFL→SFL (janela toda) | 246 / 47 / 34 | +6,91 | 0,084 | NÃO CUMPRIDO |
| E2b SFL→SFL (só eventos novos) | 92 / 21 / 18 | +14,01 | 0,021 | relatado |
| E3 SFL→SFL menos os demais pares T→T | 509 / 136 / 93 | +3,13 | 0,45 | relatado |

- **P3 (meses −3 a −1):**
  - T→T: +0,22 (p 0,73);
  - SFL→SFL: −0,70 (p 0,41);
  - E2b: −2,32 (p 0,001), uma queda antes da troca que pode inflar o J.
- **E3:** com a janela estendida, o resultado do N2 (SFL→SFL com custo menor, −5,1, p 0,033) não se mantém. A diferença passa a ser positiva e não significativa.

## Verificações adicionais (não listadas no 08)
São os testes T3 e T4 do pré-registro 03 aplicados à janela nova. Ficam declarados como adicionais.
- **Permutação (999 sorteios):**
  - T→T: J +5,68, p 0,001;
  - SFL→SFL: +6,93, p 0,001;
  - P→T: p 0,001;
  - T→P: p 0,001.
- **Permanência em 12 meses** (base 62,9%):
  - T→T: −7,35 pp (p 0,049); antes era −4,6, sem significância;
  - SFL→SFL: −7,50 (p 0,20);
  - P→T: −11,0 (p < 0,001);
  - T→P: −12,5 (p < 0,001).
- **SFL→SFL sem cada um dos 10 maiores municípios:**
  - o J varia de +2,83 (sem o maior município, com 33 unidades; p 0,077) a +9,63 (p 0,023);
  - o sinal é sempre positivo, mas a magnitude depende dos municípios incluídos.

## Leitura
1. O efeito central da troca de empregador sobre a saída se replica fora da janela original nos três tipos, com magnitudes parecidas (+5,5 a +7,0 pp/mês).
2. A troca entre entidades privadas sem fins lucrativos, que é o análogo nacional da troca entre OS, também eleva a saída. A estimativa pontual é igual ou maior que a dos demais pares. O teste de permutação é forte, mas o erro agrupado dá p 0,084 com 34 municípios, e o critério de p < 0,05 não foi cumprido.
3. Com a janela estendida, a tese de que o custo é menor entre entidades sem fins lucrativos, que a absorção explicaria, não se sustenta. Ela deve sair do argumento ou ser apresentada como resultado instável.
