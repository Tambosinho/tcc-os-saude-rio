"""00_PROTOCOLO_FASE1.md, item 1.6: Holm (FWER) e Benjamini-Hochberg (FDR) a 5% dentro de cada familia.
P-valores lidos dos arquivos de resultado ja gravados; nenhum teste e refeito.
- p_wcr = 0 com B = 9.999 e tratado como 1/(B+1) = 0,0001 (limite superior).
- R1 (diferenca trocado - mantido) so tem IC bootstrap percentil 95% gravado (+2,9 a +14,3); sem p exato.
  Entra na familia como 'p < 0,05' e a decisao e verificada por limite: com RAIS no menor posto, Holm exige p_R1 < 0,05.
- Placebo y4 (F2) e teste de nao rejeicao, fora do ajuste (protocolo)."""
import os, pandas as pd, numpy as np
D = os.path.expanduser("~/mnt/TCC/03. Dados")
OUT = f"{D}/17. Revisao 5.0 - Fase 1/02. Resultados"
def lc(p, **f):
    t = pd.read_csv(f"{D}/{p}", encoding="utf-8-sig")
    for k, v in f.items(): t = t[t[k] == v]
    assert len(t) == 1, (p, f, len(t)); return t.iloc[0]
L = []
def add(fam, teste, arq, col, **f):
    r = lc(arq, **f); p = float(r[col]); L.append(dict(familia=fam, teste=teste, coef=r.get("coef", r.get("J", np.nan)), p=max(p, 1 / 10000), arquivo=arq))
M = "09. CNES-PF mensal (trocas)/03. Resultados/M_resultados_mensal.csv"
add("F1", "Painel anual principal (M2, permanencia na unidade)", "04. CNES Profissionais (H1)/03. Resultados/5.2_painel_principal.csv", "p_wcr", modelo="M2 + variacao do estoque (principal)", regressor="troca")
for y in ["y1", "y2", "y3"]: add("F1", f"Painel mensal, J em {y}", M, "p_wcr", regressor="J", desfecho=y, especificacao="M-J principal")
add("F1", "Rotatividade no trimestre da troca (T0, 2019-2022)", "10. Indicador de rotatividade (pre-registrado)/02. Resultados/R3_resultados.csv", "p_wcr", regressor="T0_2019_22")
r = lc("14. Rio - frentes de valor/10. RAIS 2022 rescisao/02. Resultados/RAIS22_resultados.csv", universo="PRINCIPAL: OS, medico+enfermeiro ESF")
L.append(dict(familia="F2", teste="RAIS 2022, demissoes sem justa causa na janela (Poisson)", coef=r.razao_medias, p=float(r.p_poisson), arquivo="RAIS22_resultados.csv"))
L.append(dict(familia="F2", teste="R1, excesso trocado - mantido (so IC bootstrap: +2,9 a +14,3)", coef=7.93, p=np.nan, arquivo="CS_resultados_R1_R3_R4.csv"))
add("F3", "Segunda etapa permanencia -> ICSAP (S1)", "04. CNES Profissionais (H1)/03. Resultados/5.5_segunda_etapa.csv", "p_wcr", especificacao="S1 desfecho em t", desfecho="ICSAP (/10 mil hab.)")
L.append(dict(familia="F3", teste="Salto da ICSAP (depois - antes, principal, 999 rep.)", coef=-1.49, p=0.357, arquivo="RELATORIO_A1.md (tabela principal)"))
P = "11. Pre-natal por bairro (pre-registrado)/03. Resultados/"
add("F3", "Pre-natal P-1 (Y1)", P + "P1_resultados.csv", "p_wcr", regressor="EXP", desfecho="Y1", especificacao="P-1 principal")
add("F3", "Pre-natal P-2 (Y1, cluster AP)", P + "P2_resultados.csv", "p_wcr", regressor="DOSE", desfecho="Y1", cluster="AP")
N = "13. Expansao nacional (viabilidade)/03. Resultados/"
for tp in ["PT", "TP", "TT", "SFL"]: add("F4", f"Nacional, troca {tp} (WCR por municipio)", N + f"EX_WCR_{tp}.csv", "p_wcr", cluster="municipio")
T = pd.DataFrame(L)
def holm(p):
    o = np.argsort(p); m = len(p); a = np.empty(m); run = 0
    for i, j in enumerate(o): run = max(run, min(1, (m - i) * p[j])); a[j] = run
    return a
def bh(p):
    o = np.argsort(p)[::-1]; m = len(p); a = np.empty(m); run = 1
    for i, j in enumerate(o): run = min(run, (m / (m - i)) * p[j]); a[j] = run
    return a
res = []
for f, g in T.groupby("familia", sort=True):
    g = g.copy(); ok = g.p.notna()
    if f == "F2":   # R1 sem p exato: m = 2; RAIS no menor posto (p ~ 1e-170)
        g.loc[ok, "p_holm"] = np.minimum(1, 2 * g.loc[ok, "p"]); g.loc[ok, "p_bh"] = g.loc[ok, "p_holm"]
        g.loc[~ok, "p_holm"] = np.nan; g.loc[~ok, "p_bh"] = np.nan
        g["rejeita_holm"] = np.where(ok, g.p_holm < .05, "sim, se p_R1 < 0,05 (IC 95% exclui zero)")
        g["rejeita_bh"] = g["rejeita_holm"]
    else:
        g["p_holm"] = holm(g.p.values); g["p_bh"] = bh(g.p.values)
        g["rejeita_holm"] = g.p_holm < .05; g["rejeita_bh"] = g.p_bh < .05
    res.append(g)
R = pd.concat(res)
R.to_csv(f"{OUT}/F1_16_multiplicidade.csv", index=False, encoding="utf-8-sig")
with pd.option_context("display.width", 250, "display.max_colwidth", 70):
    print(R[["familia", "teste", "coef", "p", "p_holm", "p_bh", "rejeita_holm", "rejeita_bh"]].to_string(index=False))
