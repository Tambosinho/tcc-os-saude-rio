"""#11: confere a reprodução de y1, descreve as ausências por janela e reestima o modelo (2) com y1_r3 e y1_r6."""
import os, sys, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/20. Revisao 7.0 - Bloco 6/02. Resultados"
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts"); sys.path.insert(0, f"{D}/17. Revisao 5.0 - Fase 1/01. Scripts")
import est_fase5 as E5
from f1_comum import eventos, kmat
B = int(sys.argv[1]) if len(sys.argv) > 1 else 999
o = pd.read_csv(f"{D}/09. CNES-PF mensal (trocas)/03. Resultados/painel_ap_mes.csv", dtype={"AP": str})
r = pd.read_csv(f"{OUT}/R11_painel_ap_mes_ausencias.csv", dtype={"AP": str})
m = o.merge(r, on=["AP", "ym"], suffixes=("", "_n"))
print("linhas", len(m), "| max |y1 - y1_n|", round((m.y1 - m.y1_n).abs().max(), 9), "| estoque igual:", (m.estoque == m.estoque_n).all())
T = eventos(); K = kmat(m, T)
for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
    m[c] = ((K >= lo) & (K <= hi)).sum(axis=1).astype(float)
m["ano"] = m.ym
longe = (np.nan_to_num(np.abs(K), nan=99).min(axis=1) > 12)
dist = pd.read_csv(f"{OUT}/R11_distribuicao_ausencias_ap_mes.csv", dtype={"AP": str}).merge(m[["AP", "ym", "J"]].assign(longe=longe), on=["AP", "ym"])
cols = ["volta_L2", "volta_L3", "volta_L4_6", "volta_L7_12", "volta_L13mais", "nao_volta"]
tab = []
for nome, s in [("janela da troca (0 a +2)", dist.J > 0), ("meses a mais de 12 de qualquer troca", dist.longe), ("todos os meses", dist.J >= 0)]:
    x = dist[s]; tot = x.saidas.sum(); row = dict(grupo=nome, saidas=int(tot))
    row.update({c: round(100 * x[c].sum() / tot, 1) for c in cols}); tab.append(row)
tab = pd.DataFrame(tab); print(tab.to_string(index=False)); tab.to_csv(f"{OUT}/R11_distribuicao_por_janela.csv", index=False, encoding="utf-8-sig")
MJ = ["J", "P3", "Bpre", "Bpost"]; res = []
YS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["y1", "y1_r3", "y1_r6"]
for y in YS:
    for x in E5.estimar(m, y, MJ, testar=["J"] if B > 999 else ["J", "P3"], B=B):
        x.update(desfecho=y, media_fora=m.loc[longe, y].mean()); res.append(x)
        print(f"{y:6s} {x['regressor']:3s} {x['coef']:6.3f} ({x['ep']:.3f}) p={x['p_wcr']:.4f} média longe={x['media_fora']:.2f}", flush=True)
pd.DataFrame(res).to_csv(f"{OUT}/R11_resultados_" + "_".join(YS) + f"_B{B}.csv", index=False, encoding="utf-8-sig")
