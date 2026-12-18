# Adendo exploratório: os profissionais acompanham a OS que sai?

Data: 23/11/2026 (UTC). Registrado depois de ver as análises 1 a 5 do protocolo 00 e antes de calcular a medida abaixo.

## Motivação
Na análise 4, o excesso de saída é maior quando quem sai é a SPDM (média de 24,7 pp em 3 trocas) ou o IABAS (22,1 pp em 3 trocas). Uma hipótese é que a OS que sai leva parte da equipe para outras APs que ela continua gerindo (remanejamento).

## Medida (por troca)
- **Base:** os profissionais (médicos e enfermeiros da ESF) que saíram da unidade na janela da troca.
- **Destino em m0+3:**
  - (a) outra unidade de ESF do Rio numa AP gerida pela mesma OS que saiu;
  - (b) outra unidade de ESF do Rio em outra AP;
  - (c) fora da ESF do Rio.
- **OS de cada AP em cada mês:** reconstruída pela sequência sai/entra das 20 trocas. Antes da primeira troca da AP, vale a OS que sai; depois de cada troca, a OS que entra.
- **Comparação:** a mesma decomposição para as saídas em meses sem troca da AP (base), por OS que saiu.

## Leitura pré-fixada
Se a parte (a) for de pelo menos 20% das saídas nas trocas em que a OS que sai continua gerindo outra AP, o remanejamento pela OS é tratado como mecanismo relevante.

O resultado é descritivo.
