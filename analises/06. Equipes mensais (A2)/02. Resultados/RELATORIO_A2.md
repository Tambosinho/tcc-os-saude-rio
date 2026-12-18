# Relatório da A2: equipes de Saúde da Família mês a mês em torno das trocas (20/11/2026)

**Pergunta.** As trocas de gestor vêm acompanhadas de desativação de equipes? Isso daria um canal concreto para a ICSAP, distinto da rotatividade individual.

**Resposta curta.** Não de forma robusta. Com todas as trocas, o número de equipes fica cerca de 12% abaixo do esperado no ano anterior e no ano seguinte à troca, sem salto na troca. Mas o resultado desaparece sem as trocas de 2011, com tendência por AP ou com a contagem em nível em vez de log. O sinal vem das trocas da fase de implantação, quando as APs tinham poucas equipes e cresciam rápido.

## A2.1–A2.2 Dados (`03. Bases/equipes_esf_ap_mes.csv`)
- CNES-EP mensal do RJ, jan/2009–set/2025: 201 arquivos baixados do FTP do DATASUS em 20/11/2026, sem falhas. Cache em ~/work/ep, fora do OneDrive; o script 01 baixa de novo se preciso.
- Equipe ativa: DT_DESAT = 900001 ou posterior à competência. AP pelo DISTRSAN da unidade (todas as equipes com AP).
- **Mudança de código em mai/2020:** o CNES passou a usar o tipo 70 (eSF). As equipes tipo 70 de mai/2020 tinham, em abr/2020, os tipos 01, 02, 03, 04, 10, 11, 33, 34, 35, 36, 37 e 38. A série harmonizada usa esses 12 tipos até abr/2020 e o tipo 70 depois: 1.080 equipes em abr/2020 e 1.077 em mai/2020, sem quebra.
- A definição estreita (01, 02, 03, 33, 34, 35), usada na Parte 2 e na H1, fica mais próxima do e-Gestor (dez/2019: estreita 820, e-Gestor 858, harmonizada 1.077), mas quebra em mai/2020 (766 → 1.077).
- Impacto na H1: em cada ano de 2010 a 2019, no máximo 22 vínculos de médico ou enfermeiro da ESF estão em unidades que só a definição harmonizada incluiria, contra 600 a 2.823 na base. Menos de 1,5%, sem efeito prático na Fase 5.

## A2.3 Event study (`A2.3_event_study_equipes.csv`)
Desfecho: 100 × ln(equipes), em que o coeficiente equivale aproximadamente a uma diferença percentual. EF de AP e ano-mês, EP por AP, WCR Webb (9.999).

| Modelo | Antes | Depois | Salto |
|---|---|---|---|
| Trimestres (−12 a −1 / 0 a 11) | −7,4; −10,7; −13,6; −15,1 | −14,7; −12,4; −11,5; −11,1 | |
| Agregado 12 meses | −11,6 (p 0,006) | −12,2 (p 0,004) | −0,7 (p 0,97) |
| Semestres em 24 meses | −5,2 (ns); −6,4 (ns); −11,0; −17,3 | −17,6; −15,8; −16,2; −14,4 | |
| Estreita, até abr/2020 (999 rep.) | −10,9 (p 0,10) | −27,0 (p 0,004) | −16,1 (p 0,057) |
| % estreita/harmonizada, até abr/2020 | −0,5 (p 0,90) | −5,9 (p 0,24) | −5,5 (p 0,30) |

## A2.4 Robustez (`A2.4_robustez.csv`, `A2.4_permutacao.csv`; 999 rep.)

| Teste | Antes | Depois | Salto |
|---|---|---|---|
| Principal | −11,6 (0,009) | −12,2 (0,007) | −0,7 (0,97) |
| R1 / R2 | −11,8 / −12,8 (≤ 0,006) | −12,6 / −13,8 (≤ 0,009) | ~−1 (ns) |
| **R3 (sem 2011)** | **−9,6 (0,19)** | **−4,6 (0,54)** | +4,9 (0,18) |
| Primeira do grupo / isoladas | −13,2 (0,016) / −15,4 (0,051) | −14,6 (0,001) / −15,1 (0,006) | ns |
| Sem covid-19 | −11,9 (0,032) | −12,8 (0,002) | −0,9 (0,85) |
| Até dez/2019 | −10,6 (0,091) | −21,2 (0,012) | −10,6 (0,20) |
| **Tendência linear por AP** | **−4,8 (0,10)** | **−5,4 (0,21)** | −0,5 (0,92) |
| **Em nível (equipes, sem log)** | **+4,0 (0,49)** | **+2,5 (0,65)** | −1,6 (0,25) |
| Deixa uma AP fora | −10,2 a −14,3 (p ≤ 0,048) | −9,4 a −14,6 (p ≤ 0,028) | ns |
| Permutação (2.000) | p 0,114 | p 0,052 | p 0,866 |

Figura A2-1 (`04. Figuras`): event study por trimestre com todas as trocas e sem as de 2011.

## Leitura
1. **Nenhuma troca é seguida de queda adicional de equipes:** o salto é nulo em todas as especificações.
2. **A queda em torno das trocas não é robusta.** Ela depende das trocas de 2011 (implantação: APs com poucas equipes crescendo rápido, o que em log gera grandes diferenças) e some com tendência por AP ou com a contagem em nível.
3. **Sinal localizado na crise de 2019.** Nas trocas até 2019, há queda depois da troca (−21% na harmonizada, −27% na estreita). É coerente com a Fase 4: as trocas de 2019 nas APs 4.0, 5.1 e 5.2 coincidiram com cortes de 24% a 37% dos vínculos. É um traço daquela crise, não das trocas em geral.
4. **Consequência:** a A2 não oferece um canal robusto para a associação entre troca e ICSAP. Fica reforçado que o efeito robusto da troca é sobre a permanência dos profissionais (Fase 5), não sobre o número de equipes.
