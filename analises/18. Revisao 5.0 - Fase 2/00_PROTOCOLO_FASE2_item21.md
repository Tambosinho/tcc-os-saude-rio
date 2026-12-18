# Protocolo da Fase 2, item 2.1: placebo contemporâneo das prorrogações de 2023 a 2026

Registrado antes de baixar os meses de jul/2023 em diante e antes de qualquer estimação. Os itens 2.2 a 2.6 terão adendos próprios, registrados antes de cada execução.

## Pergunta
Nas prorrogações com a mesma entidade (2023 a 2026), em que não muda o empregador, a saída de profissionais da ESF da unidade aumenta no mês de início do novo período, como acontece nas trocas de 2019 a 2022?

## Previsão registrada
Não. Se a perda vem da ruptura do vínculo empregatício, a prorrogação não deve produzir pico de saída.

## Dados
- CNES-PF mensal do Rio (DATASUS, PFRJ), mesma extração e mesmas regras do painel mensal pré-registrado (pasta 09): médico 225142 e enfermeiro 223565 em unidade com eSF no ano; residentes (vínculo 05) fora; chave pessoa × unidade (com mapa de recadastramento) × categoria.
- Meses novos: jul/2023 a out/2026 (PFRJ2307 a PFRJ2610).
- Painel AP-mês de jul/2018 a set/2026 (y1 exige t+1).
- Unidades de 2026: AP e presença de eSF da tabela cnes_ap_ano de 2025, porque a tabela termina em 2025 (desvio declarado de antemão).
- Mesmo corte do painel original: AP-mês com estoque de pelo menos 10.

## Eventos
- **Trocas (T):** as mesmas 20 trocas de 2019 a 2022 da Fase 1 (regra do dia 15 para m0).
- **Prorrogações (P):** início de cada novo período de vigência por termo aditivo (RELATORIO_CLAUSULAS_E_PRORROGACOES.md, Quadro 5), m0 = mês de início:
  - 1.0: jun/2024, jun/2026
  - 2.1: abr/2025, abr/2026 (a 1ª prorrogação não foi localizada e fica fora)
  - 2.2: mar/2023, mar/2025, mar/2026
  - 3.1: abr/2023, abr/2025, abr/2026 (CG 001/2021 e 002/2021 têm o mesmo mês: um evento)
  - 3.2: set/2023, set/2025
  - 3.3: mai/2023, mai/2025, mai/2026
  - 4.0: mai/2024, mai/2026
  - 5.1: jul/2023, jul/2025
  - 5.2: mai/2023, mai/2025, mai/2026
  - 5.3: ago/2023, ago/2025
  - Total: 24 eventos.

## Modelo (M-JP)
y1 = J_T + P3_T + Bpre_T + Bpost_T + J_P + P3_P + Bpre_P + Bpost_P + EF de AP + EF de mês-calendário. Indicadores de janela iguais aos da Fase 1 (J: k 0 a +2; P3: −3 a −1; Bpre: −12 a −4; Bpost: +4 a +12), somados quando há sobreposição. EP CR1 agrupado por AP (10 clusters); WCR restrito com pesos de Webb, 9.999 réplicas, semente 20261124.

## Critérios (fixados agora)
- **C2.1a:** "a prorrogação não reproduz o pico de saída" se J_P tiver p ≥ 0,05 e coeficiente menor que 2,44 (metade de 4,87).
- **C2.1b:** "a saída na troca é maior que na prorrogação" se a diferença J_T − J_P for positiva com p < 0,05 (WCR restrito impondo J_T = J_P; implementado pela reparametrização J_T e J_T + J_P).
- Relatar sempre: DMD a 80% (3,15 × EP) de J_P; J_T no painel ampliado; y2 (saída da ESF do município) e y3 (mudança de tipo de vínculo) para os dois conjuntos.

## Descritivos (sem critério)
- Estudo de evento das prorrogações, k −3 a +3.
- Sensibilidades: (S1) só prorrogações de 24 meses; (S2) sem eventos de 2026, porque as competências mais recentes do CNES ainda podem ser revisadas; (S3) sem as prorrogações de 2023 que caem no painel original.

## Privacidade
CPF mascarado pelo DATASUS, só em memória; saídas agregadas por AP-mês; nenhuma linha de microdado no console.
