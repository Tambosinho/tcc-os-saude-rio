# RELATÓRIO — H10: VIOLÊNCIA NO TERRITÓRIO E SAÍDA NA TROCA

Protocolo: 00_PROTOCOLO_VIOLENCIA_TERRITORIO.md (md5 0858384a705048e66b46da27ad4afa3a, 2026-11-23T09:48:59Z). Scripts: 00_exposicao.py (só exposição, rodado antes do registro) e 01_violencia.py. Log: 02. Resultados/V_log.txt.

## Dados
- 267 unidades ESF geolocalizadas: 252 por CEP de 8 dígitos e 15 por CEP de 5 dígitos. Estão em 39 das 41 CISPs, com cerca de 6,8 unidades por CISP.
- Exposição: taxa de letalidade violenta da CISP, média anual de 2019 a 2022, em percentil entre as unidades.
- Amostra: 460 pares unidade × troca, nas 20 trocas, com excesso médio ponderado de 12,8 pp.
- 4.868 movimentos para outra unidade ESF: 461 na troca e 4.407 na base.

## V1 — O excesso de saída é maior em territórios mais violentos? NÃO

O modelo tem efeito fixo de troca, peso pelo estoque e bootstrap por troca.

| Exposição | Inclinação (fundo→topo) | IC 95% | Veredito |
|---|---|---|---|
| Letalidade violenta (principal) | −1,7 pp | [−10,7; +8,7] | NÃO SUPORTADA |
| Mortes por intervenção do Estado (V1b) | −0,1 pp | [−13,5; +11,9] | NÃO SUPORTADA |
| Letalidade por km² (V1c) | −9,1 pp | [−20,7; +0,6] | NÃO SUPORTADA (sinal oposto) |
| Sem efeito fixo, descritivo e confundido por zona | −7,0 pp | [−21,0; +9,0] | — |

Excesso por tercil de letalidade (pp):

| Tercil | Pares unidade × troca | Saída na troca | Excesso bruto | Excesso dentro da troca | Rotatividade de base (V3) |
|---|---|---|---|---|---|
| T1 (baixa) | 185 | 29,6% | 16,0 | 13,2 | 13,3% |
| T2 | 145 | 25,8% | 10,4 | 12,0 | 15,6% |
| T3 (alta) | 130 | 25,7% | 11,4 | 13,1 | 14,4% |

O excesso é plano entre os tercis. A rotatividade comum (V3) também não cresce com a violência registrada.

## V2 — Na troca, quem muda vai para territórios menos violentos? NÃO

| Medida (destino − origem) | Troca | Base | Diferença | IC 95% |
|---|---|---|---|---|
| Letalidade (percentil) | +0,002 | −0,010 | +0,012 | [−0,044; +0,073] |
| Intervenção do Estado (percentil) | +0,011 | −0,006 | +0,016 | [−0,061; +0,096] |
| Distância ao Centro (km) | −3,36 | +0,51 | −3,87 | [−7,53; −0,04] |

Regra V-2: não suportada.

O desvio centrípeto persiste ao controlar a violência: −3,87 km sem controle e −3,81 km com controle. Logo, a ida em direção ao Centro não é fuga de territórios violentos.

## Desvios e notas
1. **V1c sem a CISP 1:** nenhuma unidade com troca está na CISP 1, então o teste é idêntico ao V1 e não é informativo.
2. **Ponto de referência do Centro:** no V2 usou-se uma coordenada fixa do Centro (−22,9035; −43,1763), e não o centróide do CEP 20010000 usado na janela. Por isso a diferença é −3,9 km aqui contra −2,9 km na janela. A medida é descritiva e a direção é a mesma.
3. **Leitura da regra V-1:** inclinação ≥ +6 com IC incluindo zero seria "sinal sem precisão"; inclinação < +6 é "não suportada". Nenhum caso ficou na zona ambígua.
4. **Limitação central, declarada antes:** as AP 5.2 e 5.3 (Zona Oeste, área de milícia) caem inteiras no tercil de baixa letalidade registrada. A medida do ISP capta confronto e tráfico, não controle territorial miliciano. Como a Zona Oeste é a região que mais perde gente (janela de escolha), o nulo não descarta a hipótese "controle armado". Testar isso pede o Mapa Histórico dos Grupos Armados (GENI-UFF/Fogo Cruzado), cuja disponibilidade em formato de dados ainda não foi verificada, ou tiroteios geolocalizados (API Fogo Cruzado, que exige cadastro do usuário).

## Conclusão
A letalidade e a intervenção policial no território, medidas por CISP, não explicam nem o excesso de saída na troca nem a direção dos movimentos. H10, na versão "violência registrada", é rejeitada. A versão "controle armado e milícia" segue em aberto.
