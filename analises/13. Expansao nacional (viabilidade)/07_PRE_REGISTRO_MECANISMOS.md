# Pré-registro: capacidade, tipo de vínculo e desenho da transição (bateria nacional, 2019–2022)

Data: 22/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo.

## Já visto antes do registro
- Todos os resultados da bateria, do placebo, da perda permanente e dos testes por natureza jurídica.
- As tabelas de códigos de vínculo do CNES (tbModVinculo, tbTpModVinculo, tbSubTpModVinculo).
- Nenhuma medida de estoque, de tipo de vínculo ou de desenho da transição foi calculada.

## Amostras e modelo
Os da bateria nacional:
- amostras: blocos de 3 ou mais, primeiro evento, exclusão de eventos a até ±12 meses, fora do Rio;
- tipos: T→T, P→T e T→P, mais T→T SFL→SFL;
- regressores: J (0..+2), P3 (−3..−1), B− (−12..−4) e B+ (+3..+12);
- efeitos fixos de unidade e de mês; peso = estoque em t−1; erro por município.

## M1, capacidade: a unidade perde profissionais ou só troca de pessoas?
- **Medidas:**
  - **log_est:** ln(número de profissionais da ESF na unidade em t);
  - **entrada:** 100 × (presentes em t que não estavam na unidade em t−1) / estoque(t−1).
- **Critério "queda persistente de capacidade":** B+ em log_est < 0 com p < 0,05.
- **Relatado:** J e B+ de entrada. A leitura "rotatividade com reposição" vale se J(entrada) > 0 com p < 0,05.

## M2, tipo de vínculo (códigos do CNES: CD_VINCULACAO + TP_VINCULO)
- **Classes de vínculo:**
  - **Protegido:** estatutário (01-01), empregado público CLT (01-02, 08-01), celetista (01-05, 08-04), servidor intermediado (08-07);
  - **Temporário ou comissionado:** 01-03, 01-04, 08-02, 08-03;
  - **Sem vínculo empregatício:** autônomo (02-xx), autônomo ou cooperado intermediado (08-05, 08-06), cooperativa (03), informal (09), outros (04);
  - **Bolsa, residência ou estágio:** 05, 06, 07.
- **M2a, a troca precariza?** Medida: proporção de profissionais da unidade em vínculo protegido em t.
  - **Critério:** B+ < 0 com p < 0,05 equivale a "a troca reduz a proporção de vínculos protegidos".
- **M2b, quem sai, por vínculo em t−1:** mesmo desenho do placebo, com células unidade × mês × classe (protegido contra sem vínculo empregatício).
  - **Relatado:** a diferença J(protegido) − J(sem vínculo empregatício), com p.

## M3, desenho da transição (associação; variáveis medidas antes da troca)
- **D0, exposição:** proporção dos profissionais da unidade em k−1 cujo empregador é A.
  - **Hipótese:** a saída cresce com a exposição. Critério: interação J × D0 > 0 com p < 0,05.
- **D1, entrante conhecido:** B já empregava profissionais de ESF em outra unidade do mesmo município em k−1.
  - **Relatado:** J × D1.
- **D2, convivência:** B já empregava pelo menos um profissional na própria unidade em k−1 (entrada gradual).
  - **Relatado:** J × D2.
- **Amostras de M3:** T→T e os três tipos juntos (J por tipo; interações comuns).

## Interpretação
- M3 é associação: as variáveis são anteriores à troca, mas não são aleatórias.
- Todos os resultados serão relatados, cumpram ou não os critérios.
