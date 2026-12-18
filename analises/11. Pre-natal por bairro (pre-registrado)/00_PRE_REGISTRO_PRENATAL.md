# Pré-registro: trocas de gestor e pré-natal das gestantes, por bairro de residência e mês

Registrado em 22/11/2026, antes de baixar os dados de nascimento por bairro e antes de calcular a perda de profissionais por unidade.
Já visto: a estrutura do TabNet SINASC da Prefeitura (variáveis, códigos, a lista de bairros com a AP e um teste de uma consulta de mar/2019),
os CEPs das unidades no CNES e um teste do ViaCEP. Nenhum desfecho foi cruzado com trocas.
Já conhecido de análises anteriores: a troca reduz a permanência das equipes (anual e mensal); a ICSAP por AP não muda depois das trocas.
Todo resultado será relatado. O que não estiver aqui será rotulado como exploratório.

## Dados
- Nascidos vivos de mães residentes no Rio, por bairro de residência e mês de nascimento, jan/2010 a dez/2023 (TabNet SINASC, tabnet.rio.rj.gov.br),
  cruzados com consultas de pré-natal (Nenhuma, 1-3, 4-6, 7+) e com o mês de início do pré-natal.
- Bairro → AP pela própria hierarquia AP/RA/bairro do TabNet.
- Unidades com ESF → bairro pelo CEP do CNES (ViaCEP), com casamento de nomes normalizados e revisão manual dos que não casarem; unidade sem casamento sai (relatada).

## Desfechos (bairro-mês)
- Y1 (principal): % de nascidos com 7 ou mais consultas, entre os com número de consultas informado.
- Y2: % com início do pré-natal nos três primeiros meses de gestação, entre os com mês de início informado (anos sem a variável preenchida ficam fora de Y2).

## Teste P-1: a gestação que atravessa uma troca tem pré-natal pior? (variação por AP e momento)
- Exposição: nascimento no mês t em bairro da AP a, com troca de gestor na AP a no mês de evento m0 (lista base de comum.trocas()) e k = t − m0 entre 1 e 9.
- Controles de janela: bins k ∈ [−12, 0] e k ∈ [10, 21].
- MQO ponderado pelo número de nascidos informados, EF de bairro e de mês; EP por AP, p por WCR Webb 9.999.
- Critério P-1: coeficiente da exposição em Y1 negativo e p < 0,05 ⇒ "gestações que atravessam uma troca têm menos pré-natal adequado".
- Relatar sempre: Y2; separação por período (trocas de 2011–2015 e de 2019–2022); DMD (3,15 × EP); event study descritivo por k em trimestres (−12 a +21).

## Teste P-2: dentro da mesma AP, onde a equipe perdeu mais, o pré-natal piora mais? (dose)
- Perda da unidade na troca: proporção dos médicos e enfermeiros de ESF (CPF, categoria) presentes na unidade no mês m0−1 que não estão na unidade no mês m0+2
  (extratos CNES-PF mensais já baixados; só trocas com cobertura: 2011–2015 e 2019–2022).
- Dose do bairro D_b,m0: média das perdas das suas unidades, ponderada pelo estoque em m0−1. Bairros sem unidade com ESF ficam fora.
- Modelo: Y1 no bairro-mês com EF de bairro e EF de AP × mês (absorve o efeito comum da troca na AP); regressor EXP × D (D em décimos, 10 p.p.).
  EP por bairro (CR1). Sensibilidade: WCR por AP.
- Critério P-2: coeficiente negativo e p < 0,05 ⇒ "bairros cujas unidades perderam mais profissionais na troca pioram mais o pré-natal".
- Relatar sempre Y2 e o teste de pré-tendência: o mesmo regressor com a janela k ∈ [−9, −1] (dose × meses antes da troca), que deve ser nulo.

## Limites reconhecidos
- O bairro de residência não é o território da equipe; parte das gestantes é atendida fora do bairro ou fora da ESF (rede privada).
- As trocas de 2019–2022 coincidem com a pandemia; o EF de mês (P-1) e de AP × mês (P-2) absorvem choques comuns, mas não choques específicos de bairro.
- A perda medida cobre só médicos e enfermeiros.
