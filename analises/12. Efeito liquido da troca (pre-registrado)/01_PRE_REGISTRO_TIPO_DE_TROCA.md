# Pré-registro: o custo mensal para as equipes depende de como a troca acontece?

Registrado em 22/11/2026, antes de estimar o efeito mensal por tipo de troca.
Já conhecido:
- teste anual da classificação documental de 20/11 (D4): organizadas −6,7 e desorganizadas −8,0, diferença ns;
- exploratório anual: fins antecipados de fato (rupturas) −12,8 contra −5,9 (p 0,06);
- efeito mensal agregado das 20 trocas de 2019–2022: J +4,87 p.p./mês.
O efeito mensal por tipo nunca foi estimado.

## Classificação (tirada do D3_codificacao_25_trocas.csv, fixada antes de rodar; só as 20 trocas de 2019–2022)
- RUPTURA: o instrumento que sai termina por termo de resilição ou rescisão com efeito na data da troca
  (V1 antecipado, sem ser deduzido das datas nem previsto em aditivo como ponte): 2.1/2020, 3.1/2020 e 5.3/2021.
- EMERGENCIAL/CURTA: o instrumento que entra é emergencial ou tem vigência de 12 meses ou menos: 4.0/2019, 5.1/2019 e 5.2/2019.
  Ressalva registrada: são as mesmas trocas de 2019 com corte de equipes, então este grupo não separa emergência de corte.
- DEMAIS: as outras 14 (fim por prazo, ponte prevista até o chamamento, convênio no fim do prazo ou convocação pública).

## Modelo
- Painel mensal AP × mês (painel_ap_mes.csv), desfecho y1 (saída da unidade), EF de AP e de mês, WCR Webb 9.999, como no pré-registro 00 da pasta 09.
- Regressores: J, P3, Bpre e Bpost para todas as trocas, mais J_RUPT e J_EMERG (J só das trocas do grupo).
  Assim, J_RUPT e J_EMERG medem a diferença em relação às DEMAIS, e J mede o efeito das DEMAIS.
- Critério E-1: J_RUPT > 0 e p < 0,05 ⇒ "rupturas antecipadas custam mais permanência que as demais trocas".
- Critério E-2: J_EMERG > 0 e p < 0,05 ⇒ "entradas emergenciais ou curtas custam mais" (com a ressalva do corte).
- Relatar sempre: J das DEMAIS com p (as trocas planejadas também custam?); o mesmo modelo para y3 (mudança de vínculo de quem fica);
  e a DMD de cada diferença (3,15 × EP).
