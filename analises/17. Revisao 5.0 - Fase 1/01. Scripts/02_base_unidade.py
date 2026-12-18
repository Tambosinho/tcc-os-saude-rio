"""00_PROTOCOLO_FASE1.md, item 1.3 T4: excesso agregado em tres meses com tres definicoes de base.
Mesma medida do bloco 1: estoque da unidade em s-1 ausente da unidade em s+2 e s+3; AP-mes; base por AP ponderada pelo estoque das trocas."""
import os, sys, time, numpy as np, pandas as pd
T0 = time.time(); D = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro
M = f"{D}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"; OUT = f"{D}/17. Revisao 5.0 - Fase 1/02. Resultados"
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); REC = mapa_recadastro()
c["CNES_u"] = c.CNES.replace(REC); cesf = c[(c.tem_esf == "True") & c.AP_fixa.notna()]
TR = pd.read_csv(f"{D}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv", dtype=str)
TR["AP"] = TR.troca.str.split("/").str[0]; seq = lambda ym: (ym // 100) * 12 + ym % 100 - 1; ym_ = lambda s: (s // 12) * 100 + s % 12 + 1
TR["s0"] = TR.m0.astype(int).map(seq)
S0, S1 = seq(201806), seq(202306); E = {}; APU = {}
for s in range(S0, S1 + 1):
    ym = ym_(s); f = pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz", dtype=str, keep_default_na=False, usecols=["CNES", "CPF_PROF", "CBO", "VINCULAC"])
    f["CNES_u"] = f.CNES.replace(REC); u = cesf[cesf.ano == str(ym // 100)].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa
    e = f[f.CNES_u.isin(u.index) & f.CBO.isin({"225142", "223565"}) & ~f.VINCULAC.str[:2].eq("05")]
    E[s] = e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); APU[s] = u.to_dict()
print("lido", round(time.time() - T0), flush=True)
rows = []
for s in range(S0 + 1, S1 - 2):
    p = s - 1; agg = {}
    for u, stk in E[p].items():
        ap = APU[p].get(u)
        if ap is None: continue
        fica = E[s + 2].get(u, set()) | E[s + 3].get(u, set())
        a = agg.setdefault(ap, [0, 0]); a[0] += len(stk); a[1] += len(stk - fica)
    for ap, (est, sai) in agg.items(): rows.append(dict(AP=ap, s=s, ym=ym_(s), est=est, sai=sai))
X = pd.DataFrame(rows); trs = {ap: list(g.s0) for ap, g in TR.groupby("AP")}
def limpo(ap, s, klo, khi): return all(not (klo <= s - t <= khi) for t in trs.get(ap, []))   # k = s - t (meses em relacao a troca)
X["B0"] = [limpo(a, s, -5, 3) for a, s in zip(X.AP, X.s)]      # protocolo original (troca entre s-3 e s+5): exclui k -5 a +3
X["B1"] = [limpo(a, s, -6, 5) for a, s in zip(X.AP, X.s)]      # exclui k -6 a +5 (protocolo da Fase 1, item T4)
X["B2"] = [limpo(a, s, -12, 12) for a, s in zip(X.AP, X.s)]    # exclui k -12 a +12
X.to_csv(f"{OUT}/F1_13_T4_ap_mes.csv", index=False, encoding="utf-8-sig")
T = TR[["troca", "AP", "s0"]].merge(X, left_on=["AP", "s0"], right_on=["AP", "s"]); assert len(T) == 20, len(T)
def excesso(T_, b):
    bs = X[X[b]].groupby("AP")[["sai", "est"]].sum(); rb = bs.sai / bs.est
    w = T_.groupby("AP").est.sum(); base = float((rb.reindex(w.index) * w).sum() / w.sum())
    tx = 100 * T_.sai.sum() / T_.est.sum(); return tx - 100 * base, tx, 100 * base
# antecipacao -6 a -4: mesma medida, nos meses s0-6..s0-4
A = pd.concat([X[(X.AP == r.AP) & (X.s >= r.s0 - 6) & (X.s <= r.s0 - 4)] for r in TR.itertuples()])
rng = np.random.default_rng(20261124); res = []
for b in ["B0", "B1", "B2"]:
    pt = excesso(T, b); bt = []
    for _ in range(9999):
        i = rng.integers(0, 20, 20); bt.append(excesso(T.iloc[i].reset_index(drop=True), b)[0])
    bs = X[X[b]].groupby("AP")[["sai", "est"]].sum(); rb = bs.sai / bs.est
    w = A.groupby("AP").est.sum(); ba = float((rb.reindex(w.index) * w).sum() / w.sum())
    res.append(dict(base=b, excesso=pt[0], saida_troca=pt[1], saida_base=pt[2], ic_inf=np.percentile(bt, 2.5), ic_sup=np.percentile(bt, 97.5),
                    ap_meses_base=int(X[b].sum()), saida_m6_m4=100 * A.sai.sum() / A.est.sum(), base_ponderada_m6_m4=100 * ba))
    print(res[-1], flush=True)
pd.DataFrame(res).to_csv(f"{OUT}/F1_13_T4_base_unidade.csv", index=False, encoding="utf-8-sig"); print("fim", round(time.time() - T0))
