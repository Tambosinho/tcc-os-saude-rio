# Pré-registro: replicação na janela estendida (2019-03 a 2024-12) do placebo, do event study, da perda permanente, da magnitude e dos mecanismos

Data: 22/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo na janela estendida.

## Já visto antes do registro (janela estendida)
- E1 a E3 do 08.
- Verificações adicionais: permutação (T4), permanência em 12 meses (T3) e retirada de um município por vez no SFL→SFL.
- No E2b (SFL→SFL, só eventos novos), P3 = −2,32 (p 0,001). Esse resultado motiva o item R2.
- Na janela estendida não foram calculados: o placebo, o event study mês a mês, o destino aos 6 e 12 meses, a magnitude e M1 a M3.

## Regras comuns
- **Dados:** 05b (painel e eventos da janela estendida) e NJ_natureza_raizes_ext.csv.
- **Amostras:** as da bateria 03 com o desvio 03a (blocos de 3 ou mais, primeiro evento, exclusão a ±12, fora do Rio), além do T→T SFL→SFL.
- **Modelo:** efeitos fixos de unidade e de mês, peso igual ao estoque em t−1, erro CR1 por município.
- **Código:** o mesmo dos testes originais. Muda só o caminho dos dados e, quando necessário, o limite da janela.

## R1. Placebo do Ministério da Saúde (replica o 04)
- **Desenho:** os mesmos grupos (afetado = empregador A; placebo = raiz 00394544), o mesmo modelo de células, as mesmas definições de controles. As células unidade × mês × empregador são recalculadas na janela estendida.
- **Critério principal (tipos juntos):** J × afetado > 0 com p < 0,05.
- **Relatados:** o J do placebo (com IC 95%), o resultado por tipo e o placebo 2.
- **Nota:** o provimento federal pode ter mudado de escala em 2023-2024. O estoque de placebo em k−1 será relatado.

## R2. Event study mês a mês (k = −12 a +12), replica o 11
- **Amostras:** T→T, P→T, T→P e SFL→SFL.
- **Critério de pré-tendência:** há pré-tendência se algum dos coeficientes de k = −6 a −1 tiver p < 0,05/6 (Bonferroni).
- **Relatados:** todos os coeficientes e IC. A figura usa o mesmo formato da Figura N-1, com n.

## R3. Perda permanente (replica o 05)
- **Medidas:** y_esf6, y_fora6, y_esf12 e y_fora12, com as mesmas definições. Células sem t+6 ou t+12 disponível são excluídas.
- **Amostras:** T→T, P→T, T→P e SFL→SFL.
- **Critério:** J(y_fora12) > 0 com p < 0,05.
- **Relatado:** a parte permanente, J(y_fora12) / [J(y_fora12) + J(y_esf12)], e o mesmo a 6 meses.

## R4. Magnitude (descritiva, replica o item 3 do RELATORIO_PERDA_E_MAGNITUDE)
- **Saídas excedentes** = J (de E1) × 3 × estoque em k−1, somadas sobre os eventos de cada amostra, com o IC pelo IC do J.
- **Por ano** = total ÷ (número de meses entre o primeiro e o último m0 + 1) × 12.
- **Sem voltar à ESF em 12 meses** = saídas excedentes × a parte permanente de R3.

## R5. Mecanismos (replica o 07: M1, M2a, M2b e M3)
- Mesmas medidas, classes de vínculo, critérios e amostras do 07, na janela estendida.
- Será executado depois de R1 a R4, se houver tempo. Se não for executado, isso será relatado.

## Interpretação
- Os resultados originais (2019-2022) continuam registrados como estão.
- Se um resultado da janela estendida divergir do original, os dois são relatados e o texto usa a janela estendida, com a divergência declarada.
