"""Versão 7.0, comentário #26 (Leon): resilição do contrato da Viva Rio na AP 3.3 (21/02/2020; mês 0 = mar/2020), sem troca de entidade.
(a) saída da unidade, saída da ESF e mudança de vínculo na AP 3.3 nos meses -3 a +3, contra a base da própria AP;
(b) posição do excesso de 0 a +2 entre todas as janelas de três meses da AP 3.3 longe de eventos;
(c) coeficiente próprio do evento no modelo (2), com as 20 trocas;
(d) mudança de empregador (raiz do CNPJ) entre k-1 e k+3, como no item 2.3 da Fase 2. Só agregados."""
import os, sys, pickle, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/20. Revisao 7.0 - Bloco 6/02. Resultados"
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts"); sys.path.insert(0, f"{D}/17. Revisao 5.0 - Fase 1/01. Scripts")
import est_fase5 as E5
from f1_comum import eventos, kmat, idx
B = int(sys.argv[1]) if len(sys.argv) > 1 else 999
d = pd.read_csv(f"{D}/09. CNES-PF mensal (trocas)/03. Resultados/painel_ap_mes.csv", dtype={"AP": str}); d["ano"] = d.ym
T = eventos(); R = ("3.3", 202003)
KT = kmat(d, T); KR = kmat(d, [R])[:, 0]
perto = (np.nan_to_num(np.abs(KT), nan=99).min(axis=1) <= 12) | (np.nan_to_num(np.abs(KR), nan=99) <= 12)
a = d[d.AP == "3.3"].copy(); a["k"] = KR[d.AP == "3.3"]; a["perto"] = perto[d.AP == "3.3"]
base = a[~a.perto][["y1", "y2", "y3"]].mean()
print("AP 3.3: meses de base", (~a.perto).sum(), "| médias de base", base.round(2).to_dict())
tab = a[a.k.between(-3, 3)][["ym", "k", "estoque", "y1", "y2", "y3"]].round(2)
print(tab.to_string(index=False))
exc = {y: a[a.k.between(0, 2)][y].mean() - base[y] for y in ["y1", "y2", "y3"]}
print("excesso médio 0 a +2 sobre a base:", {y: round(v, 2) for y, v in exc.items()})
# (b) janelas de três meses consecutivos longe de eventos (todas as AP e só a 3.3)
def janelas(df):
    out = []
    for ap, g in df.groupby("AP"):
        g = g.sort_values("ym"); v = g.y1.values; p = g.perto.values; b = g[~g.perto].y1.mean()
        for i in range(len(g) - 2):
            if not p[i:i + 3].any(): out.append(dict(AP=ap, exc=v[i:i + 3].mean() - b))
    return pd.DataFrame(out)
d["perto"] = perto; J3 = janelas(d)
r33 = J3[J3.AP == "3.3"].exc
print(f"(b) janelas sem evento: AP 3.3 n={len(r33)}, P90={r33.quantile(.9):.2f}, máx={r33.max():.2f}; todas as AP n={len(J3)}, P90={J3.exc.quantile(.9):.2f}, máx={J3.exc.max():.2f}; "
      f"excesso da resilição {exc['y1']:.2f}: maior que {100*(r33 < exc['y1']).mean():.0f}% (3.3) e {100*(J3.exc < exc['y1']).mean():.0f}% (todas)")
# (c) coeficiente próprio no modelo (2)
for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
    d[c] = ((KT >= lo) & (KT <= hi)).sum(axis=1).astype(float); d[c + "_R"] = ((KR >= lo) & (KR <= hi)).astype(float)
res = []
for y in ["y1", "y2", "y3"]:
    for x in E5.estimar(d, y, ["J", "P3", "Bpre", "Bpost", "J_R", "P3_R", "Bpre_R", "Bpost_R"], testar=["J", "J_R"], B=B):
        x.update(desfecho=y); res.append(x); print(f"(c) {y} {x['regressor']:4s} {x['coef']:6.2f} ({x['ep']:.2f}) p={x['p_wcr']:.4f}", flush=True)
pd.DataFrame(res).to_csv(f"{OUT}/R26_modelo.csv", index=False, encoding="utf-8-sig")
# (d) empregador
M, V = pickle.load(open(os.path.expanduser("~/work/f23cache.pkl"), "rb"))
def add(ym, k):
    y, m = divmod(ym, 100); m += k; y += (m - 1) // 12; m = (m - 1) % 12 + 1; return y * 100 + m
pessoas = {ym: set(g.index.get_level_values(0)) for ym, g in M.items()}
def classifica(ap, s, h):
    x = M[s]; y = M[add(s, h)]; x = x[x.AP == ap]; n = len(x)
    j = x.join(y[["emp"]].rename(columns={"emp": "emp_h"}), how="left")
    mesma = j.emp_h.notna(); ind = mesma & ((j.emp == "?") | (j.emp_h == "?"))
    A = (mesma & ~ind & (j.emp != j.emp_h)).sum(); Bq = (mesma & ~ind & (j.emp == j.emp_h)).sum()
    fora = j[~mesma]; noMun = ~fora.index.get_level_values(0).isin(pessoas[add(s, h)])
    return dict(n=n, A=A / n, B=Bq / n, IND=ind.sum() / n, C=(~noMun).sum() / n, D=noMun.sum() / n, A_AB=A / (A + Bq) if A + Bq else np.nan)
s = add(R[1], -1); emp = {h: classifica("3.3", s, h) for h in (3, 6)}
print("(d) AP 3.3, de fev/2020 a k+3:", {k: round(v, 3) for k, v in emp[3].items()}, "| k+6:", {k: round(v, 3) for k, v in emp[6].items()})
# composição do empregador em k-1 e k+3 (participação das raízes de CNPJ, sem nomes)
for h in (0, 3):
    x = M[add(s, h)]; x = x[x.AP == "3.3"].emp.value_counts(normalize=True).head(4).round(3)
    print(f"    empregadores em k{h-1:+d}:", x.to_dict())
pd.DataFrame([dict(horizonte=h, **emp[h]) for h in (3, 6)]).to_csv(f"{OUT}/R26_empregador.csv", index=False, encoding="utf-8-sig")
tab.to_csv(f"{OUT}/R26_serie_ap33.csv", index=False, encoding="utf-8-sig")
