# Adendo ao 10: troca da fonte de dados para o CNES-PF por UF (antes de examinar qualquer dado)

Data: 22/11/2026 (UTC).

## Motivo
O FTP do DATASUS passou a aceitar só cerca de 2 conexões simultâneas. Baixar a tbCargaHorariaSus completa de 20 meses (cerca de 2,3 GB, mais 350 MB da tbDadosProfissionalSus) ficou inviável.

Foram baixadas 5 partes comprimidas do mês 2023-03. Elas não foram descomprimidas nem examinadas e serão descartadas.

## Nova fonte
Arquivos PF<UF><AAMM>.dbc (CNES-PF do DATASUS), que trazem uma linha por vínculo com CNES, CODUFMUN, CBO, CNS_PROF, CPF_PROF e NOMEPROF.
- **Pessoa:** CNS_PROF. Se estiver vazio, usa-se o CPF_PROF; se também estiver vazio, a linha é descartada.
- **Unidade:** CODUFMUN (6 dígitos) + CNES (7 dígitos), igual ao CO_UNIDADE do painel.
- **Recorte:** para cada m0 da lista do 10, baixam-se os meses m0−1 e m0 das UFs que têm pelo menos 3 unidades tratadas T→T com aquele m0. São 23 pares UF-mês (46 arquivos, cerca de 1 GB).
- **Lista de pares:**
  - 2019-06: CE;
  - 2019-11: SP;
  - 2019-12: SP;
  - 2020-01: CE e RS;
  - 2020-10: SP;
  - 2020-11: CE e RS;
  - 2022-08: CE, PE e BA;
  - 2023-02: CE e SP;
  - 2023-03: RS;
  - 2024-05: RJ;
  - 2024-07: CE, BA e SP;
  - 2024-09: MA e RN.
- **Unidades tratadas:** as T→T da amostra com aquele m0, dentro dessas UFs.
- **Controles:** as unidades do painel sem nenhum evento, na mesma UF e no mesmo mês.

## Medidas (substituem as do 10; definidas por pessoa, não por CO_PROFISSIONAL_SUS)
Base: o estoque de pessoas com CBO de ESF (225142 ou 223565) na unidade em t−1.
- **S1, saída da ESF da unidade:** a pessoa não está com CBO de ESF na unidade em t. É o análogo da medida do painel.
- **S2, saída real da unidade:** a pessoa não está na unidade em t com nenhuma CBO.
- **Artefato (a), recodificação:** S1 − S2, isto é, a pessoa continua na unidade com outra CBO.
- **Artefato (b), novo identificador:** como a pessoa é identificada pelo CNS, uma troca de CO_PROFISSIONAL_SUS não gera saída em S1. A verificação é feita pela comparação R-5.

## Critério principal (mesma estrutura do 10)
- **Excesso bruto** = S1 nas tratadas − S1 nos controles.
- **Excesso de artefato** = (S1 − S2) nas tratadas − (S1 − S2) nos controles.
- **Excesso corrigido** = excesso bruto − excesso de artefato.
- **CUMPRIDO** se as duas condições forem satisfeitas:
  - (i) o excesso de artefato é menor que 50% do excesso bruto;
  - (ii) o IC 95% do excesso corrigido, por bootstrap de municípios tratados com 2.000 reamostragens, fica acima de zero.

## Relatados
- **R-1:** Porto Alegre 2023-03.
- **R-2:** o resultado sem Porto Alegre.
- **R-3, indireto para "fantasmas":** entre as saídas reais (S2), a proporção que em t−1 já tinha outro vínculo, de qualquer CBO, em outro estabelecimento da mesma UF, nas tratadas contra os controles.
- **R-5, verificação da parte (b):** compara a taxa de saída do painel (por CO_PROFISSIONAL_SUS) com a S1 (por pessoa) nas mesmas unidades tratadas e no mesmo mês.
  - Se a taxa do painel superar a S1 em mais de 25% do excesso bruto, há indício de troca de identificador.
- **R-4, cobertura:** a proporção de linhas de ESF com CNS válido.

## Privacidade
NOMEPROF e o CPF não são lidos. O CNS só é usado em memória para o pareamento. Os resultados gravados são agregados.
