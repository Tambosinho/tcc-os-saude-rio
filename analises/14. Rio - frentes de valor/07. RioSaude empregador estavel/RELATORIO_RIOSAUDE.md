# RELATÓRIO — FRENTE 4: RIOSAÚDE COMO EMPREGADOR ESTÁVEL

- **Protocolo:** 00_PROTOCOLO_RIOSAUDE_EMPREGADOR.md, md5 d5d912646bceb776984e49813110340c, registrado em 2026-11-23T10:49:14Z.
- **Scripts:** 01_celulas.py e 02_modelos.py; o 03_sensibilidade.py não estava no registro.
- **Dados:** tbCargaHoraria ESF Rio, meses limpos de abr/2019 a set/2024. São 12.213 células unidade × mês × classe e 120.664 pessoa-meses, dos quais 8.191 da RioSaúde.
- **CNPJ:** 19.402.975/0001-74, confirmado em documentos da própria RioSaúde.

## Resultados

| Modelo | Y1: saída da unidade (pp) | IC 95% (cluster unidade) | p (WCR, AP) | Y2: saída da rede ESF (pp) | IC 95% |
|---|---|---|---|---|---|
| M1: EF de AP e de mês | **+2,28** | [+0,28; +4,51] | 0,078 | −0,01 | [−1,69; +1,82] |
| M2: EF de unidade e de mês | +1,99 | [+0,01; +4,10] | 0,079 | −0,25 | [−2,05; +1,79] |
| M3: EF de AP × mês | +3,04 | [+0,38; +5,91] | 0,168 | +1,24 | [−1,04; +3,54] |
| M4: M1 + tempo desde a troca | +2,35 | [+0,15; +4,63] | 0,160 | +0,37 | [−1,53; +2,31] |

Na base, a saída nas OS é de 12,8% da unidade e de 8,3% da rede (em m+2 e m+3).

**Regra F4-1: NÃO SUPORTADA, e no sentido oposto.** Em M1, β ≥ +2 com IC > 0. Pela regra, isso indica uma RioSaúde **menos** estável na unidade. Na rede, a diferença é nula em todos os modelos.

## Sensibilidades (NÃO registradas; β de M1, sem bootstrap)
| Variante | Y1 | Y2 |
|---|---|---|
| RioSaúde só no período de gestão (até ago/2021) | +2,52 | −0,02 |
| Tirando uma AP por vez (2.1, 3.1, 3.3, 5.1, 5.2) | +1,87 a +3,19 | −0,44 a +0,62 |
| Sem os meses de mar a dez/2020 | +0,96 | −0,85 |

Taxas brutas de jul/2019 a ago/2021 (meses limpos):

| Classe | Saída da unidade | Saída da rede | Muda de unidade e fica na rede |
|---|---|---|---|
| OS | 14,1% | 9,5% | 4,6% |
| RioSaúde | 14,7% | 8,0% | **6,7%** |

## Leitura
1. A RioSaúde não reduz a rotatividade comum. Ela retém na rede como as OS, mas **movimenta mais gente entre unidades**: cerca de 2 pp a mais por janela. Esse movimento se concentra em 2020: sem esse ano, a diferença cai para cerca de +1 pp. Isso é compatível com remanejamento de pessoal pela empregadora pública na pandemia. É uma interpretação, não testada.
2. Junto com a frente 6 (custo de sair, R1), o quadro é este: o valor de um empregador estável está na **continuidade do vínculo durante a troca de gestão**, e não em uma rotatividade normal menor. Fora das trocas, o que importa para a continuidade do cuidado é a **lotação estável na unidade**, e a RioSaúde não a garantiu.
3. **Para a SMS:** separar quem gere de quem emprega só preserva o território se vier com a regra de manter a lotação do profissional na unidade durante e depois da transição. Sem essa regra, o empregador estável troca a rotatividade da rede pelo remanejamento interno.

## Limitações
- O período da RioSaúde coincide com a pandemia. O efeito fixo de mês absorve o choque comum, não o diferencial.
- As AP da RioSaúde vinham de trocas sucessivas; o M4 trata isso em parte.
- Com 10 AP, a inferência por AP é fraca: o valor p do WCR fica entre 0,08 e 0,17.
- A classe vem do registro do empregador no CNES.
