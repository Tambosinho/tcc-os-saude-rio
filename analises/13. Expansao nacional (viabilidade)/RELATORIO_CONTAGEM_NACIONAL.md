# Contagem nacional de trocas estritas e universo de unidades com empregador terceiro

- **Definição registrada:** `01_DEFINICAO_CONTAGEM_NACIONAL.md` (06:57 UTC, md5 8a3e7455…).
- **Script:** `02. Scripts/04_contagem_nacional.py`.
- **Saídas:** `03. Resultados/N0_*.csv`.

## Rota 1: registro de gerentes, critério NÃO cumprido
- O registro tem 7.836 registros e 3.592 unidades; 1.322 delas são de APS (TP_UNIDADE 01 ou 02).
- **Trocas estritas em 2019-04 a 2025-09:** 180 episódios em 154 unidades de 8 municípios.
- **Fora do Rio:** 83 unidades em 7 municípios. O critério exigia pelo menos 100 unidades em pelo menos 10 municípios.
- Fora do Rio, os eventos se concentram em 5 blocos município-mês. O maior é Porto Alegre em mar./2023, com 30 unidades em dois pares de CNPJ. Os demais estão em municípios de SP e do RS, com 11 a 19 unidades cada.
- **Conclusão:** o registro de gerentes é esparso fora do Rio e não sustenta a réplica nacional. São Paulo, por exemplo, tem 458 registros e nenhuma troca estrita.

## Rota 2: CNPJ do empregador (tbCargaHorariaSus), só o universo num mês (2026-10)
- **Recorte:** vínculos de médico de família (CBO 225142) e enfermeiro da ESF (CBO 223565). São 151.857 vínculos em 42.182 unidades.
- **Terceiro:** CNPJ do empregador preenchido e com raiz diferente da mantenedora da unidade. O Ministério da Saúde (raiz 00394544, provimento federal) foi excluído.
  - **36.368 vínculos (24%)** são de terceiro;
  - **9.847 unidades em 2.103 municípios** têm pelo menos 50% dos vínculos de ESF com terceiro, distribuídos entre 1.558 entidades empregadoras distintas;
  - **Municípios com mais unidades:** São Paulo (356), Rio (241), Porto Alegre (117), Manaus (100), Salvador (85) e Fortaleza (75), entre outros.
  - **Rio:** 72,5% dos vínculos de ESF são de terceiro. Aparecem as raízes da SPDM (61699567), da Viva Rio (00343941) e outras.
- **Implicação:**
  - a gestão da ESF por entidade terceira (OS, fundação, empresa ou cooperativa) é nacional;
  - essa rota detecta a troca pelo próprio vínculo do profissional, que é o mecanismo da tese;
  - **custo:** cerca de 152 MB por mês (de 2 a 3 minutos de download e filtragem por mês).
- **Ainda não validada contra as trocas do Rio.** Precisa de um portão próprio (Portão 2), com critério registrado antes.
