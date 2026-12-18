# Custo financeiro das trocas de gestor: frentes A e B

Pré-registro: `00_PRE_REGISTRO_CUSTOS.md`, gravado em 21/11/2026 12:20 UTC (md5 8d95df67558bbe7bc7b558f9b46b1add), antes de qualquer cruzamento.
Scripts: `01_B2_despesa_por_equipe.py` e `02_A_busca_termos.py`. Tabelas em `02. Resultados`.
Todo resultado está relatado, cumprindo ou não o critério. O que não estava no pré-registro está marcado como **[exploratório]** ou **[desvio]**.

## Resumo

| Frente | Pergunta | Resultado |
|---|---|---|
| A | Quem paga as rescisões e isso está orçado? | Desde 2013, **todos os 26 contratos** preveem que o município repasse à OS uma **provisão para rescisões**, em conta específica, de uso restrito a processos rescisórios. **Nenhum dos 15 contratos de 2009 a 2011** tem essa cláusula. Na renovação de 2014, a Viva Rio declarou provisões rescisórias de R$ 11,0 mi (AP 2.1), 23,1 mi (3.1) e 21,1 mi (3.3). |
| B1 | A despesa com rescisões sobe nos anos de troca? | **Não executado.** O painel tem o dado (tipo de documento "Rescisão de Contrato de Trabalho"), mas a leitura em lote foi bloqueada pela política de acesso do navegador. |
| B2 | A despesa por equipe sobe nos anos de troca? | **Critério não cumprido.** O sinal é o oposto: −219 mil reais de 2025 por equipe-ano (p = 0,08). |

## Frente A: o que os contratos dizem

**Corpus efetivamente lido:**
- 88 PDFs com camada de texto e as 62 extrações por OCR já existentes, num total de 149 documentos.
- 347 ocorrências dos termos registrados.

**[desvio] OCR feito em etapas.**
- O pré-registro previa OCR completo de 58 documentos digitalizados, com 7.201 páginas.
- **Etapa 1, concluída (21/11):**
  - 16 termos de resilição, rescisão e encerramento, completos (114 páginas);
  - as 20 primeiras páginas de cada um dos 41 contratos digitalizados (818 páginas), onde estão as cláusulas;
  - textos em `04. Textos OCR`; codificação em `A_etapa1_clausula_provisao_por_contrato.csv`.
- **Etapa 2, pendente:** os anexos orçamentários dos contratos digitalizados.

**[desvio] Termo acrescentado.** "Demissão" foi usado na leitura das planilhas de custeio e não estava na lista registrada.

**Q2, previsão orçamentária: há duas gerações de contratos.**
- **Primeira geração (2009 a 2011):** nenhum dos 15 contratos tem cláusula de provisão rescisória nas páginas de cláusulas.
- **A partir de 2013:** todos os 26 contratos têm. Isso inclui o 021/2013 e os contratos de 2014 a 2015, 2019 a 2020 e 2021 a 2022.
- No 025/2019, o OCR corrompeu a expressão "conta específica", mas a restrição a "processos rescisórios" está no texto.

**Texto da cláusula, idêntico nos contratos com texto legível:** o montante repassado "a título de provisionamento" fica em conta específica (de preferência poupança). Essa conta só se movimenta com autorização da SMS e não pode custear despesas que não sejam de processos rescisórios ou provisões obrigatórias. Entram nisso:
- os emergenciais de 2019 e 2020 (CEP 28/CEPP e IPCEP);
- todos os contratos de 2021 e 2022.

**Planilhas de custeio de 2021 (Gnosis na AP 2.1 e Viva Rio na AP 3.1).** Orçam como provisão mensal, sobre a folha:

| Item | % da folha |
|---|---|
| Multa do FGTS | 4,000% |
| Férias proporcionais "em caso de demissão coletiva" | 1,667% |
| Aviso prévio indenizado | 0,420% |
| Aviso prévio, dias extras | 0,833% |
| 13º, Lei 12.506/2011 | 0,139% |
| **Soma dos itens ligados a demissão** | **≈ 7,06%** |

O total de provisões da planilha é de 23,636%. A demissão ao fim do contrato é, portanto, custo previsto e pago mês a mês pelo município, não um imprevisto.

**Q1, responsabilidade.** Nas páginas extraídas de três contratos (008/2020 na AP 4.0, 012/2019 na AP 5.1 e 008/2019 na AP 5.2), a OS se responsabiliza pelos encargos trabalhistas e previdenciários. Os recursos, porém, vêm do repasse. Ou seja: a OS executa, e o município financia.

**Q3, desmobilização.**
- **Resilições da Viva Rio em 2020 (APs 2.1, 3.1 e 3.3):**
  - o município se obriga a "repasses finais" de R$ 20,9 milhões, R$ 44,9 milhões e R$ 45,0 milhões, em 07/02/2020, sem destinação expressa;
  - a OS dá aviso prévio aos profissionais a partir de 21/01/2020 e devolve o saldo.
- **Rescisões do CIAP em 2010 (APs 2.2 e 4.0):** feitas sob intervenção judicial. O interventor rescinde os contratos de trabalho na transferência para a nova OS.
- **Encerramentos dos contratos de 2009 da Viva Rio (2014), renovação com a mesma OS:**
  - Na declaração anexa aos termos, a OS informa o saldo das "Provisões das rescisões trabalhistas" em novembro de 2014.

    | AP | Provisão (reais de 2014) |
    |---|---|
    | 2.1 | R$ 10.993.995,27, mais R$ 2.619.865,93 da UPA |
    | 3.1 | R$ 23.066.077,12 |
    | 3.3 | R$ 21.128.590,25 |

  - Os valores aparecem nos extratos como "Provisão – GT" mais "Provisão – Atividade Fim" e são abatidos do saldo antes de apurar superávit ou déficit.
  - Os termos lidos não dizem se a provisão foi transferida ao contrato seguinte.
- **Encerramento da SPDM na AP 5.3 (2014), também renovação com a mesma OS:** devolução de todo o saldo, exceto a provisão para verbas rescisórias de empregados com estabilidade ou contrato suspenso.

**[exploratório] Leitura institucional, inferida de poucos documentos.**
- Na renovação, a provisão rescisória não é consumida: o saldo volta ao município, salvo casos de estabilidade.
- Na troca, ela é gasta com a demissão de toda a equipe, inclusive de quem é recontratado.
- Nos contratos de 2021, a provisão gira em torno de 7% da folha. Isso não foi medido em reais. Exigiria os dados do painel (B1) ou uma estimativa contábil, a frente C.

## Frente B

**B0, estrutura do painel.**
- A despesa vem documento a documento, com tipo de documento ("Rescisão de Contrato de Trabalho", "Fundo de Garantia", "INSS" etc.) e unidade.
- As receitas têm itens como "Transferência de provisionamento".
- Os testes de leitura em lote foram bloqueados pela política de acesso do navegador. Isso se repetiu depois da autorização do autor, e não houve tentativa de contornar.
- As sessões do painel expiram em poucos minutos.
- B1 não foi executado.

**B2, despesa total por equipe.**
- Amostra: 140 APs-ano, 2012 a 2025, com 22 trocas e 8 renovações.
- Médias brutas: 1.991 mil reais por equipe-ano sem troca e 1.519 com troca.

| Especificação | Troca | Renovação |
|---|---|---|
| Principal | −218,6 (EP 119,9; p = 0,078) | +143,6 (p = 0,31) |
| Diferença troca − renovação | −362,3 (EP 137,4; p = 0,019) | |
| Sem as trocas de 2019 com corte | −241,2 (p = 0,083) | +143,1 |
| Sem 2.1/2020 e 5.1/2020 (rateio do 013/2020) | −161,2 (p = 0,16) | +143,7 |

Valores em mil reais de 2025 por equipe-ano. A diferença mínima detectável da troca é de 378 mil.

**Descritivo (event study):** k−1: −189 (p = 0,27); k0: −277 (p = 0,02); k+1: −235 (p = 0,05).

**Leitura registrada.** O critério (troca positiva e p < 0,05) **não foi cumprido**. A despesa registrada por equipe não sobe nos anos de troca. Ela fica mais baixa no ano da troca e no seguinte.

**Explicações possíveis, não testadas:**
1. Lacunas de registro no painel nas transições: o gestor que sai deixa de informar, e arranjos emergenciais podem ficar fora dos contratos listados.
2. As rescisões são pagas com a provisão já repassada e podem ser lançadas fora dos contratos de APS considerados.
3. Os contratos novos têm rampa de implantação no primeiro ano.

Sem os dados mensais e por tipo de documento (B1), não é possível distinguir essas explicações.

## Implicação para a proposta de tese

- A pergunta "a troca custa dinheiro?" não tem, por ora, resposta empírica em reais.
- O que os documentos mostram com segurança:
  - desde 2013, o custo de demitir toda a equipe é previsto e financiado pelo município dentro do próprio contrato, com provisão mensal de cerca de 7% da folha nos contratos de 2021;
  - ao fim de um contrato de cinco anos, esse passivo chegou a R$ 11 a 23 milhões por AP (Viva Rio, 2014);
  - é esse estoque que uma troca transforma em rescisões efetivas.
- O que a série de despesa mostra: nenhum aumento de gasto por equipe nos anos de troca.
- O argumento financeiro deve ficar como hipótese, ou ser medido por B1 com acesso aprovado.

## Adendo 1 à frente A: anexos orçamentários de 2013 a 2015 (etapa 2 do OCR)

Registrado às 22:41 UTC de 21/11/2026, antes do OCR (`01_ADENDO_ETAPA2_ANEXOS_2013_2015.md`).
- **Corpus lido:** 11 contratos, da página 21 ao fim, 1.118 páginas (tesseract, por, 200 dpi).
- **Arquivos:**
  - textos em `04. Textos OCR/ocr_contratos_2013_2015_p21-fim.zip`;
  - tabela em `02. Resultados/A_etapa2_anexos_2013_2015.csv`.

**Resultado registrado: os orçamentos de 2013 a 2015 não abrem a folha. O critério E1 não pôde ser avaliado.**
- O único anexo financeiro é o "Cronograma de desembolso e metas físicas":
  - lista valores mensais por item (gestão da CAP, gestão OSS, RH das equipes de Saúde da Família, contratos e consumo, NASF, CAPS, partes variáveis);
  - o RH vem como valor único. Exemplo: AP 4.0, 016/2015, 45 equipes, R$ 2.671.091,55 por mês, conferido na imagem da página 98;
  - não há encargos, provisões nem linha de rescisão.
- Nenhuma das 1.118 páginas tem "encargos", "FGTS", "aviso prévio" ou "13º". Não há planilha de custeio como as de 2021.
- **M1** fica não verificável no orçamento: a cláusula de provisão existe (etapa 1), mas o valor não aparece separado. **M2 a M4:** não disponíveis.
- **Conclusão:** o percentual de cerca de 7% da folha está documentado só a partir das planilhas de 2021. Para 2013–2015 há a regra contratual, não o valor.

**Achados fora das medidas registradas (relatados como exploratórios):**

1. **Rotatividade era meta contratual.**
   - Os 11 contratos têm o indicador 18, "Rotatividade (*turnover*) de profissionais nas equipes".
   - A fórmula é (demissões + admissões) / 2, dividida pelo número de profissionais ativos; a fonte é o CNES; a apuração é trimestral.
   - A meta é "Máx 15%". Na AP 1.0 (021/2013), a meta aparece como "15", sem o símbolo.
   - O texto da 021/2013 também lista a "análise da rotatividade dos profissionais de saúde" entre os instrumentos de acompanhamento (p. 41).
   - Conferido na imagem: 021/2013, p. 48, e 016/2015, p. 47. Nos demais contratos, pelo OCR.
   - Consequência para a tese: o próprio município tratava a permanência das equipes como resultado a cobrar da OS, medido no mesmo cadastro usado no TCC.
2. **Quem paga a dispensa na rescisão unilateral.**
   - Cláusula presente nos 11 contratos: na rescisão pela SMS sem culpa da OS, o município ressarce só danos materiais, excluídos os custos de dispensa do pessoal.
   - Esses custos podem ser abatidos do excedente financeiro previsto no Decreto 30.780/2009.
   - Exemplo: 016/2015, p. 21.
   - Junto com a provisão em conta específica, isso indica que o custo de desmobilização é financiado com recursos do próprio contrato, e não por ressarcimento extra.
