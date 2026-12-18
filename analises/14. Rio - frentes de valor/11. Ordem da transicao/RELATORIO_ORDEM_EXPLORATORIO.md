# RELATÓRIO EXPLORATÓRIO — ORDEM DA TRANSIÇÃO (ABSORVER ANTES DE RESCINDIR)

- **Método:** 00_METODO_ORDEM_DA_TRANSICAO.md, md5 6562cc24…, declarado em 2026-11-23T15:19:53Z.
- **Script:** 01_ordem.py.
- **Natureza:** EXPLORATÓRIO. A hipótese nasceu dos dados.

## Medida
- **A:** mês, a partir da troca, em que a maior parte da equipe (médicos e enfermeiros) já aparece com o novo empregador no CNES (tbCargaHoraria).
- **Rk:** mês do pico de rescisões do contrato que sai (OSINFO).
- **L = Rk − A:** a diferença entre os dois. L ≥ 1 significa que a rescisão veio depois da absorção.

| Troca | OS que sai | A | Rk | L | Excesso de saída (pp) |
|---|---|---|---|---|---|
| 2.1/2020 | Viva Rio | +1 | −1 | −2 | 22,0 |
| 3.1/2020 | Viva Rio | +2 | −1 | −3 | 14,0 |
| 4.0/2020 | FAS/CEPP | +1 | 0 | −1 | 4,8 |
| 2.2/2021 | Gnosis | +1 | 0 | −1 | 14,9 |
| 5.3/2021 | FAS/CEPP | 0 | 0 | 0 | 18,0 |
| 4.0/2022 | Gnosis | 0 | 0 | 0 | 6,8 |
| 2.1/2021 | RioSaúde | 0 | +1 | +1 | 18,0 |
| 5.1/2021 | RioSaúde | 0 | +2 | +2 | 6,7 |
| 3.3/2021 | RioSaúde | +1 | +3 | +2 | −2,0 |
| 3.1/2021 | RioSaúde | +1 | +4 | +3 | 4,0 |
| 5.2/2021 | RioSaúde | 0 | +3 | +3 | −2,7 |

## Resultados
- **Excesso médio por grupo:**
  - L ≤ 0 (6 trocas): 13,4 pp;
  - L = 1 (1 troca): 18,0 pp;
  - **L ≥ 2 (4 trocas): 1,5 pp**.
- **Correlação de Spearman** entre L e o excesso: −0,66 (p = 0,027; n = 11).
- **Só entre as saídas da RioSaúde:** com L = 1, excesso de 18,0; com L ≥ 2, de −2,7 a 6,7.

## Cautelas
- Todas as trocas com L ≥ 2 são saídas da RioSaúde em 2021. O efeito se confunde com o empregador e com o período.
- A hipótese foi formulada depois de ver estes dados.
- O mês de competência pode refletir só o lançamento contábil.

## Fonte nova identificada
A CODESP / Controladoria-Geral do Município publica, por mês e por CAP, os relatórios de despesa de pessoal das OS ("Relatório da Despesa de Pessoal – Organizações Sociais", Folha de Controle de Pagamento no ERGON). São 3.058 PDFs, de 2021 em diante; a lista está em 02. Resultados/CODESP_links_relatorios.txt.

Cada relatório traz:
- a folha normal por cargo, com quantidade de pessoas;
- a folha rescisória, com quantidade e valores;
- o provisionamento.

**Exemplo:** na CAP 3.3, em julho de 2021, a SPDM (que entrou em maio) tinha **139** pessoas na folha de junho e **762** na de julho. A RioSaúde lançou as rescisões em agosto. A nova OS montou a folha antes de a antiga rescindir.

Essa fonte permite medir a ordem da transição em todas as trocas de 2021 e 2022, inclusive nas da SPDM e da IDEIAS, que o OSINFO não mede.
