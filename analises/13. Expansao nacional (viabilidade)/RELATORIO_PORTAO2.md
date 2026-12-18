# Portão 2: rota do CNPJ do empregador (resultado)

- **Pré-registro:** `02_PRE_REGISTRO_PORTAO2_EMPREGADOR.md` (07:11 UTC de 22/11/2026, md5 485276c7…).
- **Scripts:** `02. Scripts/05_baixar_carga_esf.py` (download) e `06_portao2_rio.py` (portão).
- **Dados:** tbCargaHorariaSus de 2019-03 a 2022-10 (44 meses). Só vínculos de médico de família e enfermeiro da ESF do país inteiro, sem número de conselho. Ficam em `04. tbCargaHoraria ESF mensal` (64 MB, com cerca de 100 a 119 mil vínculos por mês).

## Critério: CUMPRIDO
- **Recall:** 20/20 (100%). Todas as trocas de 2019–2022 foram captadas, tanto OS → OS (12/12) quanto OS ↔ RioSaúde (8/8).
  - Proporção média de unidades da AP que mudam de empregador principal: 89%.
  - Erro de data: mediana de −1 mês. Como a comparação é entre t−2 e t+2, a mudança aparece entre m0−2 e m0+1.
- **Precisão:** 20/24 episódios = 83% (limiar de 70%).
- **Episódios que não correspondem a trocas documentadas:**
  - 1.0, mar./2020 (proporção de 0,50, no limite);
  - 2.1, jun. a set./2020;
  - 3.3, mar. a jun./2020: coincide com o convênio parcial da RioSaúde na AP 3.3, iniciado em 21/02/2020. É uma mudança real de empregador que não entrou na definição de troca;
  - 3.3, nov./2020 a fev./2021.

## Observações
- A troca 4.0/2020 (entrada do segundo gestor, com CEPP = CEP 28) aparece com 100% das unidades mudando de empregador principal. O empregador dos profissionais mudou mesmo sem troca da entidade gestora principal. [PENDENTE: conferir qual raiz passou a empregar.]
- A rota detecta a troca pelo próprio mecanismo da tese, a mudança de empregador do profissional, e funciona também para as passagens pela RioSaúde.

## Implicação
- A réplica nacional é viável com essa rota.
- Os 44 meses já baixados cobrem 2019–2022 para o país inteiro, sem novos downloads.
- **Próximo passo:** pré-registrar a réplica (Passo 1) fora do Rio, com o evento definido de forma independente do desfecho.
