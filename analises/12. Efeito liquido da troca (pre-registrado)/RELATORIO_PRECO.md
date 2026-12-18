# A troca de OS reduz o custo por equipe? Parte A: despesa realizada

Pré-registro: `00_PRE_REGISTRO_PRECO.md` (01:09 UTC de 22/11/2026, md5 97f6c8b4…).
Base: painel AP-ano de 2012 a 2025 (140 AP-anos), a mesma da B2.

## Resultado principal (critério A-1 NÃO cumprido)

Efeito na despesa por equipe, em R$ mil de 2025 por equipe-ano. A média fora das janelas é de 2.054.

| Janela | Coeficiente | EP | p (WCR) |
|---|---|---|---|
| Ano anterior à troca (Tpre) | −179 | 107 | 0,19 |
| Ano da troca (T0) | −268 | 97 | 0,02 |
| 1 a 3 anos depois (Tpost) | −92 | 82 | 0,35 |
| Renovação, 1 a 3 anos depois | +48 | 110 | 0,67 |
| Diferença Tpost − Rpost | −140 | 88 | 0,11 |

- **Sem economia persistente.** O intervalo de 95% de Tpost vai de −252 a +68: economia acima de ~12% do custo por equipe fica descartada; aumento pequeno, não.
- **A queda do ano da troca não é preço.** O custo já cai no ano anterior (−179). Sem 2019–2020, a queda do ano anterior é de −262 (p 0,01) contra −394 no ano da troca.
  - Isso combina com lacunas de registro ou desmobilização do gestor que sai, como previsto no registro.

## Decomposição: de onde vem a variação (log; × 100 ≈ %)

| | Ano da troca | 1 a 3 anos depois |
|---|---|---|
| Despesa total | −18% (p 0,02) | −17% (p 0,02) |
| Equipes | −1% (ns) | −11% (p 0,001) |

- Depois das trocas, as APs gastam menos e têm menos equipes. O custo por equipe quase não muda (−6%, ns).
- É um período de retração, não de ganho de eficiência. Parte disso coincide com os cortes da crise de 2019–2021, quando ocorreu a maioria das trocas.

## Sensibilidades (Tpost)
- S1, sem 2019–2020: −62 (p 0,60).
- S2, sem as APs 4.0, 5.1 e 5.2 em 2019–2022: −95 (p 0,59).
- S3, em log: −5,7% (p 0,29).

## Leitura
- Não há evidência de que trocar de OS compre equipes mais baratas.
- A aparente economia de 2019–2021 é transitória e explicável pela transição e pela retração do período.
- Para o gestor: o argumento "trocar sai mais barato" não se sustenta nos dados realizados. O custo para as equipes, por outro lado, está bem medido.

## Parte B: preço contratado por equipe nos cronogramas de desembolso (descritivo)

**Desvio declarado.** O registro previa o total do cronograma dividido pelo número de eSF. O total mistura NASF, CAPS, adaptações e parte variável, que mudam de um contrato para outro. Por isso a medida comparável foi a linha de RH das equipes de Saúde da Família por equipe, que existe em todos os modelos.
- O total e o componente "A – Equipes de Saúde da Família" por equipe também estão relatados na tabela.
- Valores em R$ de 2025 pelos fatores de IPCA da série, aplicados ao ano do valor.
- Todo número foi lido na imagem da página.

**Cobertura.**
- 16 contratos legíveis: 9 da geração 2014–2015 e 7 da geração 2021–2022.
- Ilegíveis ou não localizados:
  - 2009–2011: os PDFs não trazem cronograma financeiro legível;
  - os emergenciais de 2019–2020: o 025/2019 está em resolução ilegível, e os demais não tiveram o cronograma localizado;
  - 2.1 e 3.1 de 2021: arquivos com camada de texto, não lidos nesta rodada.
- Por isso, não há pares contrato anterior → novo separando troca de renovação dentro da mesma geração. A Parte B é só descritiva.

| Geração | RH das eSF por equipe-mês (R$ de 2025) | Observação |
|---|---|---|
| 2014–2015 (8 contratos) | 100,5 a 104,8 mil | valor unitário tabelado e igual entre Viva Rio, Gnosis, IABAS e SPDM 5.3 (59.574,89 nominais em 2015) |
| 2015, SPDM 3.2 | 94,2 mil | única exceção, 6,6% abaixo da tabela |
| 2021, Viva Rio e IGEDES | 63,8 a 68,4 mil | |
| 2021, SPDM (3.3 e 5.3) | 49,8 a 50,5 mil | |
| 2022, SPDM (1.0 e 4.0) | 76,7 a 79,0 mil | modelo novo, com o RH de gestão das unidades em linha separada |

**Leitura.**
- **Em 2014–2015, o preço por equipe era tabelado pela SMS.**
  - A tabela de valores unitários por equipe (78.719,03 em 2014 e 82.654,99 em 2015 para o componente ESF) se repete nos contratos de quatro OS diferentes.
  - Isso inclui a troca de 2015 na AP 2.2.
  - Nessa geração, a troca não tinha como baratear a equipe: o preço não era objeto de disputa.
- **Em 2021–2022, os preços passam a diferir entre as OS.** A SPDM contratou o RH por equipe cerca de 25% abaixo da Viva Rio e da IGEDES no mesmo ano.
- **O RH contratado por equipe caiu em termos reais entre as gerações, de 22% a 51%.**
  - A queda atravessa a crise e a mudança dos modelos de contrato e de composição das equipes. O número de ACS por equipe em 2021 está [PENDENTE: conferir nos cronogramas e no dimensionamento].
  - Ela não pode ser atribuída à troca de gestor, que coincide com a mudança de geração.
- **Junto com a Parte A:**
  - o preço por equipe não foi um canal de economia da troca em 2014–2015, porque era tabelado;
  - a despesa realizada não mostra economia persistente depois das trocas.
  - O que mudou em 2021–2022 é que o preço passou a variar entre OS, o que abre esse canal daqui em diante.
- **Arquivos:**
  - `02. Resultados/B_preco_contratado_por_equipe.csv`
  - páginas lidas em `03. Paginas lidas (Parte B)`.
