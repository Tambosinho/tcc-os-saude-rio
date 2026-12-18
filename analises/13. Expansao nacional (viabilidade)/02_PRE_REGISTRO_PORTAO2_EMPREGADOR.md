# Pré-registro: Portão 2, a rota do CNPJ do empregador capta as trocas do Rio?

Data: 22/11/2026 (UTC). Registrado antes de baixar e olhar qualquer mês de tbCargaHorariaSus anterior a 2026-10.

## O que já foi visto antes deste registro (declaração)
- O mês de 2026-10: 72,5% dos vínculos de ESF do Rio são com terceiro, com as raízes da SPDM, da Viva Rio e outras.
- Nenhum mês do período das trocas.

## Dados
- **Fonte:** tbCargaHorariaSus de BASE_DE_DADOS_CNES_AAAAMM.ZIP, de 2019-03 a 2022-10 (44 meses).
- **Recorte:** vínculos de CBO 225142 (médico de família) e 223565 (enfermeiro da ESF), no país inteiro.
- **Colunas guardadas:** CO_UNIDADE, CO_PROFISSIONAL_SUS, CO_CBO, IND_VINCULACAO, raiz do NU_CNPJ_DETALHAMENTO_VINCULO.
  - Sem número de conselho.
  - Os arquivos ficam na pasta do TCC e não vão para o texto.
- **Calendário de referência:** 3.1_trocas_gestor.csv, as 20 trocas de 2019–2022, com a mesma regra de m0 do Passo 0.
- **Unidades de ESF do Rio por AP:** cnes_ap_ano.csv.gz (tem_esf = True, AP_fixa, ano do mês t).

## Definições
- **Empregador do vínculo:** a raiz (8 dígitos) do CNPJ do empregador, quando preenchido e diferente de 00394544 (Ministério da Saúde). Caso contrário, "PROPRIO".
- **Empregador principal da unidade no mês t:** a moda do empregador entre os vínculos de ESF da unidade. Em caso de empate, vale a menor raiz em ordem lexicográfica.
- **Mudança na unidade em t:** o empregador principal em t+2 é diferente do de t−2.
  - O denominador inclui só as unidades com vínculos de ESF em t−2 e em t+2.
- **Troca captada:** para algum t em [m0−2, m0+2], pelo menos 50% das unidades de ESF da AP (no denominador) mudam.
- **Precisão:**
  - para cada AP e cada t de 2019-05 a 2022-08, o evento detectado é o mês em que pelo menos 50% das unidades da AP mudam;
  - meses consecutivos formam um episódio;
  - o episódio é verdadeiro se algum de seus meses estiver a até 2 meses de uma troca documentada da mesma AP, contando as 25;
  - precisão = episódios verdadeiros ÷ episódios.

## Critério do portão
- **Recall nas 20 trocas ≥ 70%** (pelo menos 14) **e precisão ≥ 70%**.
- Cumprido, a rota segue para o pré-registro da réplica nacional (Passo 1).
- Não cumprido, a expansão nacional é encerrada como inviável com dados públicos, e isso é relatado.

## Relatados, sem efeito no portão
- Recall por tipo de troca (OS → OS, OS ↔ RioSaúde).
- Erro de data: mediana do t de maior proporção de mudança menos m0.
- Proporção média de unidades que mudam nas trocas captadas.
