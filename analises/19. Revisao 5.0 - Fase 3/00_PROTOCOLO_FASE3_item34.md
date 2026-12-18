# Protocolo da Fase 3, item 3.4: valores de referência fora das trocas e inventário de dados

Descritivo. Serve para propor metas de transição ancoradas no que a rede já faz em meses normais, sem estimar efeitos novos.

## Parte A: valores de referência (2018-07 a 2026-09)
- Base: AP-mês a mais de 12 meses de qualquer troca (f1_comum.eventos), de R1 (3.3/2020-03) e de prorrogação (lista PRall do script 10 da Fase 2).
- R1. y1 mensal (saída da AP, % de médicos e enfermeiros da ESF): média, mediana, P75, P90.
- R2. Saída trimestral: soma de y1 em três meses seguidos, todos na base (janelas deslizantes). Comparada à soma de y1 em k 0 a +2 de cada troca e de cada prorrogação (2023–2026).
- R3. y2 mensal (saída da ESF do município): mesmas estatísticas.
- R4. z1 mensal (% de equipes que perdem o médico): mesmas estatísticas, e soma trimestral comparada a k 0 a +2.
- R5. Situação em k+3 nas janelas-base do item 2.3 (mesma unidade, outra unidade, fora da ESF do município).
- Regra de leitura: o P90 da base é o limite superior do "normal"; troca acima dele é registrada como "fora do normal". Nenhum teste.

## Parte B: inventário
Quadro das fontes que o Município já recebe ou publica (CNES, CODESP, OSINFO, indicadores dos contratos, RAIS, e-Gestor) contra o mínimo necessário para acompanhar uma troca: quem estava em k−1 e onde está em k+1 a k+3; motivo do desligamento; folha e rescisões do mês da troca; vaga de médico por equipe. Cada célula cita o item da Fase 2 ou 3 que a sustenta.

## Saídas
F3_34_referencias.csv, F3_34_trimestres.csv, F3_34_inventario.csv; F3_34a (saída trimestral: base, prorrogações e trocas).
