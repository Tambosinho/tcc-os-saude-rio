# RELATÓRIO — DEMISSÕES SEM JUSTA CAUSA NAS TROCAS DE 2022 (RAIS)

- **Protocolo:** 00_PROTOCOLO_RAIS_2022.md, md5 1f8114ae192081029aea4440cd22cea3, registrado em 2026-11-23T15:10:25Z.
- **Script:** 01_rais2022.py.
- **Log:** 02. Resultados/RAIS22_log.txt.

## Resultado principal: R-RAIS SUPORTADA
Médicos e enfermeiros com CBO da ESF, em OS, no Rio:

| Medida | Janela (abr a jul/2022) | Base (média mensal) |
|---|---|---|
| Demissões sem justa causa (motivo 11) | **342** | 11,6 |

- A média mensal da janela é **7,4 vezes** a da base. O total passa do limiar de 115, e o teste de Poisson dá p < 1e−100. Os três critérios foram cumpridos.
- **Demissões sem justa causa (motivo 11), mês a mês:**

  | jan | fev | mar | abr | mai | jun | jul | ago | set | out | nov | dez |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | 4 | 6 | 8 | 53 | 70 | 5 | **214** | 11 | 18 | 19 | 20 | 7 |

  Há picos em abril e maio (troca da 4.0, em maio) e em julho (logo depois da troca da 1.0, em junho).

## Medidas secundárias
- **S1 (pedidos de demissão, motivo 21):** 112 na janela, com média de 28 por mês contra 40 na base (razão de 0,7). Os pedidos **não** sobem. O que dispara é a demissão pelo empregador.
- **S3 (tempo de emprego dos demitidos na janela):** mediana de 2,0 meses e média de 6,2. É inesperadamente curto e **precisa de cautela**. Pode refletir recontratações anteriores, a forma como a RAIS registra o tempo de emprego, ou o fato de que parte das demissões de julho não pertence às trocas. Não foi investigado.
- **S4 (universo ampliado com técnicos e ACS):** 1.514 demissões sem justa causa na janela, contra 29,5 por mês na base (razão de 12,8). Pedidos com razão de 0,83.
- **S5 (CBO genéricas com CNAE 8630599):** 26 na janela, contra 1,75 por mês na base (razão de 3,7). É um sinal pequeno.

## Leitura
- Numa fonte independente do CNES e do OSINFO, e em dados que não tinham sido vistos, as duas trocas de 2022 coincidem com **demissões em massa sem justa causa**. Os pedidos de demissão não sobem.
- Isso confirma, para 2022, que a troca de gestora encerra os vínculos pela via da rescisão.
- **Limite:** a medida é municipal, sem identificação do empregador; há só duas trocas; a cobertura de CBO é de 67%.
