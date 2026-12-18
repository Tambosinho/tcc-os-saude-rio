# Relatório da blindagem da tese (itens 3, 1, 6 e 7): B3 a B6 (20/11/2026)

**Tese em teste:** toda troca de gestor tem custo para as equipes (A); transições desorganizadas custam muito mais (B); a natureza jurídica do novo gestor não faz diferença detectável (C).

Especificação de todos os modelos: M2 da Fase 5 (EF de AP e ano, variação do estoque, transições com ≥ 30 vínculos, EP por AP, WCR Webb). Médicos e enfermeiros da ESF, sem residentes.

## B3 Corte ou transição? (item 3; script 27; `B3_*.csv`)
Cada vínculo foi classificado pela unidade em que estava: manteve ou ampliou, reduziu, ou perdeu todas as equipes de Saúde da Família entre dez/t e dez/t+1 (definição harmonizada da A2).

| Grupo | % dos vínculos em unidades que mantiveram equipes | Permanência: manteve | Permanência: reduziu |
|---|---|---|---|
| Sem troca | 92,7 | 63,6% | 54,2% |
| Demais trocas | 94,5 | 52,5% | 40,8% |
| Trocas de 2019 com corte (4.0, 5.1, 5.2) | 28,0 | **35,5%** | 34,4% |

- Nas trocas de 2019, quem estava em unidades que **não perderam equipes** ficou tão pouco quanto quem estava em unidades que perderam (35,5% contra 34,4%). Por AP: 4.0 32,8% contra 30,9%; 5.1 37,2% contra 33,1%; 5.2 35,8% contra 40,2%.
- Modelo só com unidades que mantiveram ou ampliaram equipes: troca −10,34 (p 0,001); separando os grupos, **trocas de 2019 com corte −29,86 (p 0,003)** e demais trocas −6,88 (p 0,016).
- **Conclusão:** a perda nas trocas de 2019 não é efeito mecânico do corte. Ela aparece também onde as equipes foram mantidas, ou seja, vem da transição.

## B4 Placebo de renovação com o mesmo gestor (item 1; script 28; `B4_placebo_renovacao.csv`)
Contratos novos sem troca de gestor, segundo a lista da CTGOS:
- 2014: 2.1, 3.1 e 3.3 (Viva Rio, sucessora por incorporação da Viva Comunidade) e 5.3 (SPDM);
- 2015: 3.2 (SPDM) e 4.0, 5.1 e 5.2 (IABAS).

| Teste | Renovação | p | Troca no mesmo modelo | p |
|---|---|---|---|---|
| Renovação no ano do contrato (8) | −1,90 | 0,38 | −8,30 | 0,005 |
| No ano do contrato ou no seguinte | −3,51 | 0,22 | −8,43 | 0,003 |
| Só mesma entidade jurídica (5) | −3,87 | 0,25 | −8,41 | 0,005 |
| Permanência na AP | +1,18 | 0,39 | | |

- Diferença troca − renovação: **−6,40 (p WCR 0,03)**; IC 95% aproximado de −12,9 a +0,1.
- **Conclusão:** contrato novo com o mesmo empregador não reduz a permanência de forma significativa. Pode haver um custo pequeno do ciclo contratual (estimativas de −2 a −4), mas o custo principal vem da **mudança de empregador**.
- Limite: o mês de início das renovações não foi conferido nos PDFs, por isso o teste também foi feito com o ano seguinte.

## B5 Intervalos de confiança e diferença mínima detectável (item 6; script 29; `B5_ic_e_dmd.csv`)
IC 95% pelo EP agrupado com t de 9 g.l.; diferença mínima detectável (DMD) com 80% de poder = 3,15 × EP. Aproximações; o p de referência continua o do WCR.

| Comparação | Coef. | IC 95% | DMD 80% | p WCR |
|---|---|---|---|---|
| Efeito da troca | −8,24 | −14,5 a −2,0 | 8,7 | 0,01 |
| Efeito da renovação | −1,90 | −6,7 a +2,9 | 6,7 | 0,38 |
| Troca − renovação | −6,40 | −12,9 a +0,1 | 9,1 | 0,03 |
| RioSaúde (com − sem) | +2,42 | −5,2 a +10,0 | 10,6 | 0,49 |
| Mudança de vínculo no CNES | −4,40 | −11,2 a +2,4 | 9,4 | 0,23 |
| Retorno de gestor anterior | +1,61 | −8,0 a +11,3 | 13,4 | 0,75 |
| Emergencial ou curto | −9,21 | −17,0 a −1,4 | 10,8 | 0,02 |
| Trocas de 2019 com corte | −16,41 | −23,4 a −9,5 | 9,7 | 0,01 |

- **Afirmação C:** a amostra só detectaria diferenças acima de cerca de 10 p.p. entre gestores de natureza distinta. A formulação correta é: "não se encontrou diferença associada à natureza jurídica do novo gestor, mas a amostra só detectaria diferenças grandes, acima de cerca de 10 pontos percentuais".

## B6 Profissionais perdidos (item 7; script 30; `B6_*.csv`)
Saídas adicionais atribuíveis à troca = vínculos em dez/t × efeito do grupo (modelo de três grupos). Faixa pelo IC 95%.

| Grupo | Trocas | Vínculos médios | Saídas adicionais por troca (faixa) | Total |
|---|---|---|---|---|
| Trocas de 2019 com corte | 3 | 312 | **69** (39 a 99) | 206 |
| Emergencial sem corte | 2 | 217 | 13 (0 a 45) | 27 |
| Demais trocas | 18 | 202 | **11** (3 a 20) | 201 |
| **Total** | 23 | | | **434** (164 a 741) |

- São cerca de 218 médicos e 217 enfermeiros. Cerca de 343 (79%) deixaram a ESF.
- As **três trocas de 2019 respondem por quase metade (47%)** das saídas adicionais das 23 trocas.
- São estimativas do modelo (saídas além das esperadas sem troca), não contagens. Ficam de fora as duas trocas de 2011 com menos de 30 vínculos.

## Como fica a tese
- **A, reforçada:** o custo vem da mudança de empregador, porque renovar com o mesmo gestor não tem efeito significativo e a diferença entre os dois é significativa. Somam-se o placebo fora da ESF (B1) e a permutação (B2).
- **B, reforçada no ponto mais vulnerável:** a perda das trocas de 2019 não é mecânica do corte. Pendente: a definição documental de "transição desorganizada" (item 2 da proposta), para ampliar os casos além de um único episódio e tirar a circularidade.
- **C, reformulada:** ausência de diferença detectável, com DMD de cerca de 10 p.p.
- **Escala:** a troca típica custa cerca de 11 profissionais por AP; uma transição de crise, cerca de 69.
