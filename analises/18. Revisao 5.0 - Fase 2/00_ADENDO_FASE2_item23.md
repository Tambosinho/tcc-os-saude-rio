# Adendo ao protocolo da Fase 2, item 2.3: trajetória individual de quem estava na AP antes da troca

Registrado antes de qualquer contagem por evento. Substitui a parte 2.3 de 00_PROTOCOLO_FASE2_itens22_23.md nos pontos abaixo; o resto continua valendo.

## Motivo do adendo
1. A avaliação de viabilidade anterior usou um único mês atípico (mar./2021) e estava errada (RELATORIO_FASE2.md, "Correção ao item 2.3").
2. A fonte passa a ser o extrato de vínculos de ESF já baixado na pasta 13 (04. tbCargaHoraria ESF mensal, mar./2019 a out./2022). Ele traz unidade, pessoa (CO_PROFISSIONAL_SUS), CBO, vínculo e raiz do CNPJ empregador, apenas para médico de família (225142) e enfermeiro da ESF (223565). Não há download novo.
3. O extrato termina em out./2022, então a comparação com as prorrogações de 2023–2026 fica inviável. Ela é substituída por janelas-base das mesmas APs, longe de trocas.

## Viabilidade (calculada antes da classificação)
- Parcela de CNPJ vazio entre médicos e enfermeiros não residentes do Rio, por mês, de mar./2019 a out./2022.
- Regra: o item segue se a parcela for de no máximo 30% em pelo menos 80% dos meses k −1 dos eventos.
- A parcela que interessa é a dos vínculos não empregatícios. O CNPJ vazio com vínculo 01 (empregatício) é tratado como empregador público (RioSaúde ou município), categoria própria.

## Definições
- **População:** pares pessoa × unidade (com o mapa de recadastramento) de médicos e enfermeiros não residentes (vínculo diferente de 05), em unidades da AP do evento, no mês k −1.
- **Empregador:** raiz do CNPJ. Se vazia, "público" quando o vínculo é 01 e "indeterminado" nos demais casos. Havendo mais de um vínculo no par, vale o mais frequente.
- **Situação em k +3 e em k +6:**
  - A: mesma unidade, empregador diferente;
  - B: mesma unidade, mesmo empregador;
  - C: fora da unidade, mas em outra unidade do município;
  - D: ausente do município (como médico ou enfermeiro da ESF).
  - Quando o empregador é indeterminado em k −1 ou em k +h, a situação é "mesma unidade, indeterminado". Ela é relatada à parte e fica fora do denominador de A/(A+B).
- **Meses sem dado:** k +6 além de out./2022 fica ausente e é relatado.
- **Janela-base:** para cada AP, todo mês s do extrato sem troca da AP de s −12 a s +12. Aplica-se a mesma classificação com s no lugar de k −1. A base de cada AP é a média dessas janelas.
- **Eventos:** as 20 trocas de 2019 a 2022 da Fase 1, com m0 pela regra do dia 15.

## Critério (fixado agora)
- **C2.3:** "a troca muda o empregador de quem fica na unidade" se, em k +3, a média entre eventos da diferença [A/(A+B) na troca − A/(A+B) na base da mesma AP] for positiva e o IC 95% por bootstrap de eventos (9.999 réplicas, semente 20261124) ficar acima de zero.

## Descritivos
- Parcelas A, B, C e D em k +3 e k +6, por evento e na média.
- Mês em que a maioria dos que ficaram na unidade aparece com o novo empregador (primeiro k de 0 a +6 com A > B).
- Comparação de D (saída do município) entre trocas e base.

## Privacidade
Identificador interno do CNES só em memória; saídas agregadas por evento e AP.
