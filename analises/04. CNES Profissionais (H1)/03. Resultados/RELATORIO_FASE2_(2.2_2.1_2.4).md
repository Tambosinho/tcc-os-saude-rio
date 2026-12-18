# Fase 2 - etapas 2.2, 2.1 e 2.4 (20/11/2026)

Preparacao: tabelas de apoio por ano (2010-2025) a partir dos arquivos ST e EP ja baixados em Downloads/TCC_dados_AP/raw
-> pasta 04 (st_rio_AAAA.csv.gz, ep_esf_rio_AAAA.csv.gz). Equipes eSF por ano identicas a esf_por_ap_cnes_2007_2025.csv.
CONTRATM/DT_PUBLM do ST vem vazios nas unidades com eSF: nao servem para datar trocas (etapa 3.2).

## 2.2 O codigo CNES muda nas trocas? NAO.
- Lista de trocas PROVISORIA (comum.py, a partir de contratos_gestao_aps_por_ap.md), 23 transicoes AP-ano.
- Nas transicoes com troca, 99,0% das unidades com eSF seguem com eSF no mesmo codigo (98,4% sem troca); 99,6% seguem no cadastro.
- Recadastramento (unidade sai e outra entra no mesmo CEP e AP): 4 casos em 16 anos, nenhum em ano de troca:
  5.1, 5.2, 5.3 em 2010->2011 e 3.1 em 2013->2014. Confirmados no PF: 70-84% dos profissionais da unidade antiga
  aparecem no codigo novo. Correspondencia em 04/cnes_recadastramentos.csv (tratar como a mesma unidade na Fase 4).
- O ID da EQUIPE nao e estavel: 0% de continuidade em 2019->2020 em todas as APs (reclassificacao nacional das equipes,
  tipo 70) e 36-69% nas APs com troca em 2018->2019. Por isso a analise usa a unidade, nao a equipe.

## 2.1 Unidade x ano -> AP
- 04/cnes_ap_ano.csv.gz: todas as unidades do municipio x ano, com AP do ano, AP_fixa, fonte, tem_esf, n de equipes.
- Unidades com eSF: 100% com AP (3.332 pelo DISTRSAN do ano, 7 por outro ano do mesmo CNES).
- 3 unidades com eSF tem 1-2 anos em AP diferente (0199338: 4.0 em 2020, 3.3 em 2021-25; 5598435: 1.0 em 2011, 3.2 em
  2012-25; 6028233: 2.2 em 2011-12, 1.0 em 2013-25) -> usar AP_fixa (a mais frequente nos anos com eSF).
- Vinculos com CBO de ESF: 96-99% estao em unidades com eSF (o resto fica fora pela regra D2-b); sem AP: <= 0,55%.
- Metade das unidades do cadastro (consultorios privados) nao tem AP; so afeta a medida "segue na AP" quando o profissional
  vai para o setor privado, que de todo modo conta como saida da ESF.

## 2.4 Profissionais da ESF por equipe (AP x ano)
- Regra 2010: medico 223116 e enfermeiro 2235C1 (codigos antigos que dominam as unidades com eSF em 2010 e que os mesmos
  profissionais trocam por 225142/223565 em 2011). Resultado em 2010: 1,02 medico e 1,10 enfermeiro (FTE) por equipe.
- Municipio, medicos FTE por equipe: 1,02-1,37; enfermeiros: 1,10-1,46.
- O excesso de medicos vem do grupo de vinculo 05 (VINCULAC 05xx), concentrado nas APs 1.0, 2.1, 2.2 e 3.1
  (ate 49% dos medicos ESF da AP 2.1 em 2019). Sem esse grupo, a razao cai para ~1,0-1,2 em quase todas as AP-anos
  (municipio: 1,07 em 2019; 1,12 em 2023). Pela ficha de cadastro do CNES (tipos de vinculo 01 empregaticio, 02 autonomo, 03 cooperativa,
  04 outros, 05 residencia, 06 estagio, 07 bolsa, 08 intermediado, 09 informal), o grupo 05 e RESIDENCIA: residentes de medicina
  de familia e comunidade. O grupo 08 (intermediado) e o vinculo da maioria dos medicos ESF.
- Razao < 0,8 (medicos) em 2020-2022 nas APs 3.2, 3.3, 5.1, 5.2, 5.3 (0,62-0,82): equipes cadastradas com menos medico
  que o esperado no periodo RioSaude/pandemia/troca. Achado substantivo para a H1, nao erro de dado.

## Decisoes pendentes para a Fase 4
1. Profissionais com vinculo 05 (provaveis residentes): excluir da medida principal? Residencia tem saida programada
   (2 anos) e inflaria a "rotatividade" justamente nas APs 1.0, 2.1, 2.2, 3.1.
2. Trocas: a lista provisoria deve ser substituida pela tabela da etapa 3.1.

## Consolidacao da Fase 2 (20/11, depois da decisao sobre residentes)
Decisao do Joao: residentes (vinculo 05) FORA da medida principal; com residentes = teste de robustez. Vale para medicos e
enfermeiros (residencia multiprofissional: 7-12% dos enfermeiros ESF a partir de 2016).

- Regras centralizadas em comum.py (profissionais_esf): D2-b, CBO de 2010, AP_fixa, unificacao dos 4 recadastramentos,
  tipo de vinculo, marca de residente, deduplicacao (se a pessoa tem dois vinculos na mesma unidade, fica o nao residente).
- Base unica para a Fase 4: 04/profissionais_esf_ano.csv.gz (pessoa x unidade x ano, 2010-2025, SEM nome e SEM CNS;
  pessoa = CPF codificado). Medicos: 283 (2010) a 1.965 (2025); enfermeiros: 307 a 1.589. Residentes: 0 (2010-11) a 407 medicos (2025).
- 2.3 formalizada: 03/2.3_unidades_e_equipes_esf_ap_ano.csv (unidades com eSF e equipes por AP e ano).
- 2.4 refeita com a medida principal: medicos FTE por equipe no municipio 0,81-1,13 (com residentes 1,02-1,37);
  enfermeiros 1,01-1,34. AP-anos fora de 0,8-1,3 caem de 75 para 30 em 160, em tres blocos interpretaveis:
  a) 2011-2013 (expansao): profissionais cadastrados antes de a equipe ser ativada;
  b) 2018-2019, enfermeiros (ate 2,10 na AP 5.1 em 2019): equipes desativadas no corte, mas enfermeiros ainda cadastrados
     na unidade -> atencao na etapa 4.4 (saidas atrasadas podem aparecer no ano seguinte);
  c) 2020-2021, medicos abaixo de 0,8 nas APs 3.2, 3.3, 5.1, 5.2, 5.3 (deficit real de medicos).
- Tipo de vinculo muda ao longo do tempo: empregaticio (2010-12), autonomo (2013-14), intermediado (2015+). Em 2020 aparecem
  582 vinculos empregaticios e 237 autonomos (contra 11 e 0 em 2019): compativel com a contratacao direta pela RioSaude
  (empresa publica). Pode ajudar a datar/identificar as passagens a RioSaude (etapa 3.2).
- Vinculo 07 (bolsa) cresce para ~20% dos medicos ESF em 2023-2025 (provavel Programa Mais Medicos); fica na medida principal.
