# Protocolo da Fase 2, item 2.4: rescisões na folha (CODESP) nas trocas de 2021–2022 e nas prorrogações de 2023–2026

Registrado antes de baixar os relatórios novos e antes de qualquer contagem.

## Fonte
Relatórios mensais de despesa de pessoal por CAP e entidade, publicados pela Controladoria Geral do Município (CODESP), 2021 a ago/2026 (lista de 3.058 links já levantada em `14/11. Ordem da transicao/02. Resultados/CODESP_links_relatorios.txt`). Só relatórios de CAP de atenção primária (nome com "CAP" e o código da AP), excluídos os de UPA, CER, CAPS e hospitais. Leitura com o mesmo parser do item 14/11 (03_codesp_parse.py), que grava só agregados por relatório.

## Medidas por relatório (AP × entidade × mês)
- **H:** pessoas com salário na folha normal do mês (rubrica 3000).
- **R:** pessoas com 13º proporcional na folha rescisória (rubrica 3025), que ocorre em qualquer desligamento.
- **R40:** pessoas com a rubrica 3116 na folha rescisória (desligamento por iniciativa do empregador).
- **Taxa:** R do mês ÷ H do mês k −1 do mesmo evento e entidade (em %).

## Eventos
- **Prorrogações (P):** as 24 do item 2.1, entidade que continua; meses k −9 a +9.
- **Trocas de 2021–2022 (T):** as do item 2.1 com relatório da entidade que sai; meses k −3 a +3. Descritivo.

## Critério (fixado agora)
- **C2.4:** "a prorrogação não gera rescisão em massa" se (i) nenhuma prorrogação tiver taxa acima de 10% em algum mês de k 0 a +2 e (ii) a taxa média das prorrogações em k 0 a +2 for menor que o dobro da taxa média em k −9 a −4 e +4 a +9.
- Relatórios ausentes ficam ausentes (não imputados); o número de eventos com relatório em cada k é relatado.

## Privacidade
PDFs públicos guardados na pasta do TCC; nenhuma linha individual é gravada fora deles nem impressa; saídas só por relatório e por evento.
