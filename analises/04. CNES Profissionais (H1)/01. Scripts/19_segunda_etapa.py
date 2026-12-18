"""Etapa 5.5: segunda etapa da H1 - a permanencia das equipes se associa a ICSAP e pre-natal?
Painel AP-ano. Permanencia = transicao dez/t-1 -> dez/t (perm10 = permanencia na unidade / 10, ou seja,
coeficiente por +10 p.p.). Desfechos da Parte 2 (painel_full.csv + icsap_ap_ano.csv, mesmas definicoes de testes.py).
S1: desfecho no ano t (mesmo ano da transicao); S2: desfecho no ano t+1 (efeito defasado).
S3: desfecho em t com troca (ano t) e permanencia juntas, para ver se a troca perde forca quando a permanencia entra.
EF de AP e ano, EP por AP, WCR Webb. Associacao, nao efeito causal: a permanencia nao e aleatoria."""
import os, pandas as pd
from comum import RES, BASE
import est_fase5 as E
P2 = os.path.join(os.path.dirname(BASE), "02. Parte 2 - scripts")
d = pd.read_csv(os.path.join(P2, "painel_full.csv"), dtype={"AP": str})
ic = pd.read_csv(os.path.join(P2, "icsap_ap_ano.csv"), dtype={"AP": str})
d = d.merge(ic, on=["ano", "AP"], how="left")
d["icsap_tx"] = d.icsap / d.pop_estimada * 1e4; d["icsap_pct"] = 100 * d.icsap / d.intern
d["cob"] = d.cob_raw.clip(upper=100) / 10
d = d.sort_values(["AP", "ano"])
for c in ["icsap_tx", "icsap_pct", "pct_pn_7mais"]:
    d[c + "_t1"] = d.groupby("AP")[c].shift(-1)
p = E.painel()[["AP", "ano", "perm_unidade", "perm_AP", "troca", "var_estoque", "vinculos_t"]]
p["perm10"] = p.perm_unidade / 10; p["permAP10"] = p.perm_AP / 10
s = p.merge(d, on=["AP", "ano"], how="left")
s.to_csv(os.path.join(RES, "5.5_painel_segunda_etapa.csv"), index=False, encoding="utf-8-sig")
outs = [("icsap_tx", "ICSAP (/10 mil hab.)"), ("icsap_pct", "ICSAP (% das internacoes)"), ("pct_pn_7mais", "Pre-natal 7+ consultas (%)")]
res = []
def run(esp, y, yn, xs, ctrl=(), testar=None, B=9999, amostra=s):
    for r in E.estimar(amostra, y, xs, ctrl, testar=testar or xs, B=B):
        r.update(especificacao=esp, desfecho=yn); res.append(r)
        print(f"{esp:44s} {yn:28s} {r['regressor']:8s} {r['coef']:7.3f} ({r['ep']:.3f}) p={r['p_wcr']:.3f} n={r['n']}", flush=True)
for y, yn in outs:
    run("S1 desfecho em t", y, yn, ["perm10"])
    run("S2 desfecho em t+1", y + "_t1", yn, ["perm10"])
for y, yn in outs:
    run("S1b desfecho em t + cobertura", y, yn, ["perm10"], ["cob"], testar=["perm10"], B=999)
    run("S1c permanencia na AP", y, yn, ["permAP10"], B=999)
for y, yn in outs[:2]:
    run("S3a desfecho em t ~ troca", y, yn, ["troca"], B=999)
    run("S3b desfecho em t ~ troca + permanencia", y, yn, ["troca", "perm10"], B=999)
o = pd.DataFrame(res)[["especificacao", "desfecho", "regressor", "coef", "ep", "p_wcr", "n", "clusters"]]
o.to_csv(os.path.join(RES, "5.5_segunda_etapa.csv"), index=False, encoding="utf-8-sig")
print("\nMedias de referencia:", s[["icsap_tx", "icsap_pct", "pct_pn_7mais"]].mean().round(2).to_dict())
