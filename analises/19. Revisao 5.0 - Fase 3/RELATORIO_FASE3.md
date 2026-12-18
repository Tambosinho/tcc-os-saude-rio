# Relatório da Fase 3 (Revisão 5.0): base documental para a gestão

Data: 24/11/2026. Pasta: `03. Dados/19. Revisao 5.0 - Fase 3`. O texto do TCC não foi alterado.

## Protocolos registrados antes de cada item

| Item | Arquivo | md5 | Registro (UTC) |
|---|---|---|---|
| 3.1 | 00_PROTOCOLO_FASE3_item31.md | 87a1ca8e5e661820b358acf44bceaa20 | 2026-11-24T14:39:04Z |
| 3.3 | 00_PROTOCOLO_FASE3_item33.md | cae2540bd0e062a336cf4ed93ea2cdb4 | 2026-11-24T14:44:10Z |
| 3.2 | 00_PROTOCOLO_FASE3_item32.md | f2aba31cb126b0be7643594a180e70c9 | 2026-11-24T14:47:16Z |
| 3.4 | 00_PROTOCOLO_FASE3_item34.md | 69ef56e084fe8ecc0eb019ad40417c2c | 2026-11-24T14:55:56Z |

- O item 3.5 (pedido por LAI) foi absorvido pelo pedido de dados à SMS, já enviado.
- O item 3.6 é uma verificação documental e não teve protocolo próprio.

## 3.1 Antecedência e modalidade das trocas (descritivo; critério NÃO atingido)

**Medida.** A antecedência é o número de dias entre o ato público que define a nova gestora e o início da operação. Para as convocações públicas, o ato é a homologação citada na p. 1 do contrato de entrada; para os convênios com a RioSaúde, é o aviso prévio do termo de resilição.
- As datas foram tiradas do OCR e conferidas na imagem nos casos 2.1/2021, 3.1/2021, 3.3/2021 e 5.1/2021.
- A antecedência ficou determinada em 15 das 20 trocas.
- As 5 trocas indeterminadas são as emergenciais de 2019 (4.0, 5.1 e 5.2) e os convênios de dez/2019 da RioSaúde (5.1 e 5.2), cujo instrumento não foi lido.

**Achado principal.** A nova gestora é definida poucos dias antes de assumir.
- Mediana de 19 dias, com mínimo de 3 e máximo de 113.
- 6 das 15 trocas tiveram 5 dias ou menos: 1.0/2019, 2.2/2021, 3.1/2021, 2.1/2021, 4.0/2020 e 5.2/2021.
- Só 7 chegaram a 30 dias, o aviso prévio mínimo da CLT.
- Nenhuma chegou aos 60 dias de transição previstos no edital de São Paulo, exceto a 5.1/2021, que é ambígua. Nela, o despacho está datado de 28/03/2021, mas foi publicado em 14/07/2021, a 5 dias do início.
- Em Pernambuco, o Decreto 58.200/2025, art. 27, fixa a assinatura em até 10 dias depois da homologação. O desenho de lá também deixa pouco tempo entre a escolha e a assunção.

**Teste registrado.** O critério exigia ρ(A, O1) ≤ −0,30 com p ≤ 0,10 e o mesmo sinal em 2 de O2–O4. Não foi atingido. Arquivo: F3_31_spearman.csv, 9.999 permutações.

| Desfecho | ρ | p bilateral |
|---|---|---|
| O1 Excesso de saída nos meses 0 a +2 | +0,03 | 0,91 |
| O2 Excesso de equipes que perdem o médico | +0,18 | 0,53 |
| O3 Perdas de médico com 3 meses ou mais de vaga | −0,05 | 0,87 |
| O4 Saída da ESF do município em k+3 | −0,47 | 0,08 |

- Com n = 15, só associações com |ρ| em torno de 0,44 ou mais seriam detectáveis a 10%.
- O4 vai na direção prevista, mas sozinho não atende o critério.
- Sensibilidade post hoc, com a 5.1/2021 contada pela data de publicação (5 dias): ρ(A, O1) = +0,14, p = 0,61.

**Grupos.** Arquivos F3_31_grupos_antecedencia.csv e F3_31_modalidade.csv.

| Grupo | Excesso de saída (média) | Excesso de z1 (média) | Vaga ≥ 3 meses | Saída da ESF (D) |
|---|---|---|---|---|
| Menos de 30 dias (8) | 4,1 | 5,5 | 31% | 17,6% |
| 30 dias ou mais (7) | 5,4 | 7,3 | 22% | 15,4% |

- Pela classificação documental de 20/11, as trocas organizadas têm excesso médio de 6,6 e as desorganizadas, de 3,8.
- Repete-se o achado já registrado: organização formal e antecedência dentro da faixa observada (3 a 52 dias) não reduzem a perda de forma detectável.
- **Leitura.** O Rio não tem nenhuma troca com transição longa, então a faixa observada não testa os 60 dias de São Paulo. O que os dados mostram é que, nessa faixa, a perda vem da troca de empregador (itens 2.3 e 3.4), não do calendário.

**Figuras**
- F3_31a: antecedência por troca.
- F3_31b: antecedência contra excesso de saída.
- F3_31c: desfechos por grupo.

## 3.2 Continuidade da informação nos contratos do Rio

**Corpus**
- Texto integral, em OCR, de 15 contratos de entrada de 2019 a 2022 (4.881 páginas).
- Os contratos 2.1/2021 e 3.1/2021, lidos pela camada de texto do PDF.
- 16 termos de encerramento, resilição e rescisão.

**Desvio declarado.** Os aditivos LGPD de 2025 entraram depois do registro do protocolo, porque foram achados durante o item 3.6. Foram lidos por OCR da p. 5 em 11 de 11 aditivos.

**Achados** (F3_32_itens_por_contrato.csv; F3_32a)
1. Os 10 contratos vigentes (2021–2022) trazem a mesma cláusula, ausente nos 7 de 2019–2020:
   - o banco de dados dos pacientes "é de propriedade da CONTRATANTE";
   - um backup deve ser fornecido a qualquer momento;
   - devem ser usados padrões internacionais que permitam a migração.
   - O texto diz "substituição da CONTRATANTE [sic] ou da empresa de prontuário eletrônico". A troca da OS não é nomeada.
2. O prontuário eletrônico é contratado pela OS ("a empresa de prontuário eletrônico por ela contratada"). A SMS define os requisitos mínimos.
3. Os aditivos LGPD de 2025 incluem a Cláusula Vigésima Quarta em 11 de 11 contratos:
   - no término do contrato, a OS devolve à SMS, em até 10 dias corridos, os dados dos prontuários em formato compatível com os sistemas da SMS e por meio seguro;
   - depois, elimina as cópias.
4. **Lacuna.** Nenhum texto trata da passagem do prontuário à sucessora durante a transição.
   - A devolução é à SMS e pode ocorrer até 10 dias depois do fim.
   - A troca de OS pode trocar também o fornecedor do prontuário.
   - Nenhum dos 16 termos de encerramento menciona prontuário, dados ou sistemas.
5. A guarda do prontuário pela unidade aparece só na proposta da OS (CG 009/2021, p. 379), não nas cláusulas da SMS.

## 3.3 Matriz comparativa das regras de transição (F3_33_matriz.csv; F3_33a)

**Fontes oficiais lidas em 24/11/2026**
- São Paulo: Chamamento SMS 002/2025 e Anexo XV (minuta).
- Espírito Santo: Lei Complementar 993/2021.
- Bahia: Lei 15.176/2026 e Resolução CONGEOS 77/2023, art. 7º, citada pela PGE-BA.
- Pernambuco: Decreto 58.200/2025 (portal ALEPE).
- Rio de Janeiro (Município): contratos vigentes.
- Desvio: o protocolo citava o chamamento 001/2025 de São Paulo. Foi usado o 002/2025 (Parelheiros), que tem os anexos de TI e de cronograma de assunção publicados.
- Lei RJ 8.986/2020: [PENDENTE]. O texto oficial (ALERJ) não abriu, e a cópia acadêmica exige login.

**Achados**
- Só São Paulo regula a transição entre gestoras:
  - as duas OS atuam juntas por até 60 dias;
  - diretriz de "preservar a força de trabalho em exercício";
  - plano de transição de cargos e vínculos para 12 meses, com sub-rogação, que vale até 10 pontos;
  - cronograma de assunção com no mínimo 50% das unidades em 30 dias, pontuado.
- ES, BA e PE tratam da provisão das verbas rescisórias. A Bahia só deixa o saldo seguir para o novo contrato se for a mesma OS e houver reaproveitamento dos empregados. Nenhum dos três trata da passagem de equipe entre OS.
- Rio: grupo de transição (só cooperação), dados dos pacientes da SMS com devolução depois do término, conta de provisão, nenhuma regra de força de trabalho, cronograma ou antecedência.
- Nenhuma fonte fixa antecedência mínima da seleção nem meta de retenção na transição.

## 3.4 Valores de referência e inventário (F3_34_*.csv; F3_34a)

**Base.** São 146 AP-mês a mais de 12 meses de qualquer evento. As trocas e prorrogações são densas, por isso a base é pequena. Os trimestres-base são janelas deslizantes (114) e se sobrepõem.

| Medida em três meses (soma das taxas mensais) | Sem evento: mediana (P90) | Prorrogações (19): mediana; acima do P90 | Trocas (20): mediana; acima do P90 |
|---|---|---|---|
| Saída de médicos e enfermeiros da AP | 12,8% (22,8%) | 12,9%; 0 de 19 | 31,1%; 16 de 20 |
| Saída da ESF do município | 7,4% (14,0%) | 6,3%; 0 de 19 | 17,5%; 13 de 20 |
| Equipes que perdem o médico | 14,9% (28,4%) | 14,2%; 0 de 19 | 35,3%; 14 de 20 |

- Em k+3, nas janelas sem evento, 84% seguem na mesma unidade e com o mesmo empregador; 5% estão em outra unidade e 10% saíram da ESF do município.
- **Uso para a gestão:** o P90 sem evento (cerca de 23% de saída em três meses; cerca de 28% de equipes que perdem o médico) é um teto ancorado no que a rede já faz. Hoje, 16 de 20 trocas o ultrapassam, e nenhuma prorrogação.
- **Inventário (F3_34_inventario.csv):**
  - o CNES já permite acompanhar a troca por pessoa e por equipe;
  - falta, em fonte pública, o motivo do desligamento e a folha CODESP do mês da troca;
  - o indicador de rotatividade dos contratos existe, mas não cobre o trimestre da troca.

## 3.6 Verificações (F3_36_prorrogacoes_2025_2026.csv)

- **Prorrogações de 2026.** Sete termos aditivos foram lidos: 2.1, 2.2, 3.1 (dois contratos), 3.3, 4.0 e 5.2.
  - Todos prorrogam por 24 meses, até fev–abr/2028.
  - Citam o Decreto 30.780/2009, art. 8º, VII, com a redação do Decreto 55.809/2025, e na maioria também o art. 2º desse decreto.
  - **Os sete trazem a Cláusula Quinta**: o contrato "poderá ser resolvido uma vez concluído o chamamento público, sem necessidade de aguardar o término do prazo".
  - A mesma cláusula de ponte precedeu a troca 1.0/2022 (2º TA 018/2021).
- **Contagem.**
  - Em 2.1, 3.1 e 5.2, a sequência é: contrato inicial de 2021 a 2023, renovação em 2023, renovação de 12 meses em 2025 e renovação de 24 meses em 2026.
  - O limite de 10 anos (Decreto 58.292/2026, art. 2º, VII: dois anos, renováveis até quatro vezes), contado da assinatura original, cai entre 2031 e 2032.
  - Pendências:
    - [PENDENTE: texto do art. 2º do Decreto 55.809/2025, que os aditivos citam e pode mudar a contagem];
    - [PENDENTE: ler os termos de 2025 da 5.1 e da 5.3, hoje datados só pelo nome do arquivo].
- Decreto 58.495/2026: [PENDENTE]. Não foi localizado em fonte oficial nem secundária.

## Implicações para a 5.0 (a aplicar quando a edição do texto for liberada)

1. **A troca é decidida em cima da hora.**
   - Mediana de 19 dias entre a escolha da nova gestora e a assunção; 6 de 15 trocas tiveram 5 dias ou menos.
   - Dentro dessa faixa, a antecedência não muda a perda. Recomendar uma transição longa, como os 60 dias de São Paulo, é extrapolação para fora do observado e deve ser escrito assim.
2. **O que sustenta uma meta de transição.** A perda trimestral das trocas supera o P90 dos meses normais em 16 de 20 casos, e a das prorrogações em nenhum. Uma meta de retenção no trimestre da troca pode usar o P90 sem evento como teto.
3. **Lacunas contratuais documentadas no Rio:**
   - força de trabalho;
   - cronograma de assunção;
   - passagem do prontuário à sucessora durante a transição (existe só a devolução à SMS em até 10 dias depois do fim);
   - meta de transição.
   São Paulo já tem as três primeiras. Isso dá base comparativa para as cláusulas C1 a C3.
4. **Risco de nova onda de trocas.** Os 11 contratos foram prorrogados até 2028 com cláusula que permite encerrá-los assim que um chamamento for concluído. A recomendação deixa de ser hipotética: pode haver trocas antes de 2028.

## Figuras (03. Figuras; PNG 300 dpi e SVG; Arial, sem título na imagem; legíveis em preto e branco)

| Arquivo | Conclusão que mostra |
|---|---|
| F2_23a_trajetoria_k3 | Na troca, 53% seguem na unidade com novo empregador e 17% saem da ESF; na prorrogação, 86% seguem como estavam |
| F3_31a_antecedencia_por_troca | A nova gestora é definida de 3 a 52 dias antes de assumir (mediana 19) |
| F3_31b_antecedencia_x_excesso | Sem relação entre antecedência e excesso de saída |
| F3_31c_desfechos_por_antecedencia | Os quatro desfechos por grupo de antecedência |
| F3_32a_continuidade_informacao | O que os contratos dizem sobre prontuário e dados |
| F3_33a_matriz_transicao | Só São Paulo regula a transição entre gestoras |
| F3_34a_referencias_trimestrais | As trocas superam o P90 dos meses normais; as prorrogações não |

Para o texto, cada figura precisa de fonte no rodapé, no formato "Fonte: elaborado pelo autor com base em …".

## Conferência

- Os números deste relatório foram conferidos contra os CSVs e logs da pasta 02. Resultados (log_31.txt e saídas dos scripts 01 a 09).
- As figuras foram renderizadas e inspecionadas.
- Os scripts estão em 01. Scripts:
  - 01_antecedencia.py, 02_figuras_31.py;
  - 03 e 04 (continuidade);
  - 05 (matriz);
  - 06 (figura 3.2);
  - 07 e 08 (referências);
  - 09 (figura 2.3);
  - estilo_fig.py.
