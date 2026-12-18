# Relatório da C2 e da C1: para onde vão os profissionais e quais trocas pesam mais (20/11/2026)

Base: médicos e enfermeiros da ESF, sem residentes. Painel de transições da Fase 4. Mesma especificação M2 da Fase 5: EF de AP e ano, variação do estoque, transições com ≥ 30 vínculos, EP por AP, WCR Webb 9.999. Resultado de partida: troca → permanência na unidade −8,24 p.p. (p 0,007).

## C2 Destino e tempo de casa (scripts 24 e 25)
Base: `04/painel_destinos_esf.csv.gz` (sem nome nem CNS). Resultados: `C2_destinos_ap_transicao.csv`, `C2_destinos_e_tempo_de_casa.csv`.

**Destino em dez/t+1**, em categorias excludentes:
1. mesma unidade;
2. outra unidade da ESF na mesma AP;
3. ESF em outra AP;
4. fora da ESF, mas no cadastro do Rio: 4a unidade pública sem eSF, 4b privada sem eSF, 4c outra ocupação em unidade com eSF;
5. fora do cadastro do Rio.

| Destino | Média sem troca (%) | Efeito da troca (p.p.) | p |
|---|---|---|---|
| 1 Mesma unidade | 61,9 | −8,24 | 0,007 |
| 2 Outra unidade ESF, mesma AP | 8,8 | +0,21 | 0,81 |
| 3 ESF em outra AP | 5,6 | +1,52 | 0,33 |
| 4a Pública sem eSF (hospital, UPA, CAPS etc.) | 6,8 | +1,50 | 0,005 |
| 4b Privada sem eSF | 1,6 | +0,84 | 0,022 |
| 4c Outra ocupação em unidade com eSF | 1,1 | +0,33 | 0,13 |
| **5 Fora do cadastro do Rio** | 14,1 | **+3,83** | **0,007** |
| Fora da ESF no Rio (4a + 4b + 4c) | 9,6 | +2,68 | 0,002 |
| Segue na ESF em outra unidade (2 + 3) | 14,4 | +1,73 | 0,34 |

- **Cerca de 80% da permanência perdida sai da ESF:** 3,8 p.p. deixam o cadastro do Rio e 2,7 p.p. vão para outros serviços no município. Só 1,7 p.p. (21%, sem significância) seguem na ESF em outra unidade.
- **Pouca gente segue a OS que saiu.** Entre quem vai para a ESF de outra AP num ano de troca, 15,9% foram para uma AP gerida pelo gestor que saiu (anos sem troca: 21,2%). Gestor por AP e ano reconstruído da tabela 3.1.
- "Fora do cadastro do Rio" inclui ir para outro município, deixar a profissão ou ficar fora do registro. Lacunas de registro são raras: a saída com volta no ano seguinte fica abaixo de 2% (Fase 4).

**Tempo de casa** (dezembros consecutivos na unidade; só t ≥ 2013, porque a série começa em 2010):

| Tempo de casa | Permanência sem troca (%) | Efeito da troca (p.p.) | p |
|---|---|---|---|
| 1 ano | 52,2 | −8,01 | 0,084 |
| 2 anos | 63,8 | −9,70 | 0,033 |
| 3 anos ou mais | 74,9 | −9,45 | 0,015 |

- **A troca tira também os profissionais mais antigos**, com queda de tamanho parecido em todas as faixas. Nos anos de troca, 30% de quem sai tem 3 anos ou mais na unidade (entre quem fica, 48%).
- Como a ligação mais longa com a unidade é a base da longitudinalidade, perder veteranos é o custo mais relevante para a continuidade do cuidado.

## C1 Tipos de troca (script 26)
Resultados: `C1_tipos_de_troca.csv`, `C1_tres_grupos.csv`.

| Característica | Trocas com | Efeito com | Efeito sem | Diferença (p) |
|---|---|---|---|---|
| RioSaúde (entrada ou saída) | 8 | −6,38 (p 0,044) | −8,80 (0,012) | +2,42 (0,49) |
| Entrada na RioSaúde (2020) | 4 | −7,06 (0,17) | −8,46 (0,006) | +1,40 (0,81) |
| Saída da RioSaúde (2021) | 4 | −5,75 (0,22) | −8,45 (0,009) | +2,70 (0,59) |
| Mudança de vínculo no CNES | 6 | −11,79 (0,006) | −7,39 (0,015) | −4,40 (0,21) |
| Retorno de gestor anterior | 3 | −6,81 (0,21) | −8,42 (0,007) | +1,61 (0,75) |
| Contrato emergencial ou curto | 5 | −15,27 (0,020) | −6,06 (0,027) | −9,21 (0,018) |
| Corte de ≥ 20% no estoque | 3 | −22,01 (0,014) | −5,59 (0,033) | −16,41 (0,009) |

Separando emergência e corte, que se sobrepõem em três casos:

| Grupo | Trocas | Efeito (p.p.) | p |
|---|---|---|---|
| Trocas de 2019 com corte (4.0, 5.1, 5.2: saída do IABAS, contratos emergenciais) | 3 | −22,01 | 0,014 |
| Emergencial ou curto sem corte (4.0/2020, 5.3/2020) | 2 | −6,15 | 0,48 |
| Demais trocas | 18 | −5,54 | 0,031 |

Leitura:
- **A troca típica custa cerca de 5,5 p.p. de permanência.** Os três episódios de crise de 2019, com saída do gestor, contrato emergencial e corte de 24% a 37% dos vínculos, custam cerca de 22 p.p., quatro vezes mais. O controle linear da variação do estoque não absorve esse excesso.
- **A natureza do novo gestor não muda o efeito de forma detectável.** Passar à RioSaúde (empresa pública, vínculo CLT) ou dela voltar a uma OS tem efeito do mesmo tamanho das trocas entre OS. A volta de um gestor anterior tem efeito menor, mas a diferença não é significativa.
- A mudança de vínculo observada no CNES tem efeito maior (−11,8), mas a diferença também não é significativa.
- **Cautela:** grupos de 2 a 8 trocas, concentradas em poucas APs. Com poucos clusters tratados, o WCR é pouco confiável. As diferenças devem ser apresentadas como evidência descritiva.

## Leitura conjunta
1. A troca não só redistribui profissionais dentro da ESF: **expulsa profissionais da ESF**, inclusive os mais antigos.
2. O dano é desigual entre as trocas: rotineiro e moderado na maioria delas, muito maior quando a troca vem com crise, contrato emergencial e corte. Implicação para a gestão: **o que mais custa é a transição desorganizada**, não a troca de gestor em si nem a natureza jurídica do novo gestor.
