# Relatório: a troca como "janela de escolha" de lotação. Exploratório

- **Protocolo:** 00 (md5 f7f4aa33…, 09:39 UTC).
- **Script:** 01_janela.py.
- **Resultado:** J_movimentos_agregaveis.csv, sem identificadores.
- **Movimentos para outra unidade da ESF do Rio:** 461 nas 20 trocas e 4.407 nos meses de base.
- **Proporção na mesma AP:** 57% na troca e 63% na base.

## J1, direção (destino − origem, média)
| Atributo | Troca | Base | Diferença (IC 95%) |
|---|---|---|---|
| Rotatividade de base da unidade (pp) | +0,38 | −0,24 | +0,62 (−0,39 a +1,58) |
| Distância ao Centro (km) | −2,64 | +0,28 | **−2,92 (−5,34 a −0,60)** |
| Tamanho da unidade (vínculos) | −1,09 | −1,18 | +0,10 (−0,72 a +0,83) |

- **Regra E-1** (ir para unidades de menor rotatividade): NÃO SUPORTADA.
- **Atributo descritivo (não era regra):** na troca, quem se move vai em média 2,9 km mais perto do Centro do que quem se move na base. O deslocamento vem de quem deixa a AP:
  - quem deixa a AP fica 5,3 km mais perto do Centro;
  - quem fica na mesma AP, 0,7 km mais perto.

## J2, proximidade
| | Mediana da distância entre origem e destino | Até 3 km |
|---|---|---|
| Troca | 7,1 km | 19% |
| Base | 6,2 km | 24% |

## J3, reciprocidade dentro da AP
- Troca: 9,8%; base: 10,5%.
- **Regra R-1** (reorganização pela OS): NÃO INDICADA.

## J4, zona de destino de quem deixa a AP (proporção por zona de origem)
- **Zona Oeste:**
  - na troca: 55% ficam na Oeste, 34% vão para a Norte e 11% para Centro-Sul;
  - na base: 62%, 31% e 7%.
- **Centro-Sul:**
  - na troca: 57% vão para a Norte e 14% para a Oeste;
  - na base: 51% e 21%.

## Leitura
1. **Não há sinal de reorganização pela nova OS:** a reciprocidade é igual à da base, e as distâncias são parecidas.
2. **Não há sinal de busca por unidades "melhores"** medidas pela rotatividade de base.
3. **Há um deslocamento moderado em direção ao Centro** entre quem aproveita a troca para deixar a AP. A Zona Oeste perde gente para a Norte e o Centro-Sul um pouco mais do que nos meses normais.
   - Isso é compatível com escolha por localização (deslocamento casa-trabalho, entorno), mas não identifica o motivo.
   - A violência no território continua sem medida.
4. **No conjunto dos blocos 1, 2 e 3,** os fluxos da troca têm a mesma composição dos fluxos normais (destinos, origens, distâncias, reciprocidade), só que multiplicados.
   - A troca funciona como um amplificador da mobilidade comum, não como um mecanismo diferente.
   - **Interpretação, não registrada:** a rescisão zera o "custo de sair". Quem fica com a nova OS também recomeça do zero, então outras opções ficam relativamente mais atraentes.
   - **Indício a favor:** o risco relativo de saída na troca é maior entre os veteranos (2,5 vezes com 12 meses ou mais, contra 1,9 vez com menos de 6 meses; dados do bloco 1). Os veteranos são os que perdem mais vantagens acumuladas.
