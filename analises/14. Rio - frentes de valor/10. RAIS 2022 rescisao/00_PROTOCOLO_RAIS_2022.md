# PROTOCOLO PRÉ-REGISTRADO — DEMISSÕES SEM JUSTA CAUSA NAS TROCAS DE 2022 (RAIS)

Registrado antes de qualquer contagem mensal de desligamentos da RAIS 2022.

## 0 O que já foi visto
- **Da RAIS 2022 (vínculos ativos em 31/12):** só estoques por CBO, natureza jurídica e agrupamento (natureza, CNAE, bairro, tamanho). Médicos e enfermeiros com CBO da ESF em OS: 1.779. No CNES de dezembro de 2022 eram 2.664, o que dá cobertura de 67%. O campo de bairro de 2022 vem vazio (9997).
- **Não foram vistos** desligamentos de 2022 por mês nem por motivo.
- **Fora desta fonte:**
  - RAIS 2021, por mês e motivo (exploratório da pasta 14/08);
  - no OSINFO, a Gnosis (4.0/2022) rescindiu 1.079 pessoas na janela; a IDEIAS (1.0/2022) lança a rescisão de forma agregada e ficou sem medida.

## 1 Pergunta
Nas duas trocas de 2022, a OS que sai demite sem justa causa os médicos e enfermeiros da ESF? Essa é a marca da rescisão coletiva. As trocas são:
- 4.0/2022 (m0 = mai/2022), saída da Gnosis;
- 1.0/2022 (m0 = jun/2022), saída da IDEIAS/IGEDES.

## 2 Dados
- **Fonte:** RAIS Vínculos pública 2022 (PDET/MTE; RAIS_VINC_PUB_MG_ES_RJ.7z, baixado em 23/11/2026), filtrada para o município 330455 (00_filtra_rais.py).
- **Universo principal:** natureza jurídica 3999 ou 3069 (OS e fundações privadas); CBO 225142 (médico ESF) e 223565 (enfermeiro ESF).
- **Desfecho:** número de desligamentos por mês com motivo 11, rescisão sem justa causa por iniciativa do empregador.
- **Janela:** abr a jul/2022, o que cobre m0−1 a m0+1 das duas trocas.
- **Base:** jan a mar e ago a dez/2022 (8 meses).

## 3 Regra principal (R-RAIS)
"Rescisão coletiva nas trocas de 2022" é **suportada** se as três condições forem cumpridas:
1. a média mensal de motivo 11 na janela for ≥ 5 × a média mensal da base;
2. o total de motivo 11 na janela for ≥ 115. Esse limiar vem do estoque de médicos e enfermeiros nas unidades que trocaram de empregador (209 na 4.0 e 134 na 1.0, soma 343), multiplicado pela cobertura de CBO de 0,67 e pela metade;
3. o teste de Poisson unilateral do total da janela contra a taxa da base × 4 meses der p < 0,01.

Se só parte das condições for cumprida, o resultado é "parcial".

## 4 Medidas secundárias (descritivas, com a mesma janela e a mesma base)
- **S1:** pedidos de demissão (motivo 21) na janela contra a base. Se o mecanismo for rescisão, e não saída voluntária, os pedidos não devem subir na mesma proporção.
- **S2:** mês a mês de motivo 11 e motivo 21.
- **S3:** tempo de emprego (mediana, em meses) dos demitidos sem justa causa na janela.
- **S4:** universo ampliado, com técnico de enfermagem ESF (322245) e ACS (515105).
- **S5:** CBO genéricas (225125 e 223505), só com CNAE 8630599, com motivo 11 na janela contra a base.

## 5 Limitações declaradas
1. A RAIS pública não identifica o empregador nem a unidade. A medida é municipal, e uma coincidência com outros eventos de 2022 não está descartada.
2. A cobertura por CBO da ESF é incompleta (67%).
3. Só há duas trocas.
4. O resultado do OSINFO para a 4.0/2022 já era conhecido.
