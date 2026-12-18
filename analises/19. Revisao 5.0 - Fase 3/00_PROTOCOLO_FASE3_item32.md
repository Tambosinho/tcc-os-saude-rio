# Protocolo da Fase 3, item 3.2: continuidade da informação nos contratos do Rio

Análise documental com regras fixadas antes da busca. Sem teste estatístico.

## Corpus
- Texto integral (OCR, 130 dpi) dos contratos de gestão de entrada de 2019 a 2022 (10/04. Textos OCR/ocr_contratos_2019_2022_130dpi.zip; 4.881 páginas). Os contratos de 2021 e 2022 são os vigentes, prorrogados.
- Termos de encerramento, resilição e rescisão (08/04. Textos OCR).

## Itens codificados por contrato
- I1. A gestora responde pela guarda e manutenção do prontuário.
- I2. O prontuário pertence à unidade ou ao Município, ou deve permanecer na unidade ao fim do contrato.
- I3. O prontuário eletrônico ou sistema assistencial é definido ou fornecido pela SMS.
- I4. O Município é dono dos dados ou os controla.
- I5. A gestora deve entregar dados, bases ou sistemas ao fim do contrato (à SMS ou à sucessora), com migração, backup ou acessos.
- I6 (termos de encerramento): o termo menciona prontuário, dados ou sistemas na passagem.

## Regra
- Busca por termos (prontu, prontuário eletrônico, sistema de informação, banco de dados, base de dados, dados, LGPD, propriedade, migra, backup, senha, acesso, transição, sucessora, término, encerramento, devolu) e leitura do trecho. Cada item vira "sim" com página e trecho, ou "não localizado" no OCR.
- OCR ilegível no trecho decisivo: conferir a imagem da página.

## Saídas
- F3_32_itens_por_contrato.csv (com página e trecho); F3_32a (matriz contrato × item).
