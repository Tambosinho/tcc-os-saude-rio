# PROTOCOLO PRÉ-REGISTRADO — ORDEM DA TRANSIÇÃO: TESTE FORA DA AMOSTRA (3.2/2021 E 1.0/2022) E CORROBORAÇÃO PELOS RELATÓRIOS CODESP

Registrado antes de calcular a absorção (CNES) e o mês da rescisão (OSINFO) dessas duas trocas, e antes de abrir qualquer relatório CODESP de 2021 a 2022. A única exceção é o relatório da CAP 3.3 de jul/2021, aberto como exemplo.

## 0 O que já foi visto
- O excesso de saída das duas trocas: 3.2/2021 com +10,4 pp/mês, perda alta; 1.0/2022 com −1,0 pp/mês, sem perda.
- No OSINFO, o valor total das rescisões na janela m0±2: SPDM 025/2015, R$ 16,8 milhões; IDEIAS 025/2019, R$ 9,2 milhões. A distribuição por mês **não** foi vista.
- O resultado exploratório: 11 trocas, Spearman de −0,66 (00_METODO_ORDEM_DA_TRANSICAO.md).
- A lista de arquivos CODESP, só pelos nomes:
  - não há relatórios da RioSaúde;
  - falta o relatório do mês da troca em várias AP, como 3.2 em set/2021 e 1.0 em jun/2022.

## 1 Medida (igual à do método exploratório, com uma adaptação declarada)
- **A:** primeiro k ≥ −1 em que menos de 50% dos médicos e enfermeiros ESF presentes em s−1, e ainda na AP, estão com o empregador antigo (raiz modal em s−1; tbCargaHoraria).
- **Rk (adaptação):** a SPDM e a IDEIAS lançam rescisões agregadas no OSINFO, então Rk é o mês de competência com o **maior valor pago** em "Rescisão de Contrato de Trabalho" no contrato que sai, entre k = −3 e k = +6.
- **Contratos:** 3.2/2021 = spdm 025/2015 (m0 = set/2021); 1.0/2022 = ideias 025/2019 (m0 = jun/2022).
- **L = Rk − A.**

## 2 Previsões (P-ORD)
- **P1 (3.2/2021, troca com perda):** L ≤ 0. A rescisão vem junto com a absorção ou antes dela.
- **P2 (1.0/2022, troca sem perda):** L ≥ 1. A rescisão vem depois da absorção. Versão estrita, reportada à parte: L ≥ 2.
- **Veredito:**
  - "a ordem prevê a perda fora da amostra" se P1 e P2 se confirmarem;
  - "parcial" se só uma se confirmar;
  - "não suportada" se nenhuma se confirmar.

## 3 Corroboração pelos relatórios CODESP (descritiva, sem regra)
Para as trocas de 2021 e 2022 com relatório disponível, extraem-se três medidas:
- **a) Nova OS:** número de pessoas na folha normal (QTT da rubrica SALARIO) por competência, nos três primeiros relatórios.
- **b) OS que sai:** quantidade na folha rescisória (maior QTT entre as rubricas da "FOLHA ... RESCISÃO") por relatório, nos últimos três relatórios antes da troca.
- **c) Leitura de ordem:**
  - "rescisão antes" se a OS que sai processou rescisões em massa (≥ 50% do seu quadro) em relatório anterior à competência em que a nova OS já tem pelo menos 50% do quadro;
  - "absorção antes" no caso contrário;
  - "indeterminado" se faltarem os meses-chave.

Fontes: PDFs da Controladoria (CODESP), baixados com curl e convertidos com pdftotext. Só são gravados agregados.

## 4 Limitações
- São duas previsões; não há poder estatístico.
- A data de competência contábil não é a data do desligamento.
- O OSINFO é agregado para a SPDM e a IDEIAS, por isso se usa o pico de valor.
- Os relatórios CODESP têm lacunas exatamente nos meses de troca.
