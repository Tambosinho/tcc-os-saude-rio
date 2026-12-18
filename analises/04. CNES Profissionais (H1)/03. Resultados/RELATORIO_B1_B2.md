# Relatório da B1 e da B2: blindagem do efeito da troca na permanência (20/11/2026)

Resultado de partida (Fase 5, M2): troca → permanência na unidade −8,24 p.p. (EP 2,78; p WCR 0,007), com 146 transições AP × ano e 23 trocas.

## B1 Placebo com médicos e enfermeiros fora da ESF (scripts 21 e 22)
- **Ideia:** se a queda viesse de um problema geral da AP ou do cadastro do CNES naquele ano, ela apareceria também entre profissionais que não trabalham na ESF. Se vem da troca do gestor da APS, não deveria aparecer.
- **Grupo placebo:** médicos (CBO 2251, 2252, 2253; em 2010 também 2231) e enfermeiros (2235), exceto os CBO da ESF e os residentes, em unidades sem eSF ativa em dez/t. AP da unidade pelo distrito sanitário ou, na falta dele, pelo CEP (mapas CNEFE). Público: natureza jurídica 1xxx. De 38 mil a 76 mil pares pessoa-unidade por ano (2010–2024). Painel: `B1_placebo_permanencia_fora_esf.csv`.
- **Descritivo:** permanência média com e sem troca: todas sem eSF 78,3% × 79,5%; públicas 77,8% × 78,8%; privadas 77,3% × 79,6%. Na ESF, 50,4% × 62,2%.

Resultados (`B1_placebo_resultados.csv`; EF de AP e ano, variação do estoque, ≥ 30 vínculos, WCR 9.999):

| Grupo | Coeficiente da troca | p |
|---|---|---|
| ESF (Fase 5) | −8,24 | 0,007 |
| Todas sem eSF | +1,03 | 0,53 |
| Públicas sem eSF | +1,05 | 0,42 |
| Privadas sem eSF | +2,67 | 0,09 |
| Todas sem eSF, R3 | +0,92 | 0,41 |
| **Diferença tripla: ESF − todas sem eSF** (EF de AP × ano) | **−11,00** | **0,006** |
| **Diferença tripla: ESF − públicas sem eSF** | **−10,75** | **0,020** |

- A diferença tripla compara ESF e placebo na mesma AP e no mesmo ano. Os EF de AP × ano absorvem qualquer choque da AP naquele ano, inclusive do cadastro. O EP agrupado tem muitos EF para poucas observações (t ≈ 2,2), mas o p do bootstrap restrito, que é o critério do trabalho, é 0,006.
- Ressalva: parte das unidades públicas sem eSF (UPAs e hospitais municipais) também é gerida por OS ou pela RioSaúde, em contratos próprios. Isso tenderia a gerar algum efeito no placebo, e não há.

## B2 Inferência por permutação (script 23; `B2_permutacao.csv`; 10.000 sorteios)
As trocas de cada AP foram realocadas a anos aleatórios da própria AP, com o mesmo número de trocas, e o modelo M2 foi reestimado.

| Teste | Coeficiente observado | p de permutação | 95% central dos sorteios |
|---|---|---|---|
| Anos sorteados em 2011–2025 | −8,24 | < 0,0001 (0 em 10.000) | −3,58 a +3,50 |
| Anos sorteados só em 2019–2022 (crise) | −8,24 | 0,003 | −6,20 a +4,63 |
| Permanência na AP, 2011–2025 | −8,57 | < 0,0001 | −2,88 a +2,80 |

O teste restrito é o mais exigente: compara as trocas com anos falsos dentro do mesmo período de crise, e ainda assim o efeito observado fica fora da distribuição.

## Leitura
O efeito da troca sobre a permanência das equipes:
- é específico da ESF, porque não aparece entre médicos e enfermeiros de outras unidades da mesma AP;
- não é um artefato do cadastro do CNES nem de choques gerais da AP no ano;
- não é produto do acaso nem da concentração das trocas na crise de 2019–2022.

É o resultado mais sólido da pesquisa.
