# Em que mês as equipes saem? CNES-Profissionais mensal em torno das trocas de gestor

**Registros prévios:**
- `00_PRE_REGISTRO_MENSAL.md`: 21/11/2026, 14:44 UTC, md5 4ecfd2ae052efd4fdf10597768d4b4be.
- `01_ADENDO_VACANCIA.md`: 14:53 UTC, md5 7c404effd10848f139641aa4ee7b154b, gravado depois dos resultados de y1 a y4 e antes de y5 a y7.

**Dados:**
- CNES-PF de jun/2018 a jun/2023 (61 meses), município do Rio, baixados do FTP do DATASUS em 21/11/2026.
- Extraídos sem nome nem CNS. A extração de dez/2019 é idêntica ao extrato anual usado na H1 (156.227 vínculos, nenhuma diferença).

**Painel:** 10 APs × 59 meses (590 observações) e 20 trocas com início entre jul/2019 e jun/2022.

**Modelo:**
- Efeitos fixos de AP e de mês-calendário.
- Erro-padrão agrupado por AP; p-valor por wild cluster bootstrap restrito (Webb, 9.999 réplicas).

## Resultados pré-registrados

A taxa média de saída da unidade é de 5,0% dos vínculos por mês, nos meses a mais de 12 meses de distância de qualquer troca.

| Desfecho | Janela J (meses 0 a +2) | Pré-troca P3 (meses −3 a −1) | Critério |
|---|---|---|---|
| y1 saída da unidade | **+4,87 p.p./mês** (EP 0,86; p = 0,003) | +0,46 (p = 0,51) | C1 cumprido; C2: sem antecipação |
| y2 saída da ESF do Rio | **+2,72** (EP 0,47; p = 0,003) | +0,06 (p = 0,87) | relatado |
| y3 mudança de vínculo de quem fica | **+4,36** (EP 1,71; p = 0,014) | −0,58 (p = 0,62) | C4 cumprido |
| y4 placebo: unidades públicas sem ESF, mesma AP | −0,35 (EP 0,23; p = 0,18) | −0,18 | C5 cumprido |

**Mês a mês, saída da unidade (y1):**

| Mês | −3 | −2 | −1 | 0 | +1 | +2 | +3 |
|---|---|---|---|---|---|---|---|
| p.p. | +0,1 | +0,9 | +0,8 | **+8,9** (p = 0,012) | **+4,1** (p = 0,011) | +2,1 (p = 0,06) | +1,5 (p = 0,13) |

No mês da troca, a taxa de saída quase triplica: de 5,0% para cerca de 13,9% do quadro.

**Mês a mês, mudança de vínculo de quem fica (y3):**
- mês 0: +7,9 (p = 0,10);
- mês +1: +5,3 (p = 0,14);
- os demais meses ficam perto de zero.

**C3 (descritivo):** 3 × 4,87 / 8,2 = 1,78. O excesso de saídas na janela supera a perda anual líquida medida entre dezembros. As duas medidas não são equivalentes: a mensal conta também quem entrou depois de dezembro e saiu na troca. A leitura é que **toda a perda anual cabe na janela da troca**.

**Sensibilidades (efeito na janela J para y1):**

| Variante | J | P3 |
|---|---|---|
| Sem as trocas de 2019 com corte | +3,82 (p = 0,011) | +0,25 (p = 0,83) |
| Ausência exigida só em t | +4,92 (p = 0,003) | +0,43 (p = 0,56) |
| Variante R1 (inclui AP 3.3, fev/2020) | +5,27 (p = 0,001) | +0,50 (p = 0,49) |

## Adendo 1: vacância

| Desfecho (índice, base jul/2018–jun/2019 = 100) | J (0 a +2) | J2 (+3 a +6) | P3 |
|---|---|---|---|
| y5 horas de médicos ESF | **−5,64** (EP 2,24; p = 0,034) | +1,47 (p = 0,58) | −2,32 (p = 0,53) |
| y6 horas de enfermeiros ESF | +1,14 (p = 0,51) | +2,58 (p = 0,31) | −1,56 (p = 0,39) |
| y7 vínculos de médicos ESF | **−5,71** (EP 2,17; p = 0,044) | +2,40 (p = 0,36) | −1,58 (p = 0,73) |

- **V1 cumprido:** a troca abre uma vacância temporária de cerca de 6% das horas médicas.
- **V2 cumprido:** a vacância se fecha em até três meses.
- A enfermagem é reposta sem lacuna mensurável.

## O que isso acrescenta à tese

- **Momento do efeito.** A perda de permanência acontece no mês da troca e nos dois seguintes, e não antes. Isso afasta a leitura de que as APs já vinham perdendo profissionais e reforça que o mecanismo é a mudança de empregador.
- **Mecanismo de recontratação.** No mesmo mês, quem fica muda de tipo de vínculo: é recontratado pela nova gestora.
- **Especificidade.** Os profissionais de unidades públicas sem ESF da mesma AP não saem mais nesses meses.
- **Custo de reposição.** Há uma vacância curta de horas médicas, de cerca de 6% por até três meses. Isso completa o resultado anual de tempo de casa (T4b) e qualifica o teste anual de equipes sem médico (T4c), que tinha sido impreciso.

**Figura:** `04. Figuras/Figura M-1 - saidas mensais em torno das trocas.png`. O painel (a) mostra a saída da unidade e o painel (b) a mudança de vínculo de quem fica, ambos com IC de 95%.

## Adendo 2: trocas de 2011 a 2015 (registrado às 14:56 UTC, antes do download de 2009 a 2016)

**Dados:**
- CNES-PF mensal de dez/2009 a fev/2016 (75 meses).
- Cinco trocas, com os meses de evento: 1.0 em out/2011, 2.2 e 4.0 em fev/2011, 1.0 em nov/2013 e 2.2 em jan/2015.

**[desvio operacional, declarado]**
- Os dois códigos de CBO de ESF (o de 2010 e o de 2011 em diante) foram aceitos em todos os meses. Sem isso, a troca de codificação entre 2010 e 2011 apareceria como saída em massa.
- Células AP-mês com menos de 10 vínculos ficaram fora, porque em 2010 várias APs ainda implantavam a ESF.

| | J (0 a +2) | P3 (−3 a −1) |
|---|---|---|
| y1 saída da unidade | +0,36 (EP 0,77; p = 0,69) | −4,49 (p = 0,056) |
| y3 mudança de vínculo de quem fica | +3,46 (EP 2,62; p = 0,37) | |

- A diferença mínima detectável de J é de 2,4 p.p. Um efeito do tamanho do observado em 2019-2022 (4,9) teria sido detectado.
- **[exploratório]** Ponderando pelo estoque: J = +0,99 (não significativo).
- **[exploratório] Excesso de saídas na janela, troca a troca:**
  - mediana de +2,0 p.p. nas trocas de 2011-2015, contra +4,0 nas de 2019-2022;
  - nas de 2011, as APs 2.2 e 4.0 tinham só 16 a 19 profissionais na janela.
  - Detalhes em `A2_exploratorio_por_troca.csv`.

**Critério A2-1 não cumprido.** A concentração de saídas no mês da troca é um traço das trocas de 2019 a 2022, inclusive sem as três de 2019 com corte (J = +3,82; p = 0,011). Ela não aparece nas cinco trocas de 2011 a 2015.

**Explicações possíveis, não testadas:**
- em 2011, a ESF ainda estava em implantação e as transições do CIAP ocorreram sob intervenção judicial, com transferência dos contratos à nova OS;
- as trocas de 2013 e 2015 foram sucessões ao fim do prazo, já com a cláusula de provisão rescisória.

**Implicação para a redação da tese:** a frase "toda troca custa" precisa ser qualificada. A evidência mensal sustenta o custo para as trocas de 2019 a 2022, período de crise, de contratos emergenciais e de passagens à RioSaúde e de volta às OS. Para as trocas anteriores, a evidência anual é mais fraca: a variante R3, sem 2011, dá −9,11 contra −8,24 com todas.

## Adendo 3: permutação das datas de troca (registrado às 15:09 UTC, antes de rodar)

- **Desenho:** 2.000 permutações. Cada AP recebeu o mesmo número de trocas que teve de fato, em meses sorteados entre jul/2019 e jun/2022. O coeficiente de J (y1) foi recalculado em cada uma.
- **Observado:** +4,87. Nas permutações, o intervalo de 2,5% a 97,5% vai de −1,54 a +1,46, com mediana de −0,11.
- **p de permutação < 0,0005:** nenhuma das 2.000 atingiu o valor observado.
- **Critério P1 cumprido:** a concentração na janela fica fora da distribuição de datas sorteadas.
- **Arquivos:** `P_permutacao_mensal.csv` e `P_permutacao_resumo.csv`.

## Adendo 4: rescisão e recontratação em bloco na troca de 2013 da AP 1.0 (registrado às 22:41 UTC, antes de rodar)

**Pergunta.** Na troca de 01/11/2013 na AP 1.0, a OS que saiu demitiu e a que entrou recontratou os mesmos profissionais, nas mesmas unidades?

**Critério B-1 não cumprido.**

| Medida (meses 0 a +2) | AP 1.0, nov/2013 a jan/2014 | Média das janelas limpas | p empírico |
|---|---|---|---|
| y3: mudança do tipo de vínculo (2 dígitos), principal | 0,31% | 3,28% | 0,50 |
| y3b: mudança do código completo (6 dígitos) | 0,31% | 3,36% | 0,56 |
| y5: lacuna de um mês | 0,00% | 0,11% | 1,00 |

- **Os códigos de vínculo não mudaram com a troca.** Distribuição dos médicos e enfermeiros da ESF na AP 1.0:
  - out/2013: 102 com código 020100, 10 com 010300 e 2 com 010100;
  - fev/2014: 104, 11 e 2, respectivamente.

  O significado de cada código no dicionário do CNES está [PENDENTE: conferir].
- **Leitura.** A troca de 2013 não deixou marca administrativa no cadastro. Ninguém mudou de tipo de vínculo e não houve lacuna de recadastramento.
- **Isso não refuta a hipótese de bloco,** como previsto no registro. Uma recontratação de OS para OS, no mesmo tipo de vínculo, mantém o mesmo código.
- **Diferença em relação a 2019–2022.** Lá, a mudança de vínculo de quem fica veio sobretudo das passagens à RioSaúde (OS → vínculo empregatício, objeção 5). Em 2013, a passagem foi entre OSs.
- **Descritivo das outras trocas de 2011–2015:**
  - 2.2/2015: y3 de 21,3% na janela, contra 5,3% nas janelas limpas (p 0,14);
  - 4.0/2011: y5 de 1,6%, acima de todas as 45 janelas limpas (exploratório, uma só troca);
  - 1.0/2011 e 2.2/2011: nada.
- **Arquivos:** script `08_bloco_2013.py`; resultados `B4_painel_bloco_2010_2016.csv` e `B4_resultados_bloco.csv`.
