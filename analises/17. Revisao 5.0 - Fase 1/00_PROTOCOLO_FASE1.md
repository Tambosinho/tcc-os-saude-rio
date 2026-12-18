# Protocolo da Fase 1 (revisão para a Versão 5.0): datação, janelas exclusivas, pré-tendências, renovações, rescisões por evento e multiplicidade

Registrado em 2026-11-24 (UTC), antes de calcular qualquer medida nova abaixo. Soma SHA-256 e MD5 em arquivos ao lado.

## Já conhecido antes do registro
- Resultados do pré-registro mensal (09/00_PRE_REGISTRO_MENSAL.md): J em y1 = +4,87 (EP 0,86; p 0,003); P3 = +0,46 (p 0,51); k0 = +8,9, k+1 = +4,1, k+2 = +2,1.
- Sensibilidades: sem as trocas de 2019 com corte, 3,82 (p 0,011); ausência só em t, 4,92; R1, 5,27.
- Rotina nacional aplicada ao Rio: +4,89 com eventos sobrepostos e +4,02 com janelas exclusivas.
- Comparação por unidade: excesso de +12,5 (IC 8,2 a 17,0); meses −6 a −4: 19,2% contra 14,6% (+4,6).
- ES_RIO (rotina nacional): k −6 = +2,09, k −5 = +0,64, k −4 = +1,91, todos com p > 0,15.
- Construção de y1, conferida no código em 24/11: y1(t) = proporção dos vínculos presentes em t−1 ausentes em t e em t+1. Indicadores somados quando janelas se sobrepõem. Bins de controle [−12, −4] e [+4, +12]; referência = meses fora de ±12.
- Base por unidade (frente 1): meses m sem troca entre m−3 e m+5.
- Nenhuma das medidas abaixo foi calculada.

## Dados
- Painel AP-mês jul/2018–mai/2023 (09/03. Resultados/painel_ap_mes.csv). Para novas variáveis, os microdados pf_rio_AAAAMM (CPF mascarado pelo DATASUS, só em memória).
- Painel jan/2010–jan/2016 (painel_ap_mes_2010_2016.csv).
- 20 trocas de 2019–2022 e a regra de m0 do pré-registro (dia > 15 → mês seguinte).
- Inferência: mesma função CR1 e WCR restrito com pesos de Webb (est_fase5), 9.999 réplicas, semente 20261124, 10 clusters (AP).

## 1.1 Datação da saída (descritivo, sem critério de rejeição)
- **D0, principal:** y1(t), datada no primeiro mês de ausência.
- **D1, último mês presente:** y1_ult(t) = y1(t+1), isto é, saída atribuída ao último mês em que a pessoa aparece na unidade. Equivale a deslocar o tempo do evento em uma unidade.
- **D2:** ausência só em t (y1_so_t).
- Para cada datação: M-ev com k de −3 a +3 e bins, como no pré-registro. Relatar o k com maior coeficiente e a soma de k −1 a +2.
- **Cruzamento com a rescisão:** nas trocas com rescisão por pessoa no OSINFO (OS_serie_docs_rescisao_m-6_m+6.csv), relatar, troca a troca, o mês de pico das rescisões e o mês de pico de y1 (D0) da AP, em k. Descritivo.
- Leitura combinada antes de ver: se o pico em D1 for k −1 e o da rescisão for k 0, a saída é de quem estava na unidade até o mês anterior à entrada da nova entidade e deixa de aparecer quando o vínculo antigo é encerrado.

## 1.2 Janelas exclusivas no mesmo painel e IC da estimativa principal
- **E1:** retirar as AP-mês que estão a ±12 meses de mais de um evento.
- **E2:** atribuir cada AP-mês ao evento mais próximo (empate: o mais recente) e marcar J, P3 e bins só desse evento.
- **E3:** usar só os eventos sem outro evento da mesma AP a menos de 12 meses. As AP-mês a ±12 dos eventos descartados saem da amostra.
- Modelo M-J para y1.
- **Critério (fixado agora):** a conclusão "a diferença não depende da sobreposição de eventos" vale se J for positivo, com p < 0,05, em E1 e E2, e o coeficiente for pelo menos 50% de 4,87 nas duas. Caso contrário, relatar como dependente. E3 é relatada sem critério (amostra menor).
- **IC 95% de J (principal):** inversão do teste WCR restrito sobre uma grade de valores b0 (passo de 0,05). Impõe-se H0: βJ = b0 subtraindo b0·J de y1. O IC é o conjunto de b0 com p ≥ 0,05.

## 1.3 Pré-tendências
- **T1:** teste conjunto H0: βP3 = βBpre = 0 no M-J (y1). Estatística de Wald com CR1; WCR restrito impondo as duas restrições.
- **T2:** estudo de evento com um indicador para cada k de −12 a +12 (referência: fora de ±12); teste conjunto dos 12 leads (k −12 a −1). Wald com CR1 e WCR restrito.
- **Critério:** p ≥ 0,10 → "sem evidência conjunta de tendência prévia"; p < 0,10 → "há evidência de tendência prévia", relatada como tal, e T3 passa a ser a leitura principal da robustez.
- **T3, extrapolação linear:** no estudo de evento de T2, ajustar uma reta aos leads de −12 a −1 (MQO ponderado pelo inverso da variância) e subtrair a reta extrapolada de k 0 a +2. Relatar a média ajustada de k 0 a +2, com IC por bootstrap de AP (WCR, mesma semente). Descritivo.
- **T4, base por unidade:** recalcular o excesso por unidade-troca com duas bases:
  - B1: meses sem troca entre m−6 e m+5, o que exclui da base os meses −6 a −1 e 0 a +5 de cada troca;
  - B2: meses a 12 ou mais de qualquer troca.
  - Excesso agregado com IC por bootstrap de trocas (9.999), como em 16/00_PROTOCOLO_IC_EXCESSO.md. Descritivo; relatar a variação em relação a +12,5.

## 1.4 Renovações de 2014–2015 no painel mensal
- **Pré-condição:** o mês de início de cada renovação conferido em documento (contrato, termo aditivo ou termo de encerramento do contrato anterior). Renovações sem data documentada ficam fora, e isso é relatado.
- **Modelo:** M-J no painel 2010–2016 com dois conjuntos de indicadores, um para as trocas de 2011–2015 e outro para as renovações.
- **Critério:** "a renovação não reproduz o pico de saída" se J_renov tiver p ≥ 0,05 e coeficiente menor que 2,44 (metade de 4,87). Com menos de quatro renovações datadas, a análise fica descritiva.

## 1.5 Rescisões por evento
- Reorganizar a série de pessoas rescindidas (OSINFO) por evento, de −3 a +6:
  - 3.3/2020 (Viva Rio → RioSaúde, 21/02/2020) como evento da variante R1;
  - 3.3/2021 (RioSaúde → SPDM, mai/2021) separado.
- **Classificação de cada evento:**
  - pico na janela (k 0 a +2);
  - pico depois (+3 a +6);
  - sem pico;
  - sem medida por pessoa.
- Descritivo. A contagem de pessoas inclui trabalhadores de fora da ESF; a razão sobre o estoque é mantida.

## 1.6 Multiplicidade
- **Famílias (fixadas agora, antes de recalcular):**
  - **F1, permanência no Rio (confirmatórios):** painel anual principal; J em y1; J em y2; J em y3; rotatividade no trimestre da troca.
  - **F2, mecanismo:** diferença por mudança de empregador (R1); RAIS 2022 (razão de demissões); placebo y4 (teste de não rejeição, fora do ajuste).
  - **F3, indicadores de saúde:** salto da ICSAP; segunda etapa permanência → ICSAP; pré-natal P-1; pré-natal P-2 (agrupado por AP).
  - **F4, replicação nacional:** os quatro tipos de troca (WCR por município).
- **Ajuste:** Holm (controle de FWER) e Benjamini-Hochberg (FDR) dentro de cada família, a 5%. Os demais testes dos apêndices são rotulados como exploratórios, sem ajuste.
- Os p-valores vêm dos arquivos de resultado já gravados; nenhum teste é refeito para esta etapa.

## Privacidade
CPF mascarado só em memória; saídas agregadas por AP, unidade ou troca; nenhuma linha de microdado é impressa no console.
