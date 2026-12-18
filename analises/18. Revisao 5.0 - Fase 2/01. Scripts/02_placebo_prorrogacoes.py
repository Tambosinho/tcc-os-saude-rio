"""00_PROTOCOLO_FASE2_item21.md: placebo contemporaneo das prorrogacoes (M-JP). Uso: python 02_placebo_prorrogacoes.py [principal|ev|sens]"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/mnt/TCC/03. Dados/17. Revisao 5.0 - Fase 1/01. Scripts"))
from f1_comum import *
OUT2 = os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2/02. Resultados")
d = pd.read_csv(f"{OUT2}/painel_ap_mes_2018_2026.csv", dtype={"AP": str}); d["ano"] = d.ym
d = d[d.estoque >= 10].sort_values(["AP", "ym"]).reset_index(drop=True)
T = eventos()
PR = [("1.0", 202406, 24), ("1.0", 202606, 24), ("2.1", 202504, 12), ("2.1", 202604, 24),
      ("2.2", 202303, 24), ("2.2", 202503, 12), ("2.2", 202603, 24), ("3.1", 202304, 24), ("3.1", 202504, 12), ("3.1", 202604, 24),
      ("3.2", 202309, 24), ("3.2", 202509, 24), ("3.3", 202305, 24), ("3.3", 202505, 12), ("3.3", 202605, 24),
      ("4.0", 202405, 24), ("4.0", 202605, 24), ("5.1", 202307, 24), ("5.1", 202507, 24),
      ("5.2", 202305, 24), ("5.2", 202505, 12), ("5.2", 202605, 24), ("5.3", 202308, 24), ("5.3", 202508, 24)]
assert len(PR) == 24 and len(T) == 20
def ind(df, evs, suf):
    K = kmat(df, evs)
    for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
        df[c + suf] = ((K >= lo) & (K <= hi)).sum(axis=1).astype(float)
    return [c + suf for c in ["J", "P3", "Bpre", "Bpost"]]
def roda(nome, pr, ys=("y1", "y2", "y3"), dif=True):
    df = d.copy(); xt = ind(df, T, "_T"); xp = ind(df, [(a, m) for a, m, _ in pr], "_P"); out = []
    for y in ys:
        m = Modelo(df, y, xt + xp)
        for v in ["J_T", "J_P", "P3_P"]:
            b, se = m.coef(v); p = m.wcr([v])[1]
            out.append(dict(especificacao=nome, desfecho=y, regressor=v, coef=b, ep=se, p_wcr=p, dmd80=3.15 * se, n=len(m.s), eventos_P=len(pr)))
            print(nome, y, v, round(b, 3), round(se, 3), round(p, 4), flush=True)
        if dif and y == "y1":   # C2.1b: J_T - J_P, reparametrizado
            df2 = df.copy(); df2["J_TP"] = df2.J_T + df2.J_P
            m2 = Modelo(df2, y, ["J_T", "J_TP"] + [x for x in xt + xp if x not in ("J_T", "J_P")])
            b, se = m2.coef("J_T"); p = m2.wcr(["J_T"])[1]
            out.append(dict(especificacao=nome, desfecho=y, regressor="J_T - J_P", coef=b, ep=se, p_wcr=p, dmd80=3.15 * se, n=len(m2.s), eventos_P=len(pr)))
            print(nome, y, "J_T-J_P", round(b, 3), round(se, 3), round(p, 4), flush=True)
    return out
modo = sys.argv[1] if len(sys.argv) > 1 else "principal"
if modo == "principal":
    pd.DataFrame(roda("principal", PR)).to_csv(f"{OUT2}/F2_21_placebo_prorrogacoes.csv", index=False, encoding="utf-8-sig")
elif modo == "ev":
    df = d.copy(); xt = ind(df, T, "_T"); df, cols = marca_es(df, [(a, m) for a, m, _ in PR], -3, 3, "p")
    m = Modelo(df, "y1", xt + cols); r = []
    for v in cols:
        b, se = m.coef(v); p = m.wcr([v], B=2999)[1]; r.append(dict(k=v, coef=b, ep=se, p_wcr_2999=p)); print(v, round(b, 2), round(se, 2), round(p, 3), flush=True)
    pd.DataFrame(r).to_csv(f"{OUT2}/F2_21_event_study_prorrogacoes.csv", index=False, encoding="utf-8-sig")
elif modo == "sens":
    r = []
    r += roda("S1 so 24 meses", [e for e in PR if e[2] == 24], ys=("y1",), dif=False)
    r += roda("S2 sem 2026", [e for e in PR if e[1] < 202601], ys=("y1",), dif=False)
    r += roda("S3 sem 2023 no painel original", [e for e in PR if e[1] > 202306], ys=("y1",), dif=False)
    pd.DataFrame(r).to_csv(f"{OUT2}/F2_21_sensibilidades.csv", index=False, encoding="utf-8-sig")
