# Pré-registro: placebo dentro da unidade (Mais Médicos / empregador Ministério da Saúde)

Data: 22/11/2026 (UTC). Registrado antes de calcular saída por grupo de empregador.

## Já visto antes do registro
- Contagem de vínculos com empregador de raiz 00394544 (Ministério da Saúde) nas unidades tratadas, nos meses −1 a +1.
- No mês −1 há 27 médicos nessa condição nas unidades T→T, 75 nas P→T e 51 nas T→P. No país, cerca de 2 mil vínculos por mês.
- Nenhuma taxa de saída por grupo foi calculada.

## Hipótese
Se o custo da troca vem da mudança de empregador, o profissional cujo empregador não muda (o médico do provimento federal, empregado pelo Ministério da Saúde) não deve ter aumento de saída no mês da troca. Já o colega empregado pela entidade que sai (A), na mesma unidade e no mesmo mês, deve ter.

## Dados e grupos
- Painel de células unidade × mês × grupo. Cada célula traz o estoque em t−1 e as saídas em t, com saída definida como ausência da unidade em t.
- **Unidades tratadas:** amostra principal da bateria (blocos de 3 ou mais, primeiro evento, mesma exclusão), com os três tipos juntos na análise principal.
  - **Grupo "afetado":** empregador em t−1 igual a A.
  - **Grupo "placebo":** empregador em t−1 = 00394544.
  - Os demais vínculos ficam fora da análise principal.
- **Controles** (unidades sem evento): afetado = empregador diferente de 00394544; placebo = 00394544.
- O Rio fica fora.

## Modelo
- y = saída × 100. Regressores: J, P3, B− e B+ (mesmas janelas da bateria; meses fora de ±12 como referência), cada um também interagido com o grupo afetado.
- Efeitos fixos de unidade × grupo e de mês × grupo. Peso = estoque da célula. Erro CR1 por município.

## Critérios
- **Principal (tipos juntos):** J × afetado, que é a diferença afetado − placebo nos meses 0 a +2, maior que 0 com p < 0,05. Isso equivale a "o aumento de saída é específico de quem muda de empregador".
- **Relatado:** J do placebo, com IC 95%. Se for significativamente positivo, há também choque na unidade.
- **Secundários (relatados):**
  - o mesmo modelo por tipo (T→T, P→T, T→P);
  - placebo 2: vínculos com empregador diferente de A, de B e de 00394544 (por exemplo, servidores municipais em unidade de troca entre terceiros), com os tipos juntos.
