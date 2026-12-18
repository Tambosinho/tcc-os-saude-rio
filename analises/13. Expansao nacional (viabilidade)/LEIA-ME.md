# Viabilidade da expansão nacional (checagem de 22/11/2026, sem análise de resultado)

## Fonte
DATASUS, FTP `ftp.datasus.gov.br/cnes/`, arquivo `BASE_DE_DADOS_CNES_AAAAMM.ZIP`, disponível de 2017-01 a 2026-10, com 330 a 750 MB por mês.

## Tabelas relevantes (Dicionário de Dados CNES, versão de jan./2026)
- **rlAdmGerenciaCnes:** liga o estabelecimento ao CNPJ do gerente ou administrador (terceiro), com DT_VIGENCIA_INICIAL e DT_VIGENCIA_FINAL. Cerca de 100 KB por mês.
  - O snapshot de 2026-10 tem 5.874 registros, 3.444 estabelecimentos, 979 CNPJs, 646 municípios e 751 estabelecimentos com mais de um gerente ao longo do tempo.
  - Por ano de início, os registros se concentram em 2019 ou depois.
  - Rio: 743 registros em 402 estabelecimentos.
- **tbCargaHorariaSus:** cada vínculo profissional–estabelecimento–CBO tem NU_CNPJ_DETALHAMENTO_VINCULO (CNPJ do empregador) e CO_PROFISSIONAL_SUS (código interno estável).
  - Cerca de 152 MB comprimidos por mês.
  - Numa amostra parcial, o CNPJ está preenchido em 100% dos vínculos com IND_VINCULACAO 0806, 0804, 0802 e 0209; em 80% dos 0805; e quase nunca nos 0101 e 0103.
- `getmember.py` extrai um único arquivo de dentro do ZIP remoto por download parcial, sem baixar o ZIP inteiro.

## O que ainda não foi feito
Nenhum cruzamento com datas de troca nem com saídas. A validação contra as 25 trocas documentadas do Rio depende de critérios pré-registrados.
