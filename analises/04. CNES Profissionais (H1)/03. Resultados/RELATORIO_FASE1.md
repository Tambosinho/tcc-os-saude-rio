# Fase 1 - CNES-PF do Rio, dezembros 2010-2025 (20/11/2026)

## 1.1 Inventario
16 dezembros disponiveis, todos em arquivo unico (sem partes). 2010-2015 foram republicados pelo DATASUS entre 2014 e 2019.

## 1.2 Extracao
16 arquivos pf_rio_AAAA12.csv.gz; de 109.931 vinculos (2010) a 260.413 (2025). Contagens de 2015, 2018-2021 e 2024 identicas ao teste anterior.

## 1.3 Qualidade
- Competencia correta em todos os arquivos; nome preenchido em 100%.
- CNS valido: 84-87% em 2010-2012 (CNS em branco), >=99,85% de 2013 em diante.
- CPF_PROF codificado e sempre preenchido; 1 para 1 com o CNS de 2013 em diante. Em 2010-2012 identifica mais pessoas que o CNS.
  -> Chave de pessoa recomendada: CPF_PROF codificado (CNS como conferencia).
- Duplicatas CNS+CNES+CBO: 2010-2012 sao quase todas de CNS em branco; depois, mesma pessoa na mesma unidade com dois tipos de vinculo. -> deduplicar por pessoa+unidade+CBO.
- Mudanca de codificacao de CBO em 2011: em 2010 nao existem 225142/223565; os medicos que viram 225142 em 2011 tinham 223116, 223115, 223149 em 2010, e os enfermeiros 2235C1, 223505, 2235C2. -> 2010 so pode ser classificado como ESF pela equipe/unidade (D2-b), nao pelo CBO.
- CORRECAO: 2231F9 NAO e medico da ESF; esta em hospitais (TP_UNID 05/07). Descartado.
- Medicos da ESF por equipe (contagem): 1,1-1,6. Parte vem de medicos de 20h (15-36% dos medicos ESF): em equivalente 40h, 1,04 (2011) a 1,36 (2019). Ainda acima de 1 a partir de 2019 - verificar na Fase 2 (residentes/preceptores, equipes de outros tipos).
- Enfermeiros da ESF por equipe: 1,16-1,49.
- DISTRSAN (para a AP): 57-95% no total, porque o cadastro inclui milhares de consultorios privados; nas unidades com medico ESF em 2024, so 1,1% vazio.
- Unidades no cadastro caem de 11.602 (2019) para 6.737 (2020): limpeza de cadastro privado; unidades com medico ESF seguem estaveis (232 -> 244).

## Leva para a Fase 2
1. Chave de pessoa = CPF_PROF codificado; deduplicar pessoa+unidade+CBO.
2. ESF por unidade com eSF ativa (CNES-EP), obrigatorio em 2010 e recomendado em todos os anos.
3. Investigar razao medico/equipe > 1 apos 2019.
