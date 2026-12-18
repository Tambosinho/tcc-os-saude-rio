# Classificação dos empregadores pela natureza jurídica (etapa 1, sem estimativas)

- **Pré-registro:** `06_PRE_REGISTRO_NATUREZA_EMPREGADOR.md` (12:40 UTC, md5 14d8cb7b…).
- **Script:** `19_natureza_juridica.py`.
- **Tabela:** `03. Resultados/NJ_natureza_raizes.csv` (raiz, CNPJ da matriz, razão social, código e natureza, UF, fonte, data da consulta). Consulta em 22/11/2026 pela BrasilAPI (dados da Receita Federal).

## Resultado da consulta
206 de 206 raízes classificadas.

| Grupo | Raízes | Principais naturezas |
|---|---|---|
| SFL (sem fins lucrativos) | 86 | 74 associações privadas, 6 fundações privadas, **5 com natureza "Organização Social (OS)" (código 3301)**, 1 serviço social autônomo |
| EMP (empresa) | 48 | 41 sociedades limitadas, 4 S.A. fechadas |
| PUB (público) | 47 | **23 municípios (código 1244)**, 7 fundos municipais de saúde, consórcios intermunicipais, autarquias e órgãos federais (por exemplo, Fundo Nacional de Saúde e SGTES) |
| COOP (cooperativa) | 25 | cooperativas de trabalho em saúde |

## Contagem de blocos por par (blocos de 3 unidades ou mais, fora do Rio)
- **Troca entre terceiros:**
  - SFL → SFL: **26 blocos (186 unidades)**;
  - os demais pares têm de 1 a 8 blocos cada.
- **Município → terceiro, por natureza de B:**
  - PUB: 178 blocos (718 unidades);
  - SFL: 114 (535);
  - EMP: 42 (224);
  - COOP: 27 (123).
- **Terceiro → município, por natureza de A:**
  - PUB: 192 (706);
  - SFL: 30 (173);
  - EMP: 19 (90);
  - COOP: 16 (73).

## Achado importante (antes das estimativas)
- **Grande parte das passagens entre município e terceiro não é terceirização.** O "terceiro" é um ente público: o próprio município, com o CNPJ preenchido no campo do empregador, um fundo municipal, um consórcio ou um órgão federal de provimento de médicos.
  - Isso vale para 178 de 361 blocos município → terceiro e para 192 de 257 blocos terceiro → município.
- **Implicação:**
  - a leitura anterior de P→T e T→P como "terceirização ou reestatização" precisa ser refeita por natureza (testes N3 e N4);
  - as mudanças entre PUB e o município podem ser só mudança de preenchimento no cadastro.
- **A troca entre terceiros SFL → SFL tem amostra suficiente (26 blocos) para o teste principal (N1).**
