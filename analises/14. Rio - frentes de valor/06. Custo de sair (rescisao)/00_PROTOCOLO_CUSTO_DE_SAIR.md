# PROTOCOLO PRÉ-REGISTRADO — MECANISMO "A RESCISÃO ZERA O CUSTO DE SAIR"

Frente: Rio, "por que saem". Registrado antes de cruzar a classificação de empregador, o tempo de casa no empregador, os meses pré-troca e os retornos com qualquer desfecho de saída.

## 1 Mecanismo e predições
Fora da troca, o celetista que pede demissão abre mão de três coisas: a multa de 40% do FGTS, o saque do FGTS e o seguro-desemprego. Também perde o aviso prévio, que é proporcional ao tempo de casa. Na troca de gestora, o empregador que sai rescinde todos sem justa causa. Com isso, sair passa a custar o mesmo que ficar. O mecanismo prevê:

- **P1 (contraste principal):** onde a troca de contrato de gestão **não** troca o empregador do profissional (mesma raiz de CNPJ antes e depois), não há rescisão, e o excesso de saída deve ser pequeno ou nulo. As explicações rivais (desorganização da gestão, mudança de gerente, incerteza do contrato) preveem excesso também nesses casos.
- **P2 (tempo de casa no empregador):** o custo abandonado cresce com o tempo no **empregador atual**, e não com o tempo na rede. O risco relativo da troca deve crescer com o tempo no empregador, mesmo controlando o tempo na rede.
- **P3 (espera):** se a troca é conhecida antes, quem já queria sair espera a rescisão. A saída nos meses −6 a −4 deve ficar **abaixo** da base. A incerteza (H4) preveria o contrário.
- **P4 (pausa paga pelo seguro):** entre os que saem na troca e somem de todo o cadastro do Rio, mais gente volta ao cadastro depois de alguns meses (duração típica do seguro) do que entre os que saem nos meses normais.

## 2 O que já era conhecido antes deste registro (declaração)
- O excesso por troca, das 20 trocas (PF_perfil_20_trocas.csv), inclusive que 3.3/2021, 5.2/2021 e 1.0/2022 não tiveram excesso.
- O bloco 1, com tempo na **rede** censurado em 2018-06: aumento de 14 a 17 pp em todas as faixas; risco relativo de 2,5 vezes com 12 meses ou mais contra 1,9 vez com menos de 6 meses; retorno à mesma unidade de 4%.
- O agregado pré-troca do Rio (P3 do estudo mensal), não significativo.
- **Classificação do empregador (descritiva, sem saídas), vista antes deste registro**, com a raiz modal do CNPJ empregador (EMP_RAIZ, tbCargaHoraria) por unidade em s−1 e s+6:
  - a troca 5.1/2020 (IPCEP → RioSaúde) manteve o empregador em 24 das 25 unidades (raiz 19402975 antes e depois);
  - também mantiveram o empregador unidades isoladas em 4.0/2019 (1), 3.1/2020 (2, FIOTEC), 3.3/2021 (1), 5.1/2021 (5) e 1.0/2022 (2);
  - nas demais, todas as unidades trocaram de empregador.

## 3 Dados
- **CNES-PF mensal do Rio (pasta 09):** saídas, base e retornos, com as mesmas definições dos blocos anteriores.
  - Médicos e enfermeiros da ESF (CBO 225142 e 223565), sem residentes (VINCULAC 05xx).
  - Saída é ausência da unidade em s+2 e s+3.
  - Base são os meses da AP sem troca em m−3..m+5.
- **tbCargaHoraria ESF, Rio (pasta 13/04, 2019-03 a 2024-12):** empregador (EMP_RAIZ; ausente = "PUBLICO") e tempo de casa.
  - Mesmos CBOs, sem 05xx.
  - A identificação de pessoa (CO_PROFISSIONAL_SUS) é diferente da do PF, por isso P2 usa só esta base, com a mesma definição de saída.

## 4 Testes
**R1 (P1, principal).**
- Classificação: a unidade × troca é "empregador mantido" se a raiz modal for a mesma em s−1 e em s+6 (todos os profissionais ESF da unidade); caso contrário, "empregador trocado".
- Desfecho: excesso_u = saída na troca − rotatividade de base da própria unidade (PF), pela mesma rotina da frente de violência, com estoque ≥ 3.
- Estimativas:
  - (a) excesso médio ponderado pelo estoque em cada grupo; diferença trocado − mantido; bootstrap por troca, 2.000 réplicas, semente 20261123;
  - (b) a mesma diferença com efeito fixo de troca, só nas trocas que têm os dois grupos.
- **Regra R-1:** P1 suportada se a diferença (a) for ≥ +6 pp, com IC 95% > 0, **e** o excesso dos mantidos for < metade do excesso dos trocados.
- Ressalva declarada: os mantidos vêm sobretudo de uma troca (5.1/2020). Por isso, (a) compara em grande parte entre trocas. (b) é a única comparação dentro do mesmo evento e tem poucos casos.

**R2 (P2).**
- Base: tbCargaHoraria Rio. Trocas com s0 ≥ 2020-03 (pelo menos 12 meses de histórico; 14 trocas).
- Tempo no empregador em s−1: meses consecutivos na ESF do Rio com a mesma raiz. Tempo na rede: meses consecutivos na ESF do Rio. Ambos são censurados em 2019-03.
- Faixas: 0-5, 6-11 e 12+ meses.
- Medidas: saída na troca, base da mesma AP e faixa, risco relativo (RR) e excesso em pp por faixa.
- **Regra R-2:** P2 suportada se RR(12+)/RR(0-5) ≥ 1,3, com IC 95% > 1 (bootstrap por troca), **e** se, entre quem tem 12+ meses na **rede**, o RR for maior com 12+ meses no empregador do que com menos de 12.
- Descritivo: o excesso em pp por faixa.

**R3 (P3).**
- PF: coortes da AP em s+k−1, para k = −6, −5, −4. Saída = ausência da unidade em s+k+2 e s+k+3, sempre antes de s.
- Média dos três k na troca menos a base da mesma AP; bootstrap por troca; só trocas com empregador trocado.
- **Regra R-3:** "espera" suportada se a diferença for ≤ −2 pp com IC 95% < 0. Se a diferença for ≥ +2 pp com IC > 0, há indício de H4 (incerteza).

**R4 (P4).**
- PF: entre os que saem da unidade e estão ausentes de **todo** o PF do Rio em s+3, mede-se o retorno a qualquer estabelecimento do Rio entre s+4 e s+12. Comparação troca × base (coortes de base com s ≤ 2022-09, para ter a janela completa).
- **Regra R-4:** "pausa paga" suportada se o retorno na troca menos o retorno na base for ≥ +5 pp, com IC 95% > 0.
- Descritivo: o mês do retorno.

## 5 Veredito do mecanismo
- **Consistente:** R-1 suportada e pelo menos uma entre R-2, R-3 e R-4 suportada.
- **Rejeitado na forma testada:** R-1 não suportada, isto é, os mantidos têm excesso parecido com o dos trocados.
- **Inconclusivo:** os demais casos.

## 6 Limitações declaradas
1. A rescisão não é observada; a mudança da raiz do CNPJ é um proxy. A sucessão trabalhista com novo CNPJ, mantendo o contrato, seria classificada como "trocado".
2. A raiz em s+6 usa a composição depois da troca (inclusive quem ficou). É um atributo da unidade e não da pessoa.
3. O caso 5.1/2020 também mudou a gestão (de IPCEP para RioSaúde) e ocorreu em jan/2020. Mas a mudança de gestão sem mudança de empregador é justamente o contraste desejado.
4. Há poucas trocas (14 a 20) e o tempo de casa é censurado.
5. As identificações de pessoa do PF e da tbCargaHoraria não são ligadas entre si.

## 7 Saídas
Somente agregados: CS_*.csv e RELATORIO_CUSTO_DE_SAIR.md.
