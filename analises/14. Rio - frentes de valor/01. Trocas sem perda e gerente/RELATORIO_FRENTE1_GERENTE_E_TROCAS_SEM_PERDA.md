# Relatório exploratório: trocas sem perda e o papel do gerente (frente 1)

- **Protocolo:** 00 (md5 4af561f5…, 08:23 UTC).
- **Adendo:** 01, destino de quem sai (md5 3287cc7f…, 08:24 UTC).
- **Scripts:** 01_gerente_unidades.py, 02_analise_gerente.py e 03_destino_os_que_sai.py.
- **Resultados:** pasta 02. Resultados (G_unidades_trocas.csv, G1, G2 e G3).
- **Amostra:** 474 unidades-troca nas 20 trocas de 2019-2022. Médicos e enfermeiros da ESF, sem residentes.

## 1. Heterogeneidade entre unidades
- **Excesso de saída em 3 meses, ponderado:** +12,7 pp por unidade-troca. Mediana de +9,3.
- **31% das unidades-troca não tiveram excesso.**
- **Por troca:**
  - o excesso médio vai de −2,8 (5.2/2021) a +27,9 (5.3/2020);
  - a proporção de unidades sem excesso vai de 4% (5.3/2020) a 67% (3.3/2021);
  - dentro de uma mesma troca, o intervalo interquartil chega a 20–35 pp.
- **Ressalva:** uma unidade tem cerca de 9 profissionais da ESF, e cada pessoa vale cerca de 11 pp. Grande parte da variação dentro da troca é ruído de amostras pequenas.

## 2. Gerente (H-c): SEM SINAL SUFICIENTE pela regra pré-fixada

| Status | Unidades-troca | Excesso ponderado (pp) |
|---|---|---|
| Gerente ficou | 357 | 11,8 |
| Gerente saiu | 94 | 16,3 |
| Sem gerente registrado | 23 | 13,9 |

- **Com efeito fixo de troca,** G_sai fica em +2,59 pp (EP 2,79; p 0,36; permutação p 0,27). A regra exigia pelo menos +3 pp com p < 0,10.
- **Endogeneidade:** em 43% dos casos de "gerente saiu", o gerente já estava ausente no mês da troca. Saída do gerente e saída da equipe tendem a acontecer juntas.

## 3. Por OS (descritivo; confundido com o período)
- **OS que entra** (média do excesso ponderado por troca):
  - SPDM 5,8 (4 trocas); Viva Rio 6,3 (2); CEPP + Gnosis 4,6 (1);
  - Gnosis 11,8 (2); RioSaúde 15,4 (3);
  - IPCEP 22,6 (2); IDEIAS/IGEDES 23,1 (2); CEP 28 21,1 (1); CEPP 27,9 (1).
- **OS que sai:** SPDM 24,7 (3) e IABAS 22,1 (3), os maiores; IDEIAS/IGEDES 0,3 (1).
- **Limite:** as OS de maior perda concentram as trocas emergenciais de 2019-2020. Com n de 1 a 4 trocas por OS, não dá para separar o histórico da OS do período.

## 4. Os profissionais acompanham a OS que sai? NÃO (adendo 01)
Destino em m0+3 de quem saiu:

| Situação | Saídas | Outra AP da mesma OS | Outra unidade na mesma AP | Outra AP | Fora da ESF do Rio |
|---|---|---|---|---|---|
| Trocas em que a OS que sai continua em outra AP | 657 | 4,6% | 18,3% | 15,7% | 61,5% |
| Trocas em que a OS que sai não continua | 522 | 0% | 28,0% | 11,9% | 60,2% |
| Meses sem troca (base) | 12.340 | 2,2% | 20,8% | 9,7% | 67,2% |

O remanejamento pela OS que sai fica abaixo do limiar de 20%, então não é um mecanismo relevante. A composição dos destinos na troca é parecida com a de meses normais: a troca multiplica a saída, mas não muda para onde as pessoas vão. Cerca de 6 em cada 10 saem da ESF do município.

## Leitura e avaliação para o enfoque
- **Gerente:** sem sinal suficiente. Não é uma alavanca demonstrável com estes dados.
- **Trocas sem perda:** confirmam o perfil já registrado (pasta 12). Até nas piores trocas há unidades sem perda, mas a variação dentro da troca é dominada por ruído.
- **Fio mais promissor:** a identidade da OS que entra, isto é, o histórico de retenção. Ele é relevante para a seleção feita pela SMS, mas está confundido com o período (2019-2020 contra 2021-2022) e tem poucas trocas.
- **Achado útil para o argumento:** quem sai na troca não é remanejado pela OS que sai; cerca de 60% deixam a ESF do Rio.
- **Valor da frente 1 para enfoque:** baixo a médio.
