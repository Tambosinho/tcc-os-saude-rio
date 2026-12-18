# Etapa 3.1 - Tabela das 23 trocas de gestor (20/11/2026)

## Arquivos
- 3.1_trocas_gestor.csv: 23 trocas (AP, ano, gestor que sai/entra, tipo, contrato de entrada, data de inicio, precisao, fonte, observacao).
  Mesma lista de testes.py (Parte 2); comum.py le daqui.
- 3.1_casos_nao_incluidos.csv: eventos que hoje NAO contam como troca e por que (inclui as passagens a RioSaude de 2020 nas APs 2.1, 3.1 e 3.3).
- paginas_extraidas/: paginas iniciais e finais dos contratos (recortes dos PDFs de 02. Documentos Claude/01. Contratos OS).
- ocr_contratos/: texto OCR (tesseract, portugues) dessas paginas, usado para achar as datas.

## Datas
- 20 das 23 trocas com data ao dia (assinatura ou inicio de vigencia).
- [PENDENTE] 3 sem mes: 1.0 2013 (SPDM, CG 021/2013), 4.0 2011 (IABAS, CG 004/2011) e 5.1/5.2 2020 (RioSaude, contratos 062 e 061/2019).
  Para a analise de dezembros (D1-a), o ano basta. O mes so importa se formos para a D1-b.
- Todas as trocas caem dentro do ano listado; a transicao dez/(ano-1) -> dez/(ano) captura cada uma.
  Atencao: 1.0 em 2019 (01/11/2019) e as passagens a RioSaude em 5.1 e 5.2 (provavel fim de dez/2019) ficam muito perto do
  corte de dezembro.

## Achado para decisao: passagens a RioSaude em 2020 nas APs 2.1, 3.1 e 3.3
Os contratos da Viva Rio nas tres APs (CG 019/2014, 030/2014 e 146/2014) foram resilidos com efeitos a partir de 20/02/2020,
com aviso previo aos profissionais a partir de 21/01/2020. Em dez/2020 o vinculo dos medicos e enfermeiros da ESF muda:
2.1 = 100% empregaticio, 3.1 = 88%, 3.3 = 25% (contra ~0% em 2019 e 2021). Empregaticio e o vinculo esperado da RioSaude (empresa publica, CLT).
Hoje (decisao de 19/11) 2020 nessas APs segue classificado pela OS. Os dados indicam que 2.1 e 3.1 foram geridas pela RioSaude em 2020.
Se isso for aceito, entram 2 ou 3 trocas novas em 2020 (Viva Rio -> RioSaude) e as de 2021 passam a ser RioSaude -> OS.

## Outro sinal: o tipo de vinculo identifica o gestor
dez/2020: 5.3 (CEPP) com 97% de vinculos autonomos; 2.1 e 3.1 empregaticios (RioSaude); demais intermediados.
Nas APs 5.1 e 5.2 (RioSaude em 2020 pela despesa) os vinculos seguem intermediados (87-90%) - padrao diferente das APs 2.1/3.1.

## Como o OCR foi feito
Os recortes de paginas foram lidos com tesseract em portugues no ambiente do Claude (mais rapido). O script 01. Scripts/09_ocr_contratos.sh faz o mesmo no computador, em ingles (mais lento); gerou os textos de AP1.0 CG 008/2011 e 021/2013.

## Atualizacao de 20/11/2026 (decisao do Joao)
2020 nas APs 2.1 e 3.1 passa a contar como gestao da RioSaude. Entram 2 trocas (ids 24 e 25: Viva Rio -> RioSaude, efeitos em 20/02/2020)
e as trocas de 2021 nessas APs passam a ser RioSaude -> OS. Total: 25 trocas (10 em 2019-2020, 8 em 2021).
A AP 3.3 continua pela OS em 2020 (so 25% de vinculos empregaticios). Versao anterior: 3.1_trocas_gestor_v1 (23 trocas, ...).csv.
Parte 2 (testes.py, painel_full.csv) atualizada; versoes anteriores com sufixo "v3 (antes da RioSaude 2.1 e 3.1)".

## Datas pendentes resolvidas (20/11/2026) - 25 de 25 trocas com data ao dia
- 1.0, 2013 (SPDM, CG 021/2013): vigencia a partir de 01/11/2013 (demonstracoes contabeis da SPDM AP 1.0 de 2017 no D.O. Rio).
- 4.0, 2011 (IABAS, CG 004/2011): assinado em 31/01/2011 (denuncia do MPRJ contra a IABAS, p. 30).
- 5.1 e 5.2, 2020 (RioSaude, convenios 062/2019 e 061/2019): vigencia de 29/12/2019 a 27/12/2021 (Controladoria, relatorio de
  monitoramento da RioSaude de jun/2022). Comecam no dia seguinte ao fim do IPCEP. O ano da troca segue 2020 no painel, mas a
  fotografia de dez/2019 do CNES ja fica no limite da troca.
- 2.1 e 3.1, 2020 (RioSaude, convenios 013/2020 e 017/2020): vigencia de 21/02/2020 a 20/02/2022 (mesma fonte), um dia depois
  dos efeitos da resilicao dos contratos da Viva Rio. Na AP 3.3, o convenio 016/2020 tem a mesma vigencia.
- Os documentos estao em fontes/.

# Etapas 3.2 e 3.3 (20/11/2026)

## 3.2 O CNES registra as trocas? So quando muda a forma de contratacao
Como o CNPJ da mantenedora e da SMS, usou-se a composicao do tipo de vinculo (VINCULAC) dos medicos e enfermeiros da ESF
(sem residentes) por AP, comparando dez/(t-1) e dez/t (distancia de variacao total, 0 a 1). Script: 01. Scripts/10_assinatura_vinculo_trocas.py.
Resultado: 3.2_assinatura_vinculo_por_transicao.csv.
- Mudancas gerais do CNES em 2013 (para autonomo, 0201) e 2015 (para intermediado, 0804) atingem todas as APs, com ou sem troca:
  sao recodificacoes do cadastro, nao trocas.
- Trocas OS -> OS nao mudam o vinculo (todas intermediadas, 0804). O CNES nao confirma nem contradiz essas trocas; a data vem dos documentos.
- O vinculo muda quando entra um gestor com outra forma de contratacao: RioSaude nas APs 2.1 e 3.1 em 2020 (empregaticio, 0102),
  CEPP na AP 5.3 em 2020 (autonomo, 0209) e as voltas a OS em 2021 nas tres APs. Nas APs 5.1 e 5.2, a RioSaude manteve os vinculos intermediados.
- Conclusao: as datas da tabela 3.1 (documentais) sao a referencia; o CNES confirma 6 das 25 trocas e nao contradiz nenhuma.

## 3.3 Casos ambiguos e variantes para a Fase 5
Detalhes em 3.3_tratamento_casos_ambiguos.csv. Novas colunas em 3.1_trocas_gestor.csv: retorno_gestor_anterior, perto_do_corte_dez,
mudanca_de_vinculo_no_cnes, entra_em_R2_sem_troca_parcial, entra_em_R3_sem_2011. Funcao comum.trocas_variante():
- base: 25 trocas;
- R1: + AP 3.3 em 2020 (Viva Rio -> RioSaude parcial) = 26;
- R2: sem a troca parcial da AP 4.0 em 2020 (CEPP continua, Gnosis entra ao lado) = 24;
- R3: sem as trocas de 2011 (implantacao; PF de 2010 com CBO antigo) = 22.
Marcas para heterogeneidade: retornos de gestor anterior (3.1 2021, 5.3 2021, 1.0 2022) e trocas perto do corte de dezembro
(1.0 2019, 5.1 e 5.2 2020).
