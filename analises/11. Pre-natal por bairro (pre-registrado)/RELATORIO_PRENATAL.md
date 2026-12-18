# Trocas de gestor e pré-natal das gestantes, por bairro de residência e mês

Pré-registro: `00_PRE_REGISTRO_PRENATAL.md` (00:38 UTC de 22/11/2026, md5 7a8a0a4c…).

## Dados montados
- Nascidos vivos de mães residentes no Rio, por bairro e mês, de jan/2010 a dez/2023: TabNet SINASC da Prefeitura, 168 meses × 2 tabelas (`02. Dados SINASC`).
- Painel: 26.687 bairro-meses com Y1 e 26.417 com Y2.
- Informação do mês de início do pré-natal: 53% em 2011 e entre 83% e 98% nos demais anos. Nenhum ano ficou abaixo do corte de 50%.
  - Em 2010 aparece 100% de preenchimento, o que é suspeito; registrado como ressalva.
- Unidades → bairro: 271 unidades com ESF, todas com bairro pelo CEP (ViaCEP). Sete nomes foram casados à mão (Maré, São Cristóvão, Santa Teresa, Recreio, Pilares, Ricardo de Albuquerque, Freguesia).
  - 262 unidades ficam no bairro da própria AP e entraram, cobrindo 107 bairros.
  - 9 unidades estão em bairro de outra AP e ficaram fora (regra operacional, declarada aqui).
- Perda de médicos e enfermeiros por bairro em cada troca (do mês anterior a dois meses depois): 25 trocas e 216 bairros-troca.
  - Média de 12% a 43% por troca.
  - Desvio-padrão de 15,5 p.p. entre bairros da mesma troca.

## P-1: gestações que atravessam uma troca (critério NÃO cumprido)

| Desfecho | Coeficiente (p.p.) | EP | p (WCR, 10 APs) |
|---|---|---|---|
| Y1: 7+ consultas | +1,33 | 0,89 | 0,17 |
| Y1, trocas de 2011–2015 | −0,06 | 1,69 | 0,97 |
| Y1, trocas de 2019–2022 | +1,77 | 0,67 | 0,04 |
| Y2: início no 1º trimestre | +1,13 | 0,44 | 0,04 |
| Y2, trocas de 2011–2015 | +2,12 | 1,25 | 0,12 |
| Y2, trocas de 2019–2022 | +0,86 | 0,40 | 0,09 |

- **Não há piora.** O intervalo de 95% de Y1 vai de −0,4 a +3,1 p.p. Uma queda maior que meio ponto fica descartada.
- **O perfil é plano.** No event study por trimestre (descritivo), os coeficientes ficam entre +0,8 e +1,7 de 12 meses antes até 21 meses depois da troca.
  - O nível das APs perto das trocas é um pouco mais alto que fora da janela, mas não muda com a troca.
  - Os coeficientes positivos refletem esse nível, não uma melhora causada pela troca.

## P-2: dose dentro da AP, efeito por 10 p.p. de perda (critério NÃO cumprido)

| Desfecho | Regressor | Coeficiente | EP | p (bairro, 104) | p (AP, 10) |
|---|---|---|---|---|---|
| Y1 | dose × gestação após a troca | −0,55 | 0,35 | 0,17 | 0,83 |
| Y1 | pré-tendência (antes da troca) | −0,86 | 0,39 | 0,03 | 0,66 |
| Y2 | dose × gestação após a troca | −0,59 | 0,19 | 0,003 | 0,12 |
| Y2 | pré-tendência | −0,21 | 0,18 | 0,30 | 0,11 |

- **Y1:** o sinal negativo existe, mas a pré-tendência é maior. Bairros que perderam mais equipe já tinham pré-natal pior antes da troca. É seleção, não efeito.
- **Y2 (secundário):** cada 10 p.p. de perda reduz em 0,6 p.p. o início do pré-natal no 1º trimestre, sem pré-tendência pelo agrupamento por bairro.
  - Não resiste ao agrupamento por AP (p 0,12).
  - Para uma perda típica (1 desvio-padrão, 15 p.p.), o efeito é de cerca de −0,9 p.p.
  - Sinal sugestivo e pequeno, a confirmar.

## Leitura
- A perda de profissionais nas trocas não chegou de forma mensurável à quantidade de pré-natal das gestantes residentes.
  - Possíveis explicações: a reposição rápida (vacância médica fechada em até 3 meses) e a enfermagem, que não teve vacância.
- O único sinal é no início precoce do pré-natal e depende da forma de agrupar.
- **Limites:**
  - bairro de residência não é o território da equipe;
  - o número de consultas mede quantidade, não continuidade com o mesmo profissional;
  - as trocas de 2019–2022 coincidem com a pandemia.

## Arquivos
- Scripts: `01_baixar_sinasc_tabnet.py`, `02_unidades_bairro.py`, `03_painel.py` e `04_estimacao.py`.
- Resultados:
  - `painel_bairro_mes.csv`
  - `dose_bairro_troca.csv`
  - `unidades_bairro.csv`
  - `P1_resultados.csv`
  - `P2_resultados.csv`
