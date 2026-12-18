# Adendo 1 ao pré-registro mensal: a troca abre vacância temporária?

Registrado em 21/11/2026, depois dos resultados de y1–y4 (00_PRE_REGISTRO_MENSAL.md) e antes de qualquer cálculo dos desfechos abaixo.
Motivação: o teste anual T4c (equipes sem médico) foi impreciso; com dados mensais é possível ver se a capacidade cai nos meses da troca.

## Desfechos, por AP e mês t
- y5: carga horária semanal total de médicos da ESF (soma de HORA_AMB + HORAOUTR, limitada a 40 h por vínculo; sem residentes)
  dividida pela média da AP nos 12 meses de jul/2018 a jun/2019 (índice, base = 100). AP sem troca no período de base: todas.
- y6: o mesmo para enfermeiros da ESF.
- y7: número de vínculos de médicos ESF ativos em t, mesma normalização (para separar pessoas de horas).

## Modelo
- O mesmo M-J (J = k 0..+2; P3 = k −3..−1; bins [−12,−4] e [+4,+12]; EF de AP e mês; WCR Webb 9.999), acrescido de
  J2 = k +3..+6 (os bins de controle passam a ser [−12,−4] e [+7,+12]).

## Critérios
- V1: J em y5 negativo e p < 0,05 ⇒ "a troca abre vacância temporária de horas médicas".
- V2: J2 em y5 com p ≥ 0,05 ⇒ "a vacância se fecha em até três meses"; J2 negativo e p < 0,05 ⇒ "a vacância persiste de 3 a 6 meses".
- y6 e y7 relatados com o mesmo modelo, sem critério próprio.
