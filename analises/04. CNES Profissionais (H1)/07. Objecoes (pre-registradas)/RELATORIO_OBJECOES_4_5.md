# Relatório das objeções 4 e 5 (H1), com critérios pré-registrados

Pré-registro: `01_PRE_REGISTRO_ITENS_4_5.md`, gravado em 20/11/2026 22:52 UTC (md5 889b7e63e570ac972fc491a8cb5c6c22, conferido antes do relatório).
Scripts: 35 (T4a), 36 (T4b), 37 (T4c) e 38 (T4d, T5a, T5b). O T5c é busca documental.
Modelo padrão M2: efeitos fixos de AP e de ano, controle var_estoque, EP agrupado por AP (10 clusters), p-valor por wild cluster bootstrap restrito (Webb, 9.999 réplicas).
Todo resultado está relatado, cumprindo ou não o critério. Análises fora do pré-registro estão marcadas como **[exploratório]**.

## Resumo

| Teste | Pergunta | Resultado | Leitura registrada |
|---|---|---|---|
| T4a | A troca traz entrantes menos experientes? | +1,84 p.p. de novatos na ESF (p = 0,46) | Sem evidência de reposição com menos experiência |
| T4b | A troca destrói tempo de casa? | k0: −0,33 ano (p = 0,002); −11,7 p.p. com 3+ anos (p = 0,001) | **Sim**; recupera em dois anos (razão k+2/k0 de 0,11 e −0,03) |
| T4c | A troca deixa equipes sem médico? | +6,3 p.p. de equipes descobertas (p = 0,14) | Não confirmado |
| T4d | Quem sai na troca volta mais à ESF depois? | +2,7 p.p. (p = 0,057) | Não significativo a 5%: a perda da B6 é tratada como líquida |
| T5a | Quem atravessa a troca fica no ano seguinte? | +7,3 p.p. (p = 0,002) | Absorção durável (critério: coeficiente ≥ −3) |
| T5b | Quem fica muda de vínculo? | RioSaúde 2020: 42,8% passaram de intermediado por OS a empregatício, contra 0,05% sem troca | Compatível com contratação direta (≥ 20 p.p.) |
| T5c | Há documento da absorção? | Sim: admissão direta dos funcionários da Viva Rio pela RioSaúde nas APs 2.1, 3.1 e 3.3 (fev/2020) | Evidência qualitativa |

## Objeção 4: "a reposição é rápida e equivalente"

### T4a Experiência de quem entra

Amostra principal: ano ≥ 2013, 130 células AP × transição, 22 trocas.

| Desfecho | Coef. troca | EP | p |
|---|---|---|---|
| % de entrantes sem dezembro anterior na ESF do Rio (principal) | +1,84 | 2,15 | 0,46 |
| % de entrantes sem dezembro anterior no cadastro PF do Rio | +0,58 | 2,14 | 0,81 |
| Média de dezembros anteriores na ESF do Rio | −0,05 | 0,12 | 0,68 |
| Sensibilidade: ano ≥ 2011 (principal) | +1,95 | 1,97 | 0,48 |
| Sensibilidade: médicos | +2,38 | 2,71 | 0,49 |
| Sensibilidade: enfermeiros | −0,21 | 3,97 | 0,95 |

O critério não foi cumprido. Leitura registrada: não há evidência de que a reposição seja feita com profissionais menos experientes na ESF, e o custo fica na ruptura do vínculo com a unidade.
As médias brutas das células com troca têm menos novatos (40,8% contra 49,8%), porque as trocas se concentram em anos em que a rede já era madura. Os efeitos de ano absorvem essa diferença.

### T4b Tempo de casa acumulado no estoque de dez/t+1

Event study k = −2 a +2, ano ≥ 2013, 130 células.

| k | Tempo médio de casa (anos; média de referência 2,64) | % com 3 anos ou mais (média de referência 39,5) |
|---|---|---|
| −2 | +0,02 (p = 0,83) | −4,04 (p = 0,16) |
| −1 | −0,07 (p = 0,57) | **−4,33 (p = 0,011)** |
| 0 | **−0,33 (p = 0,002)** | **−11,69 (p = 0,001)** |
| +1 | −0,11 (p = 0,20) | −4,26 (p = 0,07) |
| +2 | −0,04 (p = 0,57) | +0,32 (p = 0,85) |

O critério foi cumprido: a troca destrói tempo de casa acumulado.
- O tempo médio cai 12% da média, e a parcela com 3 anos ou mais na unidade cai 11,7 p.p.
- Pela regra registrada (k+2/k0 < 0,5), recupera em dois anos: as razões são 0,11 e −0,03.
- **Ponto a declarar:** em "% com 3 anos ou mais" há queda já em k = −1 (−4,3 p.p., p = 0,011). Isso não estava previsto. Uma leitura possível é que as trocas em sequência (várias APs trocaram em 2019, 2020 e 2021) contaminam o ano anterior, mas isso não foi testado. Na média do tempo de casa não há tendência prévia (k = −1: −0,07, p = 0,57).

### T4c Equipes sem médico

% de equipes descobertas = soma, por unidade, de max(0, equipes − médicos), dividida pelas equipes da AP. Os resultados abaixo seguem a regra registrada (células com ≥ 30 equipes), com 143 células e 21 trocas em k0.

| Desfecho | Especificação | k0 | k+1 |
|---|---|---|---|
| % descobertas (pessoas; média sem troca 5,3) | com var. de equipes (registrada) | +6,32 (p = 0,14) | +4,59 (p = 0,28) |
| % descobertas (pessoas) | sem controle | +6,52 (p = 0,14) | +4,74 (p = 0,28) |
| % descobertas (carga horária; média 8,9) | com var. de equipes | +7,43 (p = 0,14) | +4,40 (p = 0,39) |

O critério não foi cumprido. O ponto estimado é grande (o dobro da média), mas impreciso.
- **Transparência:** a primeira rodada foi feita sem aplicar a regra de ≥ 30 equipes, com 150 células. Deu +5,82 (p = 0,08). Foi refeita com a regra, e as duas estão no CSV. A versão válida é a registrada.

### T4d Perda líquida: quem saiu volta à ESF em t+2?

107 células com ≥ 30 saídas da ESF, 20 trocas.
- Coeficiente da troca +2,69 p.p. (EP 1,21; p = 0,057).
- Médias: 9,9% voltam sem troca e 14,1% com troca.

O critério não foi cumprido a 5%. Leitura registrada: quem sai da ESF na troca não volta mais do que quem sai em outros anos, e a perda da B6 é tratada como líquida.
- **[exploratório]** Se o ponto estimado fosse tomado como verdadeiro: as transições com troca tiveram 1.634 saídas da ESF (até 2024), e 2,7 p.p. a mais de retorno equivalem a cerca de 44 profissionais. Os cerca de 343 que deixaram a ESF na B6 ficariam perto de 300. A ordem de grandeza não muda.

### Síntese da objeção 4

- A reposição não é feita com novatos (T4a).
- Não há evidência firme de equipes sem médico (T4c) nem de que a perda seja temporária (T4d).
- O custo mensurável é a perda de tempo de casa: cerca de 12% do tempo médio e 12 p.p. dos profissionais com 3 anos ou mais na unidade, com recuperação em cerca de dois anos (T4b).
- Em termos substantivos, a troca troca profissionais experientes por outros também com experiência na rede, mas novos naquela unidade e naquele território.

## Objeção 5: "absorver a equipe é recomendação sem evidência"

### T5a Durabilidade da absorção

População: vínculos que ficaram na unidade em t → t+1. O desfecho é ficar de novo em t+1 → t+2. 130 células, 22 trocas. 313 de 18.216 vínculos sem linha em t+1 → t+2 (viraram residentes) foram excluídos.

| Regressor | Coef. | EP | p |
|---|---|---|---|
| Troca em t → t+1 (interesse) | **+7,29** | 1,34 | 0,002 |
| Troca em t+1 → t+2 (controle) | −8,92 | 2,78 | 0,007 |

Média sem troca: 69,5%.
- Critério registrado (coeficiente ≥ −3): absorção durável. Quem atravessa a troca fica no ano seguinte tanto quanto, ou mais que, os demais.
- O controle repete o efeito principal da H1 (−8,9), o que reforça a consistência da base.
- **Limite a declarar:** quem atravessa uma troca é um grupo selecionado, provavelmente o mais ligado à unidade. O +7,3 não mostra que a absorção cause retenção. Mostra que a permanência de quem foi absorvido não é frágil.

### T5b Mudança de vínculo de quem fica (descritivo)

| Grupo | Ficaram | Mudou o código de vínculo | Mudou o tipo | Passou de intermediado por OS a empregatício |
|---|---|---|---|---|
| Sem troca | 17.459 | 11,1% | 10,3% | 0,05% |
| Demais trocas | 1.918 | 30,1% | 29,1% | 0,10% |
| Trocas para a RioSaúde em 2020 | 470 | 44,0% | 43,4% | **42,8%** |

A leitura registrada (≥ 20 p.p.) é de padrão compatível com contratação direta da equipe pelo novo gestor. A média esconde uma divisão:

| AP (2020) | Quem ficou | Passou a empregatício |
|---|---|---|
| 2.1 | 53 | 100% |
| 3.1 | 187 | 79% |
| 5.1 | 111 | 0% |
| 5.2 | 119 | 0% |

**[exploratório]** Nas demais trocas também há migração de vínculo de quem fica, sempre na direção do modelo do novo gestor:
- 5.3/2020: intermediado → autônomo (97 de 101);
- 5.3/2021: autônomo → intermediado;
- 2.2/2015: autônomo → intermediado;
- 1.0/2013: empregatício → autônomo;
- 2.1/2021 e 3.1/2021 (saída da RioSaúde): empregatício → intermediado.

Ou seja, quem fica é recontratado pelo novo gestor. Absorção de fato acontece, ainda que não esteja nos contratos codificados.

### T5c Evidência documental (RioSaúde, 2020)

- **RioSaúde, nota de 07/02/2020:** a empresa iniciaria em 11/02 a admissão direta dos funcionários da OS Viva Rio que optassem por continuar nas unidades de atenção primária da Zona Sul, da Leopoldina e de Madureira, até 20/02, no Hospital Municipal Ronaldo Gazolla.
  - Essas regiões correspondem às APs 2.1, 3.1 e 3.3.
  - A página oficial (rio.rj.gov.br/web/riosaude, id 10915693) entra em redirecionamento contínuo. O conteúdo foi lido no trecho indexado pela busca. [PENDENTE: obter cópia íntegra ou o ato correspondente no D.O. Rio]
- **Defensoria Pública do RJ, 09/03/2020:**
  - pelo menos 6.958 funcionários da Viva Rio foram demitidos com o fim do contrato em 20/02/2020;
  - não foi cumprido o compromisso de convocar concursados e fazer contratações emergenciais até essa data;
  - havia déficit de 2.547 profissionais na rede;
  - a SMS informou 4.411 contratados até 20/02, sem especificar o empregador.
- **Edital RioSaúde nº 021/2020 (D.O. Rio, 28/02/2020, ESF nas CAPs 2.1, 3.1 ou 3.3):**
  - requisito obrigatório de experiência comprovada na ESF e de rescisão contratual oficializada em fevereiro de 2020 nas APs 2.1, 3.1 e 3.3;
  - é uma seleção restrita aos desligados da Viva Rio, o que confirma a absorção por seleção dirigida;
  - o trecho localizado é de vagas com registro no CRF (farmacêuticos). [PENDENTE: verificar se há editais equivalentes para médicos e enfermeiros]
- **Editais RioSaúde de 2020 para a ESF** (por exemplo, nº 094/2020): seleção em caráter estritamente emergencial e temporário, por tempo determinado.
- **Levantado antes da queda de conexão, não reconfirmado nesta rodada:**
  - Agência Brasil (20/01/2020): funcionários da Viva Rio em aviso prévio;
  - Diário do Rio (27/02/2020): médicos que não mantiveram o contrato por salário menor, e 60% das vagas desocupadas nas unidades das zonas Norte e Sul, em fala atribuída a Daniel Soranz.
  - A notícia da Agência Brasil de 21/01/2020 (liminar contra a demissão de 5.300 funcionários) foi reconfirmada. [PENDENTE: reconfirmar a matéria do Diário do Rio antes de citá-la no texto]
- **Coerência com o CNES:**
  - dez/2020: 100% do estoque da 2.1 empregatício, 87,6% na 3.1 e 25,5% na 3.3;
  - 5.1 e 5.2 sem mudança (a nota não cita a Zona Oeste);
  - a 3.3 entra como troca só na variante R1 (21/02/2020), o que coincide com a data do fim do contrato.

### [exploratório] O que aconteceu onde a absorção foi oferecida

| AP | Ano | Permanência na unidade | Média da AP sem troca |
|---|---|---|---|
| 2.1 | 2020 | 47,3% | 61,2% |
| 3.1 | 2020 | 49,4% | 61,6% |
| 3.3 | 2020 | 42,5% | 61,2% |
| 5.1 | 2020 (sem migração) | 55,7% | 62,2% |
| 5.2 | 2020 (sem migração) | 49,4% | 64,1% |

Nas três APs com admissão direta documentada, a permanência ficou de 12 a 19 p.p. abaixo da média da AP. Não foi melhor que nas APs sem migração. Em 2021, a 2.1 e a 3.1 trocaram de novo (RioSaúde para OS) e tiveram 46,1% e 53,0%.
São três casos, em ano de pandemia e após demissão em massa, então isso não é teste causal. O episódio de 2020 mostra, porém, que oferecer a admissão direta em meio a uma ruptura (aviso prévio, demissões, contrato temporário) não evitou a perda de cerca de metade da equipe.

### Síntese da objeção 5

- A absorção existe: é documentada em 2020 e visível no CNES em várias trocas.
- Quem é absorvido fica (T5a).
- Mas a evidência disponível não sustenta que oferecer absorção, sozinha, reduza a perda. O caso documentado teve perda tão alta quanto os demais.
- A recomendação deve ser reformulada:
  - de "absorver a equipe" para "evitar trocas e, quando forem inevitáveis, preservar a continuidade do emprego";
  - a parte "sem demissão prévia nem contratação temporária" é hipótese compatível com o caso de 2020, não resultado testado.
