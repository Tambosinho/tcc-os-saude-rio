"""T4b (pre-registro 01_PRE_REGISTRO_ITENS_4_5.md): tempo de casa acumulado no estoque de dez/t+1.
Tempo de casa = dezembros consecutivos na mesma unidade como profissional da ESF (mesma regra do script 24), contando t+1.
Desfechos: media e % com 3+ anos, no estoque sem residentes. Event study k=-2..+2 (mesma construcao da 5.3), ano >= 2013, M2."""
import os, numpy as np, pandas as pd
from comum import APOIO
import est_fase5 as E5
from obj_comum import OUT, TRO
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
b["residente"] = b.residente.astype(str) == "True"
u = b[["ano", "CPF_PROF", "CNES_unificado"]].drop_duplicates().sort_values(["CPF_PROF", "CNES_unificado", "ano"])
quebra = (u.groupby(["CPF_PROF", "CNES_unificado"]).ano.diff() != 1).cumsum()
u["tempo_casa"] = u.groupby(quebra).cumcount() + 1
x = b[~b.residente].drop_duplicates(["ano", "CPF_PROF", "CNES_unificado"]).merge(u, on=["ano", "CPF_PROF", "CNES_unificado"])
g = x.groupby(["AP", "ano"]).agg(tempo_medio=("tempo_casa", "mean"), pct_3mais=("tempo_casa", lambda s: 100 * (s >= 3).mean())).reset_index()
d = E5.painel().merge(g, on=["AP", "ano"]); d = d[d.ano >= 2013].copy()
K = [-2, -1, 0, 1, 2]; nome = {k: (f"k_m{abs(k)}" if k < 0 else f"k_p{k}") for k in K}
for k in K: d[nome[k]] = [float((y - k) in TRO.get(a, [])) for a, y in zip(d.AP, d.ano)]
xs = [nome[k] for k in K]; res = []
for y in ["tempo_medio", "pct_3mais"]:
    for r in E5.estimar(d, y, xs, ["var_estoque"], B=9999):
        r.update(desfecho=y, k=K[xs.index(r["regressor"])], media_ref=d.loc[d[xs].sum(axis=1) == 0, y].mean()); res.append(r)
        print(f"{y:12s} k={r['k']:+d} {r['coef']:7.3f} ({r['ep']:.3f}) p={r['p_wcr']:.4f} n={r['n']} media ref={r['media_ref']:.2f}", flush=True)
o = pd.DataFrame(res)
for y in ["tempo_medio", "pct_3mais"]:
    q = o[o.desfecho == y].set_index("k").coef; print(y, "razao k+2/k0 =", round(q[2] / q[0], 2))
o.to_csv(os.path.join(OUT, "T4b_tempo_de_casa.csv"), index=False, encoding="utf-8-sig")
