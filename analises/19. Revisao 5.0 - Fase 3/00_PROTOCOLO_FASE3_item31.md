# Protocolo da Fase 3, item 3.1: antecedência e modalidade das trocas

Registrado antes de cruzar qualquer medida de antecedência com desfechos. Tudo neste item é descritivo ou exploratório: são 20 trocas, sem poder para inferência confirmatória.

## Pergunta
Nas 20 trocas de jul/2019 a jun/2022 (f1_comum.eventos()), uma antecedência maior entre a definição pública da entidade que entra e o início da operação se associa a menor perda para as equipes? E a modalidade documental da troca (regra_principal da codificação D3, fechada em 20/11/2026)?

## Medida A: antecedência em dias
A = data de início do instrumento de entrada (trocas().data_inicio) menos a data do ato público que define a entidade entrante. Ordem de preferência para o ato:
- a1. Convocação pública: data do despacho ou resolução de homologação citada na p. 1 do contrato de gestão de entrada.
- a2. Convênio com a RioSaúde após resilição: data a partir da qual o termo de resilição manda iniciar o aviso prévio ou, na falta, a data de assinatura do termo.
- a3. Contrato emergencial ou de 180 dias: data do ato de dispensa ou de assinatura, se for distinta do início e estiver nas páginas lidas.
- Sem ato datado nas páginas já extraídas (07. Transicoes/03. Textos OCR, conferindo a imagem se o OCR estiver ilegível): **indeterminado**, sem imputação.

Declaração: na checagem de viabilidade (busca textual por "homolog" nos OCR, 24/11/2026), vi datas de homologação de parte dos contratos. Nenhuma foi cruzada com desfecho.

## Desfechos por troca
- O1. Excesso de saída (y1) nos meses k 0 a +2 sobre a base da AP, em p.p./mês (PF_perfil_20_trocas.csv, coluna excesso). **Já conhecido desde 22/11/2026: não é cego.**
- O2. Excesso de z1 (percentual de equipes que perdem o médico no mês) nos meses k 0 a +2 sobre a média da AP nos meses a mais de 12 meses de qualquer troca, de R1 (3.3/2020-03) e de prorrogação (lista PRall do script 10). Se a AP tiver menos de 6 meses de base, usa-se a base conjunta de todas as APs. Fonte: painel_equipes_ap_mes.csv.
- O3. Proporção das perdas de médico na AP em k 0 a +2 que ficaram 3 meses ou mais sem reposição (vacancia_medica_perdas.csv; censuradas fora do denominador).
- O4. Proporção D (saiu da ESF do município) em k+3 (F2_23_trajetoria_por_evento.csv).

## Análises
1. Distribuição de A (mediana, mínimo, máximo; quantas trocas com A ≥ 30 dias).
2. Spearman ρ entre A e O1–O4, com p por permutação (9.999, semente 20261124).
3. Grupos A ≥ 30 dias contra A < 30 dias (30 dias = aviso prévio mínimo da CLT): médias de O1–O4.
4. O1–O4 por regra_principal (organizada, desorganizada, indeterminada): médias e medianas.

## Previsão e critério
- Previsão: ρ(A, O1) < 0.
- "Antecedência associada a menor perda" só se ρ(A, O1) ≤ −0,30 com p ≤ 0,10 **e** o mesmo sinal em ao menos 2 de O2–O4. Caso contrário: "associação não detectável com n = (trocas com A determinado)".
- A análise 4 é só descritiva.

## Figuras
- F3_31a: antecedência por troca, ordenada.
- F3_31b: antecedência contra O1.
- F3_31c: O1–O4 por grupo.
