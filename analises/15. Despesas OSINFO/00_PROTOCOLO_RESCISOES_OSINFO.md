# PROTOCOLO PRÉ-REGISTRADO — RESCISÕES PAGAS NAS TROCAS (CONTAS TRANSPARENTES / OSINFO)

Registrado antes de qualquer contagem ou soma de rescisões por mês, contrato ou troca.

## 0 O que já foi visto
- **Perfil estrutural das três exportações** (00_perfil.txt):
  - 7.730.098 linhas;
  - tipos de documento, incluindo "Rescisão de Contrato de Trabalho" (182.131 linhas no total) e "Fundo de Garantia";
  - instituições e o intervalo de referências de cada uma;
  - contagem de linhas por contrato, somando todos os tipos.
- Não foram vistas contagens nem valores de rescisão por mês ou por contrato.
- O IPCEP não está nas exportações. A sigla "ipps" é o Instituto de Pesquisa e Promoção da Saúde, com dados de 2023 a 2025 e fora do escopo.
- **Fora desta fonte, já se viu:**
  - na RAIS 2021, demissões sem justa causa de médicos e enfermeiros da ESF em OS: 67 em fevereiro, 98 em julho e 87 em agosto;
  - o excesso de saída por troca no CNES;
  - a classificação de empregador por unidade (pasta 14/06).

## 1 Perguntas
- **Q1 (rescisão coletiva):** quando o empregador muda na troca, a OS que sai paga rescisões em massa?
- **Q2 (controle):** quando o contrato de gestão muda e o empregador continua o mesmo, não há rescisão em massa?
- **Q3 (valor medido):** quanto foi efetivamente pago em rescisões nas trocas, sem premissas?

## 2 Dados e definições
- **Fonte:** OSINFO / Contas Transparentes, Financeiro OSINFO → Despesas. Exportado por João Pedro Tambosi em 23/11/2026. Três arquivos CSV na pasta 15.
- **Documento de rescisão:** linhas com Tipo Documento = "Rescisão de Contrato de Trabalho".
- **Pessoas:** contadas por hash (SHA-256 com sal local) de Razão/Nome dentro do contrato. Nomes e CPF não são gravados em nenhum arquivo de saída.
- **Mês:** o campo Referência (competência).
- **Valor:** Valor Pago, em R$ nominais, convertido para R$ de 2025 pelo IPCA (mesmos fatores anuais da pasta 12; quando um ano faltar, IPCA de dezembro a dezembro).
- **Unidades fora do escopo:** linhas cuja Unidade contém UPA, HOSPITAL, MATERNIDADE, CER ou "COORDENA" saem. Fica a APS do contrato, incluindo a sede.
- **Janela da troca:** referências de m0−2 a m0+2 (5 meses).
- **Base do contrato:** os meses do contrato fora de qualquer janela de início, de fim ou de troca (±2 meses), com pelo menos 6 meses.
- **Razão de concentração (RC):** RC = rescisões na janela / (5 × média mensal da base). Se a base for zero, RC é infinita quando houver rescisões na janela.

## 3 Contratos e eventos
**Q1: trocas com mudança de empregador (contrato que sai).**

| Troca (m0) | Contrato que sai |
|---|---|
| 5.1/2019 (201907) | iabas 014/2015 |
| 5.2/2019 (201907) | iabas 007/2015-52 |
| 4.0/2019 (201908) | iabas 016/2015 |
| 1.0/2019 (201911) | spdm 021/2013 |
| 2.1/2020 (202003) | viva 019/2014 |
| 3.1/2020 (202003) | viva 030/2014 (só a parte da Viva Rio; a FIOTEC não está na fonte) |
| 4.0/2020 (202008) | fas 002/2020 |
| 5.3/2020 (202010) | spdm 020/2014 |
| 2.2/2021 (202103) | instituto_gnosis 007/2015 |
| 2.1/2021 (202104) | riosaude 013/2020 |
| 3.1/2021 (202104) | riosaude 017/2020 |
| 3.3/2021 (202105) | riosaude 016/2020 |
| 5.2/2021 (202105) | riosaude 061/2019 |
| 5.1/2021 (202108) | riosaude 062/2019 |
| 5.3/2021 (202108) | fas 007/2020 |
| 3.2/2021 (202109) | spdm 025/2015 |
| 4.0/2022 (202205) | instituto_gnosis 008/2020 |
| 1.0/2022 (202206) | ideias 025/2019 |

- Também entra a resilição da 3.3 em fev/2020 (viva 146/2014; m0 = 202002), registrada como evento adicional e reportada à parte.
- Sem dados: 5.2/2020 (IPCEP).

**Q2: mudança de contrato sem mudança de empregador (controles).**
- C1: 5.1/2020 (m0 202001). A gestão passou do IPCEP para a RioSaúde, mas a RioSaúde já era a empregadora desde jul/2019. Contrato riosaude 062/2019, janela 2019-11 a 2020-03.
- C2: na AP 4.0, a troca do contrato emergencial do CEP 28 (fas 011/2019) pelo da CEPP (fas 002/2020), mesmo CNPJ, em jan/2020 (m0 202001). Contrato fas 011/2019, janela 2019-11 a 2020-03.

## 4 Regras
- **R-Q1 (rescisão coletiva):** suportada se pelo menos 80% das trocas de Q1 com dado tiverem RC ≥ 5 **e** pelo menos 30 pessoas distintas rescindidas na janela.
  - Também se reporta, de forma descritiva, a relação entre pessoas rescindidas na janela e o estoque ESF de todas as CBOs no CNES (PF, s−1). O contrato cobre mais pessoal que essas CBOs, então a relação pode passar de 1.
- **R-Q2 (controles):** suportada se os dois controles tiverem RC < 2 **e** menos de 30 pessoas rescindidas na janela. Se um controle tiver RC ≥ 5, o contraste está refutado.
- **Q3 (descritivo, sem regra):**
  - soma de Valor Pago das rescisões nas janelas de Q1, por troca e no total, em R$ de 2025;
  - valor por pessoa rescindida;
  - excesso de "Fundo de Garantia" na janela em relação à base (5 × média da base). O recolhimento rescisório do FGTS, incluindo a multa, costuma sair em guia própria; a diferença entre a janela e a base é a medida, sem nenhuma alíquota suposta.

## 5 Limitações declaradas
1. A competência da rescisão pode ser lançada com defasagem; a janela de ±2 meses absorve parte disso.
2. O lançamento por unidade depende da OS; a sede foi mantida.
3. Faltam o IPCEP e a FIOTEC.
4. Contratos com início recente têm base curta.
5. A RioSaúde é empresa pública. Ainda assim, seus contratos com a SMS aparecem no OSINFO e entram na análise.

## 6 Saídas
Somente agregados por contrato × mês e por troca (OS_*.csv) e RELATORIO_RESCISOES_OSINFO.md. Nenhum nome, CPF ou hash é exportado.
