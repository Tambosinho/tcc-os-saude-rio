# Pré-registro: bateria nacional de testes de permanência nas trocas de empregador da ESF (2019–2022)

Data: 22/11/2026 (UTC). Registrado antes de calcular qualquer medida de saída ou permanência com os dados nacionais.
Decisões do João (22/11): blocos de 3 unidades ou mais na amostra principal; as passagens entre município e terceiro entram na análise com a mesma bateria.

## Já visto antes do registro
- Estabilidade do código do profissional (96,5% presentes de 2019-03 para 2019-04).
- Contagem de eventos por tipo, município e ano (N2_contagem_eventos_empregador_2019_2022.csv).
- Resultados do Portão 2 no Rio.
- Nenhuma saída, permanência ou destino calculados.

## Dados
- 44 meses de tbCargaHorariaSus (2019-03 a 2022-10), só vínculos de CBO 225142 (médico de família) e 223565 (enfermeiro da ESF).
- Município = 6 primeiros dígitos de CO_UNIDADE; região = 1º dígito (1 N, 2 NE, 3 SE, 4 S, 5 CO).
- O Rio (330455) fica fora da amostra nacional e é usado só na validação.

## Definições
- **Empregador do vínculo:** raiz do CNPJ do empregador, quando preenchido e diferente de 00394544 (Ministério da Saúde); caso contrário, PROPRIO.
- **Empregador principal da unidade no mês:** a moda (em empate, a menor raiz).
- **Evento na unidade no mês t:** o empregador principal é A em t−3, t−2 e t−1 e B em t, t+1 e t+2 (A ≠ B, e a unidade aparece nos seis meses).
- **Tipo do evento:**
  - T→T: A e B são entidades terceiras;
  - P→T: A é PROPRIO;
  - T→P: B é PROPRIO.
- **Bloco:** eventos do mesmo município, com o mesmo par (A, B), cujos meses cabem numa janela de 3 meses a partir do primeiro evento do grupo.
  - **Amostra principal de cada tipo:** unidades em blocos de 3 ou mais.
  - Os eventos isolados (blocos de 1 ou 2) formam a amostra secundária, só para T1, com estoque médio de pelo menos 4 profissionais.
- **Controles:** unidades sem nenhum evento, de qualquer tipo, no período.
- **Mês do evento (m0):** o t do evento da própria unidade.
- **Estoque(t−1):** profissionais da ESF na unidade em t−1.
- **Medidas:**
  - **y1 (saída):** proporção do estoque(t−1) ausente da unidade em t;
  - destinos de quem sai (somam y1): **y_mun** (outra unidade ESF do mesmo município em t), **y_outmun** (unidade ESF de outro município) e **y_fora** (ausente de toda a ESF do país em t);
  - **y3:** proporção dos que ficam com empregador diferente entre t−1 e t;
  - **sem_medico:** a unidade não tem nenhum médico de família em t (0/1);
  - **y1_vet e y1_nov:** saída de quem tem pelo menos 12 meses contínuos na unidade em t−1 e dos demais. Disponível a partir de 2020-03.

## Modelo (igual ao mensal do Rio)
- y(unidade, t) = J·1[m0 ≤ t ≤ m0+2] + P3·1[m0−3 ≤ t ≤ m0−1] + B−·1[m0−12 ≤ t ≤ m0−4] + B+·1[m0+3 ≤ t ≤ m0+12] + efeitos fixos de unidade e de mês.
  - O bin B+ começa em +3, para cobrir sem lacuna os meses depois de J.
- Peso = estoque(t−1). Unidade-mês incluída se estoque(t−1) ≥ 1. Unidade tratada: só os meses de −12 a +12.
- Erro CR1 agrupado por município.
- Estimação separada por tipo (tratadas do tipo + controles).

## Testes e critérios
- **T0, validação no Rio:** o mesmo código, com as 20 trocas documentadas como eventos de todas as unidades de ESF da AP. **Reproduz** se J > 0 e p < 0,10. Se não reproduzir, a bateria nacional para e o motivo é investigado antes.
- **T1, saída na troca (principal, T→T):** J > 0 e p < 0,05.
- **T2, antecipação:** P3 com p ≥ 0,05 equivale a "sem antecipação".
- **T3, permanência anual:**
  - outcome perm12(c) = proporção do estoque em c−1 presente na unidade em c+11, para c ≤ 2021-11;
  - regressor E = 1 se m0 ∈ [c, c+11], mais efeitos fixos de unidade e de mês;
  - critério: E < 0 e p < 0,05.
- **T4, permutação:** 999 sorteios de m0 falso por bloco (o mesmo mês falso para todas as unidades do bloco, uniforme em 2019-07 a 2022-07).
  - p = proporção de J falso ≥ J real. Critério: p < 0,05.
- **T5, destino:** J estimado separadamente para y_mun, y_outmun e y_fora.
  - Relatar a proporção de J que sai da ESF do município ((J_outmun + J_fora) / J) e a que deixa a ESF do país (J_fora / J).
  - "Maioria deixa a ESF do município" se a primeira proporção for de pelo menos 50%.
- **T6, veteranos:** J em y1_vet > 0 com p < 0,05, e a diferença veteranos − novatos não negativa com p < 0,05, equivalem a "veteranos também saem".
- **T7, vacância médica:**
  - J em sem_medico > 0 com p < 0,05 e B+ com p ≥ 0,05 equivalem a "vacância curta";
  - J em y3 relatado como recontratação de quem fica.
- **T8, absorção e saída (descritivo):** Spearman, por bloco, entre o y3 médio na janela J e o excesso de y1 na janela J.
- **T9, heterogeneidade (relatado):**
  - J por tamanho de bloco (3–4 contra 5 ou mais), por região e por ano do evento;
  - event study de k = −12 a +12 em figura.
- **Os tipos P→T e T→P** recebem T1 a T8 com os mesmos critérios, relatados com o mesmo destaque.
  - A conclusão "o custo vem da mudança de empregador em geral" vale se T1 for cumprido nos três tipos.
