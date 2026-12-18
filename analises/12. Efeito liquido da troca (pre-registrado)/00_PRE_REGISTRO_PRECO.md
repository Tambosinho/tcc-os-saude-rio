# Pré-registro: a troca de OS reduz o custo por equipe de forma persistente? (frente "preço" do efeito líquido)

Registrado em 22/11/2026, antes de estimar qualquer efeito além do ano da troca.
Já conhecido (B2, pré-registro de custos de 21/11):
- no ano da troca, a despesa por equipe cai 219 mil (R$ de 2025; p 0,08), 277 mil no event study (p 0,02), 235 mil no ano seguinte (p 0,05) e 189 mil no ano anterior (ns);
- troca − renovação −362 (p 0,02);
- a despesa vem do painel Contas Transparentes, só em totais anuais por contrato; não há série mensal guardada para checar lacunas de registro.
Todo resultado será relatado. O que não estiver aqui será rotulado como exploratório.

## Parte A: despesa realizada por equipe (painel AP-ano, 2012–2025, base B2_base_ap_ano.csv)
- Desfecho principal: despesa dos contratos de APS (sem unidades fora da APS), em R$ mil de 2025, dividida pela média anual de equipes harmonizadas.
- Regressores (contagens, para trocas sobrepostas), da lista base de trocas e da lista de renovações da B2:
  - trocas: Tpre (k = −1), T0 (k = 0), Tpost (k = +1 a +3);
  - renovações: Rpre, R0, Rpost, com as mesmas janelas.
- Modelo: MQO com EF de AP e de ano; EP por AP; p por WCR Webb 9.999.
- Critério A-1: Tpost negativo e p < 0,05 ⇒ "a troca reduz o custo por equipe de forma persistente".
- Relatar sempre: Tpost − Rpost; T0; Tpre como diagnóstico de lacuna de registro ou desmobilização do gestor que sai.
  Se Tpre for negativo e da mesma ordem de T0, a queda no ano da troca não pode ser lida como preço.
- Decomposição (mesmo modelo): log da despesa total e log das equipes. Diz se a queda vem de gastar menos ou de ter mais equipes.
- Sensibilidades registradas:
  - S1: sem 2019 e 2020 para todas as APs (crise, pandemia e RioSaúde);
  - S2: sem as APs 4.0, 5.1 e 5.2 em 2019–2022 (trocas com corte e trocas sucessivas);
  - S3: desfecho em log.

## Parte B: preço contratado por equipe (descritivo, depois da Parte A)
- Para cada contrato de gestão de ESF com cronograma de desembolso legível:
  - preço mensal = linha de total do cronograma no 1º mês com o número de eSF da linha "RH equipes de saúde da família", dividido por esse número;
  - valores em R$ de 2025 pelo IPCA do ano de assinatura.
- Comparar o contrato novo com o anterior da mesma AP, separando troca de renovação. Sem inferência; todo número conferido na imagem da página.

## Limites reconhecidos
- O painel registra a despesa informada pela OS: lacunas na saída do gestor podem reduzir a despesa do ano da troca sem ser preço.
- Com 10 APs, o poder é limitado; a DMD (3,15 × EP) será relatada.
