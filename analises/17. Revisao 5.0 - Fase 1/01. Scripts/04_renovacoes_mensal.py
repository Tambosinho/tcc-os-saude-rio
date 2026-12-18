"""00_PROTOCOLO_FASE1.md, item 1.4: renovacoes de 2014-2015 no painel mensal 2010-2016.
Data de inicio de cada renovacao conferida no Termo de Encerramento do contrato anterior (OCR, 24/11/2026; regra m0: dia > 15 -> mes seguinte):
  2.1 CG 006/2009, 3.1 CG 005/2009, 3.3 CG 004/2009: termo final 31/10/2014 -> inicio 01/11/2014 (m0 201411)
  5.3 CG 001/2009 (SPDM): termo final 06/10/2014 -> inicio 07/10/2014 (m0 201410)
  3.2 CG 020/2010 (SPDM): vigencia ate 31/08/2015 -> 01/09/2015 (m0 201509)
  4.0 CG 004/2011 (IABAS): vigencia em 30/07/2015 -> 31/07/2015 (m0 201508)
  5.1 CG 002/2011 e 5.2 CG 003/2011 (IABAS): termo final 30/06/2015 -> 01/07/2015 (m0 201507)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_comum import *
d = pd.read_csv(f"{P09}/painel_ap_mes_2010_2016.csv", dtype={"AP": str}); d["ano"] = d.ym; d = d[d.estoque >= 10].reset_index(drop=True)
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True); t["m0"] = t.dt.map(mes0)
TROC = [(a, int(m)) for a, m in t[t.m0 <= 201512][["AP", "m0"]].values]
REN = [("2.1", 201411), ("3.1", 201411), ("3.3", 201411), ("5.3", 201410), ("3.2", 201509), ("4.0", 201508), ("5.1", 201507), ("5.2", 201507)]
MESMA = [("5.3", 201410), ("3.2", 201509), ("4.0", 201508), ("5.1", 201507), ("5.2", 201507)]   # mesma entidade juridica (B4)
def ind(df, evs, suf):
    K = kmat(df, evs)
    for c, lo, hi in [("J", 0, 2), ("P3", -3, -1), ("Bpre", -12, -4), ("Bpost", 4, 12)]:
        df[c + suf] = ((K >= lo) & (K <= hi)).sum(axis=1).astype(float)
    return [c + suf for c in ["J", "P3", "Bpre", "Bpost"]]
res = []
for nome, ren in [("8 renovacoes", REN), ("5 renovacoes, mesma entidade juridica", MESMA)]:
    df = d.copy(); xt = ind(df, TROC, "_t"); xr = ind(df, ren, "_r")
    for y in ["y1", "y3"]:
        m = Modelo(df, y, xr + xt)
        for v in ["J_r", "P3_r", "J_t"]:
            b, se = m.coef(v); p = m.wcr([v])[1]
            res.append(dict(amostra=nome, desfecho=y, regressor=v, coef=b, ep=se, p_wcr=p, n=len(m.s), dmd80=3.15 * se))
            print(nome, y, v, round(b, 2), round(se, 2), round(p, 4), flush=True)
pd.DataFrame(res).to_csv(f"{OUT}/F1_14_renovacoes_mensal.csv", index=False, encoding="utf-8-sig")
