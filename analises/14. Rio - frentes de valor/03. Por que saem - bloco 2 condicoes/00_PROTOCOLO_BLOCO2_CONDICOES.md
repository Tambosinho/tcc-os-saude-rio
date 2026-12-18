# Protocolo: por que saem, bloco 2. As condições pioram na nova OS? (H2)

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo.

**Natureza:** exploratória, com regras de leitura fixadas agora.

## Já conhecido antes do registro
- Bloco 1:
  - excesso de saída de +12,5 pp;
  - metade vai para outra unidade da ESF do Rio;
  - sem efeito de tempo de casa e sem retorno.
- Pasta 12, perfil das trocas: a mudança de vínculo de quem fica (y3) não se relaciona com o excesso (Spearman +0,04).
- Pasta 12, Parte B: há preço de RH por equipe legível só para os contratos que entram em 2021-2022 (7 trocas). Os contratos que saem, emergenciais de 2019-2020, estão ilegíveis.
- **Distribuição de VINCULAC na ESF do Rio:**
  - quase tudo 080400 (intermediado, celetista);
  - 010202 (empregado público, RioSaúde) em 2021;
  - 070101 (bolsa);
  - 050101 (residência).
  - As horas têm mediana de 40.
- Nenhuma medida deste protocolo foi calculada.

## Limites da medição
O CNES não traz salário. As condições observáveis são o tipo de vínculo (VINCULAC) e as horas (HORA_AMB + HORAOUTR + HORAHOSP).

## Análises
**B2-a, por troca (n = 20).** Entre quem fica (na ESF da unidade em m−1 e em m+3):
- **(i)** a proporção que muda de VINCULAC (6 dígitos);
- **(ii)** a proporção que muda de um vínculo empregatício (01xx) para um não empregatício (02, 03, 04 ou 09), que é a piora de vínculo;
- **(iii)** a proporção com redução de pelo menos 4 h semanais na unidade;
- **(iv)** a variação média das horas totais da pessoa em todo o Rio.

Excesso por troca: o excesso ponderado por unidade da frente 1 (G1_distribuicao_por_troca.csv).

**B2-b, por pessoa (descasamento).**
- **Arranjo de vínculo da troca:** o VINCULAC modal (6 dígitos) entre todos os médicos e enfermeiros da ESF da AP em m+3.
- **Descasamento:** o VINCULAC da pessoa em m−1 difere desse modal.
- **Modelo:** saída (definição do bloco 1) com efeito fixo de troca, erro agrupado por troca e t(19), mais permutação do descasamento dentro da troca (1.999 sorteios).

**B2-c, preço do RH da OS que entra.** Para as 7 trocas com preço legível, o RH por equipe (R$ de 2025) contra o excesso. É descritivo.

**B2-d, quem sai para outra unidade da ESF do Rio (bloco 1).**
- A variação das horas totais no Rio entre m−1 e m+3.
- A proporção que muda de VINCULAC no destino.
- Comparação com quem muda de unidade nos meses de base.
- É um indicador indireto de "busca de condições melhores".

## Regras de leitura (fixadas agora)
- **H2 suportada por B2-a** se as duas condições forem satisfeitas:
  - Spearman entre o excesso e (ii) ou (iii) ≥ 0,40;
  - o sinal é positivo tanto nas trocas de 2019-2020 quanto nas de 2021-2022.
- **H2 suportada por B2-b** se as duas condições forem satisfeitas:
  - descasamento associado a pelo menos +5 pp de saída;
  - p da permutação < 0,10.
- **B2-d indica busca de condições** se quem sai para outra ESF ganha horas (média ≥ +2 h) em proporção maior que quem muda de unidade na base.
