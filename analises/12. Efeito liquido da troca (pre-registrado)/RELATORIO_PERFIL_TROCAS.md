# Perfil das trocas com e sem perda de equipe (descritivo)

- **Pré-registro:** `03_PRE_REGISTRO_PERFIL_TROCAS.md` (02:58 UTC, md5 37cda61a…).
- **Script:** `01. Scripts/03_perfil_trocas.py`.
- **Saídas:** `02. Resultados/PF_perfil_20_trocas.csv`, `PF_tercis.csv` e `PF_spearman.csv`.
- **Natureza:** n = 20, sem teste. Tudo abaixo é padrão a investigar, não efeito.

## Tercis do excesso de saída (p.p./mês nos meses 0 a +2, sobre a base da AP)
Mediana do excesso: baixo 2,0; médio 5,9; alto 9,7.

| Característica | Baixo | Médio | Alto | Spearman |
|---|---|---|---|---|
| F2 quem entra já está na rede do Rio | 0,86 | 0,67 | 0,57 | −0,29 |
| F3 retorno de gestor anterior | 0,29 | 0,17 | 0,00 | −0,28 |
| F4 emergencial com corte de 2019 | 0,00 | 0,17 | 0,29 | +0,39 |
| V3 vigência do novo instrumento (mediana, meses) | 24 | 24 | 24 | −0,39 |
| V4 intervalo entre instrumentos (mediana, dias) | −0,5 | 0 | 0 | +0,33 |
| V1 término antecipado do anterior | 0,71 | 0,50 | 0,29 | −0,48 |
| F1 sai a RioSaúde (devolução a OS em 2021) | 0,43 | 0,00 | 0,14 | −0,35 |
| F1 entra a RioSaúde | 0,14 | 0,33 | 0,14 | +0,01 |
| corte de dezembro (coluna da tabela de trocas) | 0,14 | 0,17 | 0,14 | −0,01 |
| F6 y3 mudança de vínculo de quem fica (mediana) | 0,0 | 0,0 | 0,9 | +0,04 |
| F7 estoque da AP (mediana) | 260 | 259 | 220 | −0,45 |
| F7 saída de base da AP (mediana) | 5,3 | 5,3 | 5,1 | −0,37 |

## Direções esperadas (registradas) e o que apareceu
- **Apareceram:**
  - quem entra já na rede tem menos excesso (F2);
  - retorno de gestor tem menos excesso (F3);
  - emergencial com corte tem mais (F4);
  - vigência longa tem menos (V3). V3 e F4 são o mesmo fato: os únicos instrumentos de 6 meses são os 3 emergenciais de 2019.
- **Não pôde ser avaliada:** lacuna entre instrumentos (V4). Quase todas as trocas têm intervalo de 0 dia ou não informado.
- **Não esperadas:**
  - término antecipado do anterior aparece com menos excesso (−0,48). Isso coincide com as devoluções da RioSaúde a OS em 2021 e com as trocas de 2021–2022;
  - APs maiores têm menos excesso em proporção (−0,45), o que pode ser diluição.
- **y3 não se relaciona com o excesso.**

## Observações não registradas (declaradas, só para investigação)
- **Gradiente temporal forte.** Excesso médio por ano: 2019 = 8,6 (4 trocas); 2020 = 6,4 (6); 2021 = 4,1 (8); 2022 = 1,3 (2). A maior parte das características "boas" se concentra em 2021–2022. Não é possível separá-las do período com n = 20.
- **Gestor que sai.** As três trocas em que a SPDM saiu estão no tercil alto (7,3; 10,4; 10,8). Nas quatro em que entrou, o excesso foi de −1,2, −1,0, 3,5 e 6,9.
- **Os três casos sem excesso** (3.3/2021, 5.2/2021, 1.0/2022) têm em comum:
  - convocação pública;
  - vigência de 24 meses;
  - OS que já geria outra AP;
  - trocas de 2021–2022.

## Leitura para o texto
- O perfil da troca com pouca perda é coerente com o argumento de desenho: seleção regular, vigência longa, entidade conhecida da rede e ausência de corte.
- Mas não é evidência causal: o período (2021–2022 contra 2019) se confunde com todas essas características.
- **Uso recomendado:** ilustração qualitativa na discussão, não resultado.
