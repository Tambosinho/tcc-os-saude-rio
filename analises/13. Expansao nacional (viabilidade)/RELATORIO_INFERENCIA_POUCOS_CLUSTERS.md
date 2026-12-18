# Relatório: inferência com poucos municípios tratados (11_PRE_REGISTRO, md5 a2400abb…, 00:57 UTC)

- **Script:** 31_wcr_poucos_clusters.py.
- **Resultados:** EX_WCR_TT.csv, EX_WCR_PT.csv, EX_WCR_TP.csv e EX_WCR_SFL.csv.
- **Validação:** o J e o CR1 por município reproduzem exatamente E1. No T→T, J = 5,674, EP = 2,263, p = 0,012.
- **Método:** WCR com pesos de Webb, 9.999 réplicas, semente 20261123, H0: J = 0 imposta. A implementação usa o algoritmo rápido por agregados de cluster.

| Amostra | J | CR1 município (p) | WCR município (p) | Municípios tratados | CR1 UF (p) | WCR UF (p) | UFs tratadas | Critério |
|---|---|---|---|---|---|---|---|---|
| T→T | +5,67 | 0,012 | **0,006** | 93 | 0,024 | 0,064 | 16 | CUMPRIDO |
| SFL→SFL | +6,91 | 0,084 | **0,025** | 34 | 0,136 | 0,118 | 10 | CUMPRIDO |
| P→T | +5,51 | < 0,001 | **< 0,001** | 449 | < 0,001 | < 0,001 | 25 | CUMPRIDO |
| T→P | +6,97 | < 0,001 | **< 0,001** | 209 | < 0,001 | < 0,001 | 22 | CUMPRIDO |

**Nota sobre os dados:** o agrupamento por UF tem 31 grupos, e não 27, porque 6 unidades do painel têm CO_UNIDADE com prefixo alfabético (CE, ES, MG, SC). Elas somam 0,009% do estoque e não têm nenhum evento. Ficaram como grupos próprios, sem efeito prático.

## Leitura
1. Com inferência adequada para poucos clusters tratados, o efeito se mantém nos quatro recortes. O critério pré-registrado foi cumprido em todos.
2. O SFL→SFL passa a ter p de 0,025 pelo WCR; com o CR1, era 0,084. A evidência sobe de moderada para forte nesse critério. Ainda assim, a magnitude depende de Porto Alegre: sem esse município, o J cai para +2,8 (verificação 27).
3. **Teste mais exigente (UF, 10 a 25 clusters tratados):**
   - P→T e T→P continuam com p < 0,001;
   - T→T fica em 0,064 (WCR) e SFL→SFL em 0,118;
   - nos recortes entre terceiros, a precisão é menor quando a correlação é admitida no nível do estado inteiro.
