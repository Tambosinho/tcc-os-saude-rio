# Pré-registro: portão de qualidade do registro nacional de gerentes (Passo 0)

Data: 22/11/2026 (UTC), registrado antes de cruzar o registro com o calendário de trocas do Rio.

## O que já foi visto antes deste registro (declaração)
- Contagens gerais do snapshot rlAdmGerenciaCnes de 2026-10: registros, estabelecimentos, CNPJs e municípios.
- A distribuição dos registros por ano de início e os CNPJs mais frequentes no Rio.
- Nenhuma data de registro do Rio foi comparada com as trocas documentadas.

## Objetivo
Verificar se o registro nacional de gerente ou administrador do CNES capta as trocas de gestor de APS que documentamos no Rio. Só se captar a réplica nacional prossegue.

## Dados
- **Registro:** rlAdmGerenciaCnes extraído de BASE_DE_DADOS_CNES_AAAAMM.ZIP (DATASUS).
  - **Base principal:** união, sem duplicatas (CNPJ, unidade, início), dos snapshots de janeiro de 2018 a 2026 mais o de 2026-10. Se o snapshot de janeiro não existir, usa-se o mês disponível mais próximo.
- **Calendário de referência:** 3.1_trocas_gestor.csv (25 trocas, com data ao dia). O mês do evento m0 é o da data de início, mais um mês se o dia for maior que 15 (mesma regra do painel mensal).
- **Unidades de ESF do Rio por AP:** APOIO/cnes_ap_ano.csv.gz, com tem_esf = 1, AP_fixa e o ano da troca.

## Definições
- **Gerente da unidade no mês t:** conjunto dos CNPJs com vigência cobrindo o mês t. Vigência final vazia equivale a "em vigor".
- **Mudança na unidade no mês t:** o conjunto de t é diferente do de t−1. Inclui passar de vazio para preenchido e o contrário, para não perder as passagens pela RioSaúde caso ela não esteja registrada.
- **Troca captada:** pelo menos 50% das unidades de ESF da AP no ano da troca têm mudança em algum mês de [m0−2, m0+2].

## Critério do portão (principal)
- **Recall** nas 20 trocas de 2019–2022 (a amostra do resultado mensal): proporção captada.
- **Segue para o Passo 1 se recall ≥ 70%** (pelo menos 14 de 20). Abaixo disso, a réplica nacional não é feita com esse registro.

## Relatados, sem efeito no portão
- **Recall nas 5 trocas de 2011–2015.**
- **Recall com uma regra mais frouxa:** pelo menos uma unidade da AP com mudança na janela.
- **Erro de data:** mediana da diferença, em meses, entre m0 e o mês modal de mudança das unidades da AP.
- **Falsos positivos:** meses-AP de 2019–2022 em que pelo menos 50% das unidades de ESF da AP mudam e que não estão a até 2 meses de uma troca documentada. A precisão é a proporção de eventos detectados que correspondem a trocas documentadas.
  - Se a precisão ficar abaixo de 50%, a construção nacional dos eventos exigirá filtros adicionais, que serão pré-registrados no Passo 1.
- **Cobertura:** proporção das unidades de ESF do Rio que aparecem no registro em algum momento.
