# Protocolo: intervalo de confiança do excesso de saída em três meses (revisão da Versão 4.0)

- **Motivo:** o parecer do orientador sobre a Versão 3.0 pede um intervalo de confiança para a comparação descritiva de 12,5 p.p. (27,1% contra 14,6%), ou a declaração explícita de que ela é só descritiva.
- **O que já se sabe ao registrar:** as estimativas pontuais estão publicadas na Versão 3.0. São o excesso agregado de +12,5 p.p. (bloco 1, AP-mês, base padronizada por AP) e o excesso por unidade-troca ponderado pelo estoque de +12,7 p.p. (frente 1, 474 unidades-troca). Nenhum intervalo foi calculado para elas.

## Medidas
1. **E1 (principal):** excesso agregado = saída em três meses nas 20 trocas de 2019-2022 menos a base padronizada por AP. Dados: `14/02/02. Resultados/B1_ap_mes.csv`, mesma fórmula de `02_analise_bloco1.py`.
2. **E2 (secundária):** excesso médio por unidade-troca, ponderado pelo estoque da unidade. Dados: `14/01/02. Resultados/G_unidades_trocas.csv`.

## Método
- Bootstrap não paramétrico por troca (conglomerado = troca). Sorteiam-se 20 trocas com reposição e recalcula-se a medida. A base de cada AP fica fixa, como no script do bloco 1, porque tem 396 AP-meses.
- 9.999 réplicas, semente 20261123, intervalo percentil de 95%.

## Regra de leitura (registrada antes de rodar)
- Se o IC 95% de E1 excluir o zero, o texto passa a apresentar "+12,5 p.p. (IC 95% de a a b; bootstrap por troca)".
- Se incluir o zero, o texto declara que a comparação descritiva não se distingue de zero e que a evidência de magnitude repousa no painel AP-mês.
- Em ambos os casos, a estimativa principal do trabalho continua sendo a do painel AP-mês (equação 2), como recomenda o parecer.

## Limitações declaradas
- Com 20 conglomerados, o bootstrap percentil pode subestimar a incerteza.
- A base fixa ignora a variação amostral da base.
