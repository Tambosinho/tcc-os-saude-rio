"""00_PROTOCOLO_FASE2_itens22_23.md, item 2.2: M-JP nos desfechos de equipe. Uso: python 05_estima_equipes.py [a|b|vac]"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2/01. Scripts"))
sys.path.insert(0, os.path.expanduser("~/mnt/TCC/03. Dados/17. Revisao 5.0 - Fase 1/01. Scripts"))
from f1_comum import *
OUT2 = os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2/02. Resultados")
T = eventos()
PR = [("1.0", 202406), ("1.0", 202606), ("2.1", 202504), ("2.1", 202604), ("2.2", 202303), ("2.2", 202503), ("2.2", 202603),
      ("3.1", 202304), ("3.1", 202504), ("3.1", 202604), ("3.2", 202309), ("3.2", 202509), ("3.3", 202305), ("3.3", 202505), ("3.3", 202605),
      ("4.0", 202405), ("4.0", 202605), ("5.1", 202307), ("5.1", 202507), ("5.2", 202305), ("5.2", 202505), ("5.2", 202605), ("5.3", 202308), ("5.3", 202508)]
d = pd.read_csv(f"{OUT2}/painel_equipes_ap_mes.csv", dtype={"AP": str}); d["ano"] = d.ym
d = d[d.equipes >= 10].sort_values(["AP", "ym"]).reset_index(drop=True)
def ind(df, evs, suf):
    K = kmat(df, evs)
    for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
        df[c + suf] = ((K >= lo) & (K <= hi)).sum(axis=1).astype(float)
    return [c + suf for c in ["J", "P3", "Bpre", "Bpost"]]
df = d.copy(); xt = ind(df, T, "_T"); xp = ind(df, PR, "_P"); df["J_TP"] = df.J_T + df.J_P
modo = sys.argv[1] if len(sys.argv) > 1 else "a"
ys = {"a": ["z1", "z2"], "b": ["z3", "z4", "z5"]}.get(modo, [])
out = []
for y in ys:
    s = df.dropna(subset=[y])
    m = Modelo(s, y, xt + xp)
    for v in ["J_T", "J_P", "P3_T"]:
        b, se = m.coef(v); p = m.wcr([v])[1]
        out.append(dict(desfecho=y, regressor=v, coef=b, ep=se, p_wcr=p, dmd80=3.15 * se, n=len(m.s), media_dep=s[y].mean()))
        print(y, v, round(b, 3), round(se, 3), round(p, 4), flush=True)
    if y in ("z1", "z2"):
        m2 = Modelo(s, y, ["J_T", "J_TP"] + [x for x in xt + xp if x not in ("J_T", "J_P")])
        b, se = m2.coef("J_T"); p = m2.wcr(["J_T"])[1]
        out.append(dict(desfecho=y, regressor="J_T - J_P", coef=b, ep=se, p_wcr=p, dmd80=3.15 * se, n=len(m2.s), media_dep=s[y].mean()))
        print(y, "J_T-J_P", round(b, 3), round(se, 3), round(p, 4), flush=True)
if out: pd.DataFrame(out).to_csv(f"{OUT2}/F2_22_equipes_{modo}.csv", index=False, encoding="utf-8-sig")
if modo == "vac":
    v = pd.read_csv(f"{OUT2}/vacancia_medica_perdas.csv", dtype={"AP": str})
    K = kmat(v.assign(AP=v.AP, ym=v.ym), T); Kp = kmat(v, PR)
    v["janela_troca"] = ((K >= 0) & (K <= 2)).any(axis=1)
    v["fora"] = ~((np.abs(K) <= 12).any(axis=1) | (np.abs(Kp) <= 12).any(axis=1))
    v["janela_prorrog"] = ((Kp >= 0) & (Kp <= 2)).any(axis=1)
    r = []
    for g, s in [("troca k0-2", v[v.janela_troca]), ("prorrogacao k0-2", v[v.janela_prorrog]), ("fora de +-12 de qualquer evento", v[v.fora])]:
        rep = s[s.situacao == "reposto"].meses_sem_medico
        r.append(dict(grupo=g, perdas=len(s), repostas=len(rep), desativadas=(s.situacao == "equipe desativada").sum(), censuradas=(s.situacao == "censurado").sum(),
                      reposto_no_mesmo_mes=(rep == 0).mean(), mediana_meses=rep.median(), p75=rep.quantile(.75), p90=rep.quantile(.9), pct_3m_ou_mais=(rep >= 3).mean()))
    r = pd.DataFrame(r); r.to_csv(f"{OUT2}/F2_22_vacancia.csv", index=False, encoding="utf-8-sig"); print(r.round(3).to_string(index=False))
