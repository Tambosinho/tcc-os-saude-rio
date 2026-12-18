# VERIFICAÇÃO — HOUVE TROCAS DE OS NAS AP DE 2023 EM DIANTE? (23/11/2026)

Objetivo: encontrar trocas não vistas para um teste pré-registrado da pista "tamanho da folha da nova OS". Só foram usadas informações de identificação do empregador, nenhum desfecho.

## Fontes
1. **CNES (tbCargaHoraria; médicos e enfermeiros ESF):** empregador modal (raiz do CNPJ) por AP e por mês, de jul/2022 a dez/2024, último mês em cache.
2. **Relatórios CODESP:** nome da OS no nome do arquivo, por CAP e por mês, de set/2022 a ago/2026. Foram 3.058 links da página da Controladoria; só os nomes dos arquivos foram lidos.
3. **Cabeçalho de dois relatórios da AP 3.2** (jun/2025 e ago/2026), para checar o nome IGEDES.

## Resultado
- **CNES:** o empregador modal não muda em nenhuma das dez AP entre jul/2022 e dez/2024.

| AP | Empregador (raiz do CNPJ) | OS |
|---|---|---|
| 1.0, 3.3, 4.0, 5.3 | 61699567 | SPDM |
| 2.1, 5.1 | 10635117 | Gnosis |
| 2.2, 3.1, 5.2 | 00343941 | Viva Rio |
| 3.2 | 05696218 | IDEIAS/IGEDES |

- **CODESP:** cada CAP mantém a mesma OS de set/2022 a ago/2026. A única mudança de nome é na AP 3.2: IDEIAS até jun/2025 e IGEDES a partir de jul/2025.
- **AP 3.2:** os dois cabeçalhos trazem o **mesmo Contrato de Gestão 007/2021**. O nome passa de "Instituto de Desenvolvimento Institucional e Ação Social – IDEIAS" para "Instituto de Gestão e Desenvolvimento – IGEDES". Isso indica troca de denominação da mesma parceira, sem novo contrato. A raiz do CNPJ 05696218 é a mesma na CNES desde 2021.
  - [PENDENTE: confirmar na Receita Federal que o CNPJ 05696218 não mudou em jul/2025; a CNES em cache termina em dez/2024.]

## Conclusão
- Não houve troca de OS nas AP da ESF do Rio entre set/2022 e ago/2026, último relatório publicado.
- Não há trocas não vistas no Rio para um teste pré-registrado, por isso **nenhum protocolo foi registrado**.
- A pista do tamanho da folha continua exploratória (n = 5).
