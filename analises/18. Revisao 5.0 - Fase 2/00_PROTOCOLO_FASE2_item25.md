# Protocolo da Fase 2, item 2.5: RAIS 2023–2025 (exploratório, com uma regra registrada)

Registrado antes de baixar os arquivos de 2023, 2024 e 2025.

## Dados
RAIS Vínculos pública (PDET/MTE), arquivos MG_ES_RJ de 2023, 2024 e 2025. Mesmo filtro do item 14/08 (00_filtra_rais.py): município 330455 e CBO da ESF e correlatos. A RAIS pública não identifica o empregador nem a unidade; as OS são aproximadas pela natureza jurídica 3999 e 3069, como no teste RAIS 2022.

## Medidas
- **D11:** desligamentos por dispensa sem justa causa (motivo 11), por mês, entre médicos (225142) e enfermeiros (223565) em OS.
- **D21:** pedidos de demissão (motivo 21), mesmo universo.
- **T30:** transferências (motivos 30 e 31), mesmo universo e também com técnicos e ACS.
- Para comparação, os mesmos números de 2019 a 2022, já filtrados.

## Regra registrada
- **R2.5:** "as prorrogações de 2023–2025 não produzem demissão em massa" se, em cada ano, nenhum mês tiver D11 ao mesmo tempo maior ou igual a 5 vezes a média dos outros 11 meses e maior ou igual a 30.
- Meses de prorrogação (do item 2.1): 2023: mar, abr, mai, jul, ago, set; 2024: mai, jun; 2025: mar, abr, mai, jul, ago, set.

## Descritivo
- Série mensal de D11 e D21 de 2019 a 2025, marcando meses de troca (2019–2022) e de prorrogação (2023–2025).
- T30 por ano: se as transições usam transferência entre empregadores (motivos 30/31) em vez de dispensa.
- A série por entidade, com o bairro da sede como aproximação, não é feita: a RAIS pública localiza o vínculo no endereço da sede, o que não permite atribuir ao contrato (achado do levantamento da Fase 2).
