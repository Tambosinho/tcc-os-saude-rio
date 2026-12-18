# Protocolo: a troca como "janela de escolha" de lotação

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo.

**Natureza:** exploratória, com regras de leitura fixadas agora.

## Já conhecido antes do registro
- Bloco 1: metade do excesso de saída na troca é ida para outra unidade da ESF do Rio. Cerca de metade dessa parte fica na mesma AP e a outra metade vai para outra AP.
- Bloco 2: quem migra não ganha horas.
- Nenhum atributo de unidade (rotatividade de base, distância, tamanho) foi cruzado com os movimentos.

## Hipóteses concorrentes
- **E (escolha):** o profissional aproveita a recontratação para ir para uma unidade de sua preferência.
  - **Assinatura:** quem se move na troca vai para unidades "melhores" do que a de origem, e mais do que quem se move nos meses de base.
- **R (reorganização pela nova OS):** a OS redistribui a equipe entre as unidades da AP.
  - **Assinatura:** movimentos curtos, dentro da AP e recíprocos (unidades que trocam pessoal entre si na mesma janela).

## Dados e definições
- **Fonte:** CNES-PF do Rio (pasta 09); as 20 trocas e os meses de base do bloco 1.
- **Quem se move:** médico ou enfermeiro da ESF, sem residentes, que sai da unidade u (definição do bloco 1) e está na ESF de outra unidade v em m+3.
- **Atributos da unidade:**
  - **(a) Rotatividade de base:** média de S(u, m) nos meses de base da AP, como na frente 1. Menor rotatividade é tomada como proxy de unidade mais desejada, por preferência revelada.
  - **(b) Distância ao Centro:** em km, entre o CEP da unidade e o CEP 20010-000, usando coordenadas do CNEFE (cnefe_cep_setor.csv; na falta, média do CEP de 5 dígitos).
  - **(c) Tamanho:** estoque de médicos e enfermeiros da ESF em m−1.
  - **(d) Zona:** Centro e Sul (1.0, 2.1, 2.2), Norte (3.1, 3.2, 3.3) e Oeste (4.0, 5.1, 5.2, 5.3).

## Análises e regras
- **J1, direção:** para cada movimento, Δ = atributo(v) − atributo(u). Médias na troca contra a base, com IC por bootstrap das trocas (1.000 réplicas).
  - **Regra E-1:** na troca, a rotatividade de base do destino é pelo menos 2 pp menor que a da origem; essa melhora supera a dos movimentos de base em pelo menos 2 pp; e o IC da diferença não inclui zero.
- **J2, proximidade:** distância entre origem e destino (km) e proporção a até 3 km, na troca e na base. Descritiva.
- **J3, reciprocidade dentro da AP:** proporção dos movimentos u→v, na mesma AP e na mesma janela, que têm contrapartida v→u.
  - **Regra R-1:** reorganização indicada se a reciprocidade na troca for de pelo menos 20% e pelo menos o dobro da base.
- **J4, quem deixa a AP (e, portanto, a nova OS):** zona de destino e Δ de distância ao Centro. Descritivo.

## Privacidade
O CPF mascarado só é usado em memória. As saídas são agregadas.
