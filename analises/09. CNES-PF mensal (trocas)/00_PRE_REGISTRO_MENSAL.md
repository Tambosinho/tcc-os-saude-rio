# Pré-registro: em que mês as equipes saem? CNES-PF mensal em torno das trocas de gestor

Registrado em 21/11/2026, antes de qualquer cálculo com os dados mensais.
Antes deste registro só foram feitos: download e extração de jun/2018 a jun/2023 (61 meses, município do Rio, sem nome e sem CNS)
e a validação da extração (dez/2019 idêntico ao extrato anual: 156.227 vínculos, nenhuma diferença).
Todo resultado será relatado, cumprindo ou não o critério; o que não estiver aqui será rotulado como exploratório.

## Pergunta
A perda anual de permanência associada às trocas (−8,2 p.p. entre dezembros) se concentra nos meses da troca, como esperado se
a causa é a mudança de empregador (demissão pela OS que sai), ou se distribui ao longo do ano, como esperado se fosse tendência da AP?

## População (mesmas regras da H1, aplicadas mês a mês)
- Médicos (CBO 225142) e enfermeiros (CBO 223565) em unidades com eSF ativa no ano do mês (cnes_ap_ano, tem_esf),
  AP da unidade = AP_fixa, CNES unificado (4 recadastramentos), sem residentes (vínculo 05).
- Chave do vínculo: pessoa (CPF_PROF mascarado) × unidade × categoria.

## Trocas e tempo do evento
- As 20 trocas da lista base com início entre jul/2019 e jun/2022 (tabela 3.1_trocas_gestor.csv).
- Mês do evento (k = 0): mês da data de início; se o dia for maior que 15, o mês seguinte.
- Variante R1 (inclui a AP 3.3 em 21/02/2020) como sensibilidade.

## Desfechos, por AP e mês t (jul/2018 a mai/2023)
- y1 (principal) saída da unidade: entre os vínculos presentes em t−1, % ausentes da mesma unidade em t e também em t+1
  (a exigência de t+1 evita contar falhas pontuais de cadastro).
- y2 saída da ESF do Rio: entre os vínculos de t−1, % cuja pessoa não aparece em nenhuma unidade com eSF do Rio em t e em t+1.
- y3 recontratação de quem fica: entre os vínculos presentes na mesma unidade em t−1 e t, % com mudança do tipo de vínculo
  (dois primeiros dígitos de VINCULAC) entre t−1 e t.
- y4 placebo: y1 calculado para médicos e enfermeiros (CBO 2251/2252/2253 e 2235, exceto CBO de ESF e residentes) de unidades
  públicas (natureza jurídica 1xxx) sem eSF na mesma AP; AP da unidade pela mesma regra da B1 (AP_fixa, depois CEP).

## Modelo
- Painel AP × mês; efeitos fixos de AP e de mês-calendário (ano-mês); EP agrupado por AP (10 clusters);
  p-valor por wild cluster bootstrap restrito, pesos de Webb, 9.999 réplicas. Indicadores somados quando janelas se sobrepõem.
- M-J (teste): J = k ∈ {0, +1, +2}; P3 = k ∈ {−3, −2, −1}; bins de controle [−12, −4] e [+4, +12]; referência = meses fora de ±12.
- M-ev (descritivo): um indicador por k de −3 a +3, mais os dois bins.

## Critérios
- C1: coeficiente de J em y1 positivo e p < 0,05 ⇒ "as saídas se concentram na janela da troca".
- C2: P3 em y1 com p ≥ 0,05 ⇒ "sem antecipação nos três meses anteriores"; p < 0,05 e positivo ⇒ "há antecipação" (relatado como tal).
- C3 (descritivo): parcela da perda anual na janela = 3 × coef(J) / 8,2.
- C4: J em y3 positivo e p < 0,05 ⇒ "quem fica é recontratado na janela da troca".
- C5: J em y4 com p ≥ 0,05 e coeficiente menor que metade do de y1 ⇒ "concentração específica da ESF".
- y2 relatado com o mesmo modelo (sem critério próprio).
- Sensibilidades: sem as trocas de 2019 com corte (4.0 ago/2019, 5.1 e 5.2 jul/2019); y1 exigindo ausência só em t; R1.
