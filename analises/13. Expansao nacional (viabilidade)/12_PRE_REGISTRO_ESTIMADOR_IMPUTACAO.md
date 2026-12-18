# Pré-registro: estimador robusto à adoção escalonada (objeção 8 da banca)

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer estatística abaixo.

## Já visto antes do registro
- O J de E1 por TWFE (janela 2019-2024): T→T +5,67, P→T +5,51, T→P +6,97, SFL→SFL +6,91.
- O event study R2, o WCR (11) e o teste de artefato (10).
- Nenhum estimador de imputação ou empilhado foi calculado.

## Problema
Com datas de troca diferentes e efeitos heterogêneos, o TWFE pode usar unidades já tratadas como controle e ponderar mal os efeitos (Goodman-Bacon; de Chaisemartin e D'Haultfœuille; Sun e Abraham; Borusyak, Jaravel e Spiess).

## Estimador: imputação (Borusyak, Jaravel e Spiess, 2024)
- **Amostras e variáveis:** as amostras, o y (saída × 100) e os pesos (estoque em t−1) de E1 (dados 05b): T→T, P→T, T→P e SFL→SFL. As linhas de tratadas a até ±12 meses de outro evento continuam excluídas, como no painel.
- **Passo 1, modelo sem tratamento:** efeitos fixos de unidade e de mês, estimados por mínimos quadrados ponderados só nas observações não tratadas (Ω0).
  - **Ω0 principal:** todas as linhas das unidades controle (sem evento) e as linhas das tratadas com k ≤ −4.
  - Assim, a janela de antecipação (−3 a −1) e todo o período posterior ficam fora do ajuste.
- **Passo 2:** para cada linha tratada com k ≥ −3, τ = y − α̂_unidade − λ̂_mês. Unidades tratadas sem nenhuma linha em Ω0 são excluídas e contadas.
- **Estimativas** (média de τ ponderada pelo estoque):
  - **J_imp:** k de 0 a +2 (principal);
  - **P3_imp:** k de −3 a −1;
  - **B+_imp:** k de +3 a +12.
- **Inferência:** bootstrap de municípios tratados com 2.000 réplicas e semente 20261123, com IC percentil de 95%.
  - Os efeitos de mês ficam fixos, porque são estimados com mais de 30 mil unidades controle.
  - A incerteza dos efeitos de unidade das tratadas é capturada pela reamostragem.
- **Secundário:** Ω0 alternativo, que inclui também as linhas das tratadas com k > 12. É a hipótese do desvio 03a, de que o efeito se dissipa depois de 12 meses.

## Critérios
- **Por amostra:** "efeito robusto à adoção escalonada" se J_imp > 0 e o IC 95% do bootstrap fica acima de zero.
- **Relatado:** a diferença J_imp − J_TWFE, como percentagem do J_TWFE. Se a diferença passar de 50% em valor absoluto, o texto passa a usar J_imp como estimativa principal.
