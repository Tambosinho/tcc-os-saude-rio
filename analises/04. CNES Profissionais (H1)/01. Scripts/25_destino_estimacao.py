"""C2 (etapa 2): efeito da troca sobre cada destino e sobre a permanencia por tempo de casa.
Painel AP x transicao (medicos + enfermeiros, sem residentes), mesma especificacao M2 da Fase 5: EF de AP e ano,
variacao do estoque (da etapa 4.3), transicoes com >= 30 vinculos, EP por AP, WCR Webb 9.999.
Destinos: % dos vinculos de dez/t em cada destino em dez/t+1 (somam 100). Tempo de casa: so t >= 2013, celulas >= 20 vinculos."""
import os, numpy as np, pandas as pd
from comum import APOIO, RES
import est_fase5 as E5
d = pd.read_csv(os.path.join(APOIO, "painel_destinos_esf.csv.gz"), dtype={"AP": str})
base = E5.painel()[["AP", "ano", "troca", "var_estoque", "vinculos_t"]]
res = []
def roda(s, y, grupo, B=9999):
    r = E5.estimar(s, y, ["troca"], ["var_estoque"], testar=["troca"], B=B)[0]
    r.update(analise=grupo, desfecho=y, media_sem_troca=round(s[s.troca == 0][y].mean(), 1)); res.append(r)
    print(f"{grupo:22s} {y:40s} {r['coef']:6.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} | media sem troca {r['media_sem_troca']} n={r['n']}", flush=True)
# destinos
sh = pd.crosstab([d.AP, d.para], d.destino, normalize="index").mul(100).reset_index().rename(columns={"para": "ano"})
sh["4 fora da ESF no Rio (4a+4b+4c)"] = sh[[c for c in sh.columns if str(c).startswith("4")]].sum(axis=1)
sh["sai da unidade e segue na ESF (2+3)"] = sh[[c for c in sh.columns if str(c)[:1] in "23"]].sum(axis=1)
s = base.merge(sh, on=["AP", "ano"], how="left")
for y in [c for c in sh.columns if c not in ("AP", "ano")]:
    roda(s, y, "destino")
s.to_csv(os.path.join(RES, "C2_destinos_ap_transicao.csv"), index=False, encoding="utf-8-sig")
# tempo de casa
q = d[d.de >= 2013].groupby(["AP", "para", "faixa_casa"]).agg(n=("destino", "size"), perm=("destino", lambda x: 100 * x.str.startswith("1").mean())).reset_index().rename(columns={"para": "ano"})
for f in ["1 ano", "2 anos", "3+ anos"]:
    s2 = base.merge(q[(q.faixa_casa == f) & (q.n >= 20)], on=["AP", "ano"])
    roda(s2, "perm", f"tempo de casa {f}")
pd.DataFrame(res)[["analise", "desfecho", "coef", "ep", "p_wcr", "media_sem_troca", "n", "clusters"]].to_csv(
    os.path.join(RES, "C2_destinos_e_tempo_de_casa.csv"), index=False, encoding="utf-8-sig")
