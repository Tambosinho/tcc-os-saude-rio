# Pré-registro (descritivo): perfil das trocas com e sem perda de equipe

Data: 22/11/2026 (UTC), antes de cruzar as características com o excesso de saída.

## O que já foi visto antes deste registro (declaração)
- O excesso de saída por troca: média de y1 nos meses 0 a +2, menos a média da AP fora das janelas de ±12 meses. Está em `AB_excesso_por_troca_exploratorio.csv`.
- Três trocas ficaram sem excesso: 3.3/2021, 5.2/2021 e 1.0/2022.
- Também já foi visto o y3 (mudança do tipo de vínculo de quem fica) por troca, que não mostrou relação clara.
- As demais características abaixo ainda não foram cruzadas com o excesso.

## Escopo e natureza
- As 20 trocas de 2019 a 2022 do painel mensal.
- **Análise só descritiva.** Com n = 20 não há teste: não haverá valor-p nem afirmação de efeito.
- O resultado será apresentado como "padrões a investigar" e como ilustração do que é uma troca com pouca perda.

## Grupos
- Tercis do excesso de saída: baixo, médio e alto. Mais o contraste dos extremos: as 3 trocas sem excesso contra as 3 com maior excesso.

## Características (definidas antes de olhar)
- F1: natureza de quem entra e de quem sai (OS privada ou RioSaúde).
- F2: a entidade que entra já geria APS em outra AP do Rio no mês da troca (sim/não).
- F3: retorno de gestor anterior da AP (coluna existente na tabela de trocas).
- F4: troca no contexto de corte de 2019 (conjunto EMERG do registro de tipo de troca).
- F5: término do anterior (V1), modalidade de seleção (V2), vigência do novo instrumento em meses (V3) e intervalo em dias entre o fim do anterior e o início do novo (V4), da codificação D3.
- F6: y3 nos meses 0 a +2.
- F7: tamanho do estoque de profissionais da ESF na AP e saída de base da AP.

## Direções esperadas (hipóteses a priori, só para leitura)
- Menos excesso quando:
  - quem entra já está na rede (F2 sim);
  - há retorno de gestor (F3);
  - a vigência nova é longa (V3) e não há lacuna (V4 ≤ 0).
- Mais excesso quando:
  - há corte (F4);
  - o instrumento é emergencial ou curto.

## Saída
- Tabela das 20 trocas com F1 a F7 e o excesso.
- Medianas e proporções por tercil.
- Correlação de Spearman de cada característica numérica ou binária com o excesso, só descritiva.
- O relatório diz quais direções esperadas aparecem e quais não aparecem, sem selecionar só as que confirmam.
