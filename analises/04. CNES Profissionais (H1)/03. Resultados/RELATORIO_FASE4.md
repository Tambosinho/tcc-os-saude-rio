# Fase 4 - Painel e medidas de permanencia (20/11/2026)

## 4.1 Painel
04/painel_transicoes_esf.csv.gz: 37.521 vinculos medico/enfermeiro da ESF em dez/t (t = 2010-2024), 33.388 sem residentes,
com o destino em dez/t+1 e dez/t+2. Script 11_painel_transicoes.py (regras R1-R6 no cabecalho).

## 4.2 Regras de contagem
R1 pessoa = CPF codificado; unidade = CNES unificado; categoria em separado. R2 pessoa em duas unidades conta em cada uma.
R3 mudanca de CBO na mesma unidade = permanencia (<1% dos casos; quase todos viram gerente, CBO 131210).
R4 residentes fora do denominador na medida principal. R5 saida e volta conta como saida (volta_t2 < 2% em todos os anos).
R6 unidade que perde as eSF: profissionais contam como saida (<= 2,2% fora de 2010).

## 4.3 Medidas (03/4.3_permanencia_ap_transicao.csv)
Por AP x transicao x categoria (medico, enfermeiro, ambos) x variante (principal, com residentes): perm_unidade (principal),
perm_AP, perm_ESF_Rio, saiu_do_cadastro_Rio, entrada_unidade, rotatividade, marcas de troca (base, R1, R2, R3).
- Municipio (sem residentes, ambos): permanencia na unidade de 50% a 66% ao ano; minimos em 2018->2019, 2019->2020 e 2020->2021.
- Medicos permanecem menos que enfermeiros (40-62% contra 55-76%).
- Descritivo, sem controles: transicoes com troca tem permanencia de 50,4% contra 62,2% sem troca (medicos 44,6 x 54,7;
  enfermeiros 56,4 x 70,6). Com residentes, praticamente igual (50,2 x 61,0). As trocas se concentram em 2019-2021,
  anos de crise para todas as APs: a comparacao com efeitos fixos de ano fica para a Fase 5.

## 4.4 Sinais de artefato (03/4.4_sinais_de_artefato.csv) - 45 de 150 AP-transicoes com algum sinal
a) amostra pequena (< 30 vinculos): 4, todas em 2010->2011/2011->2012 (APs 2.2, 3.2, 4.0) -> excluir ou ponderar na Fase 5.
b) saida e volta (> 5%): nenhuma -> lacunas de registro nao sao problema.
c) corte de estoque (vinculos caem >= 15%): 8. As trocas de 2019 nas APs 4.0, 5.1 e 5.2 coincidem com cortes de 24% a 37%;
   parte das saidas e forcada pelo corte (ex.: 5.1 2019: permanencia 34%, maxima possivel so com o corte 63%).
   -> controlar a variacao do estoque na Fase 5.
d) realocacao dentro da AP (perm_AP - perm_unidade > 12 p.p.): 20, sobretudo na expansao (2011, 2016) e nas APs 5.1 e 5.2
   em 2020-2022 (reorganizacao de equipes entre unidades). -> usar perm_AP como medida complementar.
e) enfermeiros sem equipe (>= 1,35 por equipe em t): 19, na expansao (2011-2013) e no corte (2018-2019); nas APs 5.1 e 5.2
   em dez/2019 (2,10 e 1,64 por equipe), as saidas de 2020 podem ser limpeza atrasada do cadastro, nao efeito da troca.

## 4.5 Figura
06. Figuras (H1)/Figura H1-1 - permanencia na unidade por AP.png (script 14). Quedas visiveis nas trocas de 2019
(4.0, 5.1, 5.2), 2020-2021 (2.1, 3.1, 5.3) e 2021 (3.2); ha tambem quedas sem troca (2.2 em 2019, 3.3 em 2020).

## Recomendacoes para a Fase 5
1. Efeitos fixos de AP e de ano (absorvem a crise comum de 2019-2021).
2. Controle da variacao do estoque de vinculos (corte de equipes).
3. Excluir transicoes com menos de 30 vinculos (ou ponderar pelo tamanho).
4. Robustez: perm_AP; com residentes; variantes de troca R1, R2, R3; sem as APs 5.1 e 5.2 em 2020.
