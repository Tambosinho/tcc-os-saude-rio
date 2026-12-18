# Relatório: capacidade, tipo de vínculo e desenho da transição (07_PRE_REGISTRO_MECANISMOS.md)

- **Pré-registro:** md5 f17c43c8…, 22/11/2026 12:56 UTC.
- **Scripts:** 22_mecanismos_dados.py, 23_mecanismos_testes.py (M1, M2a, M2b), 24_desenho_transicao.py (M3).
- **Exploratório (não registrado):** 24b_destino_D1_exploratorio.py.
- **Resultados:** 03. Resultados/MC_*.csv.
- **Desenho comum:** amostras da bateria (blocos de 3 ou mais, fora do Rio, 2019-2022); efeitos fixos de unidade e de mês; peso igual ao estoque em t−1; erro agrupado por município.
- **Como ler os coeficientes:**
  - J: meses 0 a +2;
  - B+: meses +3 a +12;
  - pp: pontos percentuais por mês.

## M1. A troca reduz a capacidade da unidade? Não. Ela troca as pessoas.

| Tipo | Unidades | J em ln(estoque) | B+ em ln(estoque) | J em entradas (pp/mês) |
|---|---|---|---|---|
| T→T | 235 | −0,036 (p 0,59) | −0,029 (p 0,29) | +7,28 (p < 0,001) |
| P→T | 1.031 | −0,011 (p 0,84) | +0,006 (p 0,92) | +8,61 (p < 0,001) |
| T→P | 537 | −0,008 (p 0,80) | +0,022 (p 0,38) | +10,40 (p < 0,001) |
| T→T SFL→SFL | 147 | −0,105 (p 0,14) | −0,043 (p 0,20) | +4,85 (p 0,03) |

- **Critério "queda persistente de capacidade"** (B+ < 0 com p < 0,05): não cumprido em nenhum tipo.
- **Critério "rotatividade com reposição"** (J em entradas > 0 com p < 0,05): cumprido nos quatro.
- **Leitura:** o número de profissionais da unidade se mantém, porque as saídas extras são repostas por entradas no mesmo trimestre. O custo da troca é de continuidade (quem atende), não de quantidade (quantos atendem).
- **Ressalva:** ln(estoque) exclui cerca de 0,46% das linhas, que têm estoque zero no mês. A queda de capacidade nesses meses não é medida aqui.

## M2a. A troca reduz a proporção de vínculos protegidos? Não detectado.

| Tipo | B+ na proporção de vínculos protegidos (pp) | p |
|---|---|---|
| T→T | +3,84 | 0,095 |
| P→T | −1,60 | 0,63 |
| T→P | −2,64 | 0,25 |
| T→T SFL→SFL | +4,66 | 0,091 |

O critério (B+ < 0 com p < 0,05) não foi cumprido. Os dados não sustentam a tese de que a troca precariza o vínculo.

## M2b. Quem sai, segundo o vínculo em t−1 (protegido contra sem vínculo empregatício)

| Tipo | J dos sem vínculo empregatício | J protegido − sem vínculo | Estoque em k−1 (protegido / sem vínculo) |
|---|---|---|---|
| T→T | +4,77 (p 0,16) | −2,01 (p 0,57) | 569 / 254 |
| P→T | +0,47 (p 0,64) | **+7,15 (p 0,008)** | 753 / 141 |
| T→P | **+17,59 (p < 0,001)** | **−14,70 (p 0,003)** | 372 / 172 |
| T→T SFL→SFL | +4,18 (p 0,10) | −0,94 (p 0,81) | 406 / 155 |

- **Leitura:** a saída se concentra no tipo de vínculo que o empregador que sai usava.
  - Quando o município terceiriza (P→T), saem mais os protegidos, isto é, servidores e celetistas do município.
  - Quando o município retoma (T→P), saem os sem vínculo empregatício (autônomos e cooperados da entidade).
- **Na troca entre terceiros (T→T):** protegidos e sem vínculo saem em proporção parecida. O vínculo celetista com a entidade antiga não segura o profissional quando o empregador muda, o que reforça que a continuidade depende do que o contrato prevê para a equipe (absorção), não da forma do vínculo.
- **Ressalva:** o estoque de sem vínculo em T→T é pequeno (254), e o poder estatístico é baixo.

## M3. Desenho da transição (associação; variáveis medidas em k−1)

Prevalência das variáveis:
- **D0** (proporção da equipe com o empregador A): T→T 0,72; P→T 0,93; T→P 0,53.
- **D1** (B já atua no município): T→T 0,59; P→T 0,57; T→P 1,00.
- **D2** (B já está na unidade): T→T 0,21; P→T 0,19; T→P 0,96.

Interações com J, centradas na média, testadas uma de cada vez:

| Interação | Só T→T | Três tipos, interação comum |
|---|---|---|
| J×D0 (exposição) | −8,79 (p 0,25) | −6,57 (p 0,11) |
| J×D1 (entrante conhecido) | +3,45 (p 0,16) | **+3,98 (p 0,003)** |
| J×D2 (convivência) | +5,65 (p 0,09) | **+3,39 (p 0,03)** |

- **D0:** a hipótese não foi cumprida e o sinal é contrário ao esperado.
- **Modelo conjunto (três tipos):** só J×D1 se mantém: +3,19 (p 0,02); J×D2 cai para +1,15 (p 0,46).
- **Leitura:** nem a entrada gradual nem o entrante que já atua no município reduzem as saídas. A associação vai no sentido oposto. Uma interpretação possível é que a entidade que já atua na rede tem equipe própria para alocar e remaneja pessoas.
- **Exploratório, não pré-registrado:** das cerca de +4 pp extras associadas a D1, +2,36 pp (p 0,006) são saídas para outra unidade de ESF do mesmo município; para fora da ESF são +1,43 (p 0,08). Com o entrante conhecido, parte da saída extra é remanejamento dentro da rede. O profissional permanece no sistema, mas o vínculo da equipe com o território se rompe.
- **É associação:** municípios em que o entrante já atua podem diferir de outras formas.

## Síntese para o argumento

1. O custo da troca é de continuidade, não de capacidade. A equipe é reposta em cerca de três meses, mas por outras pessoas.
2. A troca não precariza o vínculo de forma detectável. O problema não é a forma do contrato de trabalho.
3. Sai quem tinha o tipo de vínculo do empregador que sai. Entre terceiros, até celetistas saem, então só a cláusula de absorção protege a continuidade.
4. "Gradualismo" e "entrante conhecido" não substituem a absorção. Associam-se a mais saídas, parte delas remanejamento dentro da rede.
