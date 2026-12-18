# Definição da contagem nacional de trocas estritas (registrada antes de contar)

Data: 22/11/2026 (UTC). Esta etapa só conta eventos; nenhum desfecho (saída de profissionais) é olhado.

## Regras
- **Registro:** união dos 10 snapshots de rlAdmGerenciaCnes (2018-01 a 2026-10), com a mesma regra de duplicatas do Passo 0.
- **Unidades de APS:** tbEstabelecimento do snapshot de 2026-10, com TP_UNIDADE 01 (posto de saúde) ou 02 (centro de saúde/unidade básica).
  - Unidades extintas antes de 2026-10 podem faltar; isso será declarado.
- **Troca estrita na unidade, no mês t:** existe uma raiz de CNPJ (8 dígitos) A em vigor em t−3 e não em t+3, e uma raiz B em vigor em t+3 e não em t−3, com A e B não vazios. É a regra do diagnóstico do Passo 0, com precisão de 5/5 no Rio.
  - Meses consecutivos que satisfazem a regra formam um episódio; o mês do evento é o mediano do episódio.
- **Janela útil:** eventos de 2019-04 a 2025-09, para haver pelo menos 3 meses antes e depois dentro da série.

## Saídas
- Número de episódios e de unidades.
- Contagem por município (código IBGE), por ano e por pares de raiz de CNPJ (A → B).
- Agregação município-mês: episódios que atingem várias unidades do mesmo município no mesmo mês (troca em bloco, como no Rio).

## Critério para seguir ao Passo 1 (heurístico, fixado antes de contar)
- Seguir se houver **pelo menos 100 unidades** com troca estrita na janela, em **pelo menos 10 municípios** além do Rio.
- Abaixo disso, a réplica nacional por essa rota não tem poder suficiente. A alternativa é validar a rota do CNPJ do empregador (tbCargaHorariaSus).
