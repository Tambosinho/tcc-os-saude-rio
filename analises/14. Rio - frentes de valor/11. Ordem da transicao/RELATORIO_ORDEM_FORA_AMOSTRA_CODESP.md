# RELATÓRIO — ORDEM DA TRANSIÇÃO: TESTE FORA DA AMOSTRA E RELATÓRIOS CODESP

O protocolo 01_PROTOCOLO_ORDEM_FORA_DA_AMOSTRA.md (md5 c80f3428b2568053764039c604eb2d76) foi registrado em 2026-11-23T15:59:10Z, antes do cálculo.

## 1 Teste pré-registrado (P-ORD)

| Troca | Excesso (pp) | A (CNES) | Rk (OSINFO) | L | Previsão | Resultado |
|---|---|---|---|---|---|---|
| 3.2/2021 (SPDM→IDEIAS) | +10,4 | 0 | 0 | 0 | L ≤ 0 | confirmada |
| 1.0/2022 (IDEIAS→SPDM) | −1,0 | 2 | 0 | −2 | L ≥ 1 | não confirmada |

**Veredito registrado: PARCIAL.** A ordem não previu a troca sem perda.

Nas duas trocas, a rescisão foi contabilizada no mês da troca, com competência k = 0:
- 3.2/2021: R$ 12,75 milhões;
- 1.0/2022: R$ 7,90 milhões.

O caso com perda e o caso sem perda têm, portanto, a mesma ordem contábil.

### 1.1 Verificação não registrada

A absorção na 1.0/2022 pela CNES (A = 2) contradiz a folha CODESP. Na competência k+1, a SPDM já pagava salário a 763 pessoas assistenciais, contra 676 da IDEIAS em k−1. A CNES atrasa o registro do novo empregador. Com a absorção medida pela folha, L ≥ −1, e a previsão P2 continua não confirmada.

### 1.2 Leitura conjunta com o exploratório

- Todos os casos com L ≥ 2 do exploratório são saídas da RioSaúde em 2021.
- Nas trocas entre OS, a rescisão fica concentrada em k = 0, com ou sem perda.
- O padrão exploratório (Spearman −0,66) é, provavelmente, um efeito do lançamento contábil da RioSaúde, e não uma propriedade da ordem.

## 2 Corroboração CODESP (descritiva, conforme o registro)

Foram analisados 44 PDFs da Controladoria, convertidos com pdftotext. Só foram gravados agregados por relatório: CODESP_agregados_por_relatorio.csv.

### 2.1 Mês da transição

Falta o relatório do mês da troca em **todas** as cinco trocas entre OS: 2.2 em mar/21, 5.3 em ago/21, 3.2 em set/21, 4.0 em mai/22 e 1.0 em jun/22.

Pela regra (c), a ordem é **"indeterminado"** em todas.

### 2.2 Rescisões antes da troca

Nos três relatórios anteriores à troca, a OS que sai nunca processou rescisões em massa. O máximo mensal foi de 2% a 6% da folha:
- 3.2: 49 de 1.106;
- 1.0: 41 de 695;
- 4.0: 22 de 1.042;
- 5.3: 10 de 1.079;
- 2.2: 4 de 309.

Não existe, portanto, o padrão "rescinde meses antes". A rescisão em massa ocorre no mês da troca, que é justamente o mês sem relatório público.

### 2.3 RioSaúde

Não há relatórios da RioSaúde. Mede-se só a rampa da folha da nova OS (pessoas assistenciais, de k+1 a k+3):

| Troca | Rampa da folha |
|---|---|
| 2.1/2021 | 365 → 385 → 450 |
| 3.3/2021 | 541 → 762 → 852 |
| 5.2/2021 | 876 → 901 → 986 |
| 5.1/2021 (k0 a k+2) | 575 → 761 → 822 |
| 3.1/2021 | relatório só da UPA e de projetos; não mensurável |

## 3 Observação NÃO registrada (exploratória): tamanho da folha da nova OS

A medida é a folha assistencial da nova OS (salário, competência do mês, sem SEDE, UPA ou projetos), dividida pela folha da OS que sai no último relatório antes da troca. Arquivo: CODESP_assistencial_sem_sede.csv.

| Troca | Antes | Nova k+1 | k+1 | k+2 | k+3 | Excesso (pp) |
|---|---|---|---|---|---|---|
| 1.0/2022 | 676 | 763 | 113% | 114% | 109% | −1,0 |
| 4.0/2022 | 1.032 | 1.022 | 99% | 108% | 123% | 6,8 |
| 2.2/2021 | 309 | 231 | 75% | 78% | 80% | 14,9 |
| 3.2/2021 | 1.106 | 552 | 50% | 59% | 57% | 10,4 |
| 5.3/2021 | 1.095 | 679 | 62% | 64% | 64% | 18,0 |

- Spearman da razão em k+1 com o excesso: −0,70, com n = 5, sem inferência.
- As duas trocas em que a nova OS manteve o quadro não tiveram perda relevante. As três com folha 20% a 50% menor tiveram perda alta.
- Na CNES, médicos e enfermeiros ESF caem menos: 3.2 de 213 para 178, 5.3 de 210 para 186, 2.2 de 74 para 83. O corte se concentra em outras categorias, ou há diferença de escopo entre os contratos.

**Cautelas:**
- A hipótese surgiu olhando os dados.
- O escopo dos relatórios pode diferir entre OS, porque os TIPO são anonimizados.
- O número de pessoas na folha não é o número de equipes.
- Só pode ir ao TCC depois de um teste pré-registrado em trocas não vistas, por exemplo as de 2020, se houver relatórios.
