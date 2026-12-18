"""Versão 7.0, comentário #24 (Leon): por que, sob o IPCEP, o empregador registrado já era a RioSaúde (AP 5.1, 2020)?
Reproduz o R1 de 14/06 (02_testes.py, empregador modal da unidade em s-1 contra s+6) e refaz com o empregador do mês
anterior à DATA da troca (s-2 quando a troca ocorreu depois do dia 15, porque nesse caso o mês 0 é o seguinte).
Caches reconstruídos em ~/work/cn7 (fora da pasta do TCC). Só agregados por troca e grupo."""
import os, sys, pickle, numpy as np, pandas as pd
B = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{B}/20. Revisao 7.0 - Bloco 6/02. Resultados"
sys.path.insert(0, f"{B}/04. CNES Profissionais (H1)/01. Scripts"); from comum import APOIO, mapa_recadastro, trocas
CA = os.path.expanduser("~/work/cn7"); os.makedirs(CA, exist_ok=True)
seq = lambda ym: (ym // 100) * 12 + ym % 100 - 1; ym_ = lambda s: (s // 12) * 100 + s % 12 + 1
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); REC = mapa_recadastro(); c["CNES_u"] = c.CNES.replace(REC)
cesf = c[(c.tem_esf == "True") & c.AP_fixa.notna()]; anos = sorted(cesf.ano.unique())
if not os.path.exists(f"{CA}/tb.pkl"):
    H = f"{B}/13. Expansao nacional (viabilidade)/04. tbCargaHoraria ESF mensal"; P = {}
    for s in range(seq(201903), seq(202412) + 1):
        ym = ym_(s); d = pd.read_csv(f"{H}/esf_{ym}.csv.gz", sep=";", dtype=str)
        d = d[d.CO_UNIDADE.str.startswith("330455") & d.CO_CBO.isin({"225142", "223565"}) & ~d.IND_VINCULACAO.fillna("").str[:2].eq("05")].copy()
        d["u"] = d.CO_UNIDADE.str[6:].replace(REC); a = str(ym // 100) if str(ym // 100) in anos else anos[-1]
        ap = cesf[cesf.ano == a].drop_duplicates("CNES_u").set_index("CNES_u").AP_fixa; d["AP"] = d.u.map(ap); d = d[d.AP.notna()]
        d["emp"] = d.EMP_RAIZ.fillna("PUBLICO"); P[s] = d[["u", "AP", "emp"]]
    pickle.dump(P, open(f"{CA}/tb.pkl", "wb"))
P = pickle.load(open(f"{CA}/tb.pkl", "rb"))
if not os.path.exists(f"{CA}/E.pkl"):
    E, APU = {}, {}
    for s in range(seq(201806), seq(202306) + 1):
        e, _, _ = pickle.load(open(os.path.expanduser(f"~/work/f2cache/m_{ym_(s)}.pkl"), "rb"))
        E[s] = e.groupby("CNES_u").CPF_PROF.apply(set).to_dict(); APU[s] = e.drop_duplicates("CNES_u").set_index("CNES_u").AP.to_dict()
    pickle.dump((E, APU), open(f"{CA}/E.pkl", "wb"))
E, APU = pickle.load(open(f"{CA}/E.pkl", "rb"))
TR = pd.read_csv(f"{B}/12. Efeito liquido da troca (pre-registrado)/02. Resultados/PF_perfil_20_trocas.csv", dtype=str)
TR["AP"] = TR.troca.str.split("/").str[0]; TR["s0"] = TR.m0.astype(int).map(seq)
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True); t["ym_dt"] = t.dt.dt.year * 100 + t.dt.dt.month
TR["s_pre"] = [seq(int(t[(t.AP == a) & ((t.dt.dt.year * 100 + t.dt.dt.month).map(seq).between(s - 1, s))].ym_dt.iloc[0])) - 1 for a, s in zip(TR.AP, TR.s0)]
trs = {ap: list(g.s0) for ap, g in TR.groupby("AP")}
S0, S1 = seq(201806), seq(202306)
clean = lambda ap, s: all(not (s - 3 <= x <= s + 5) for x in trs.get(ap, []))
rows = []
for s in range(S0 + 1, S1 - 2):
    for u, st in E[s - 1].items():
        ap = APU[s - 1].get(u)
        if ap is None or not clean(ap, s): continue
        fica = E[s + 2].get(u, set()) | E[s + 3].get(u, set()); rows.append((u, len(st), len(st - fica)))
R = pd.DataFrame(rows, columns=["u", "est", "sai"]).groupby("u").sum(); rot = 100 * R.sai / R.est
def modal(s, ap): d = P[s]; d = d[d.AP == ap]; return d.groupby("u").emp.agg(lambda x: x.mode().iat[0])
w = lambda d: np.average(d.exc, weights=d.est) if len(d) else np.nan
def roda(regra):
    ut = []
    for _, x in TR.iterrows():
        s = x.s0; sp = s - 1 if regra == "original" else x.s_pre
        pre = modal(sp, x.AP); pos = modal(s + 6, x.AP)
        for u, st in E[s - 1].items():
            if APU[s - 1].get(u) != x.AP or len(st) < 3 or u not in rot.index or u not in pre.index or u not in pos.index: continue
            fica = E[s + 2].get(u, set()) | E[s + 3].get(u, set())
            ut.append(dict(troca=x.troca, u=u, est=len(st), sai=len(st - fica), rot=rot[u], mantido=pre[u] == pos[u], emp_pre=pre[u]))
    U = pd.DataFrame(ut); U["exc"] = 100 * U.sai / U.est - U.rot
    G = {k: g for k, g in U.groupby("troca")}; ks = list(G); rng = np.random.default_rng(20261123)
    dif = lambda d: w(d[~d.mantido]) - w(d[d.mantido]); bt = []
    for _ in range(2000): bt.append(dif(pd.concat([G[k] for k in rng.choice(ks, len(ks))])))
    lo, hi = np.nanpercentile(bt, [2.5, 97.5]); em, et = w(U[U.mantido]), w(U[~U.mantido])
    g = U.groupby(["troca", "mantido"]).agg(unid=("u", "size"), est=("est", "sum")).reset_index()
    print(f"[{regra}] pares {len(U)} | mantidos {U.mantido.sum()} unid em {U[U.mantido].troca.nunique()} trocas (estoque {U[U.mantido].est.sum()}) | "
          f"trocado {et:+.1f} | mantido {em:+.1f} | dif {et-em:+.1f} IC [{lo:+.1f}; {hi:+.1f}]")
    print("   mantidos por troca:", g[g.mantido].set_index("troca").unid.to_dict())
    m = U[U.mantido]; m = m.assign(tipo=np.where(m.emp_pre.eq("PUBLICO"), "público", "raiz de CNPJ"))
    print("   mantidos por tipo de empregador:", m.groupby("tipo").agg(unid=("u", "size"), est=("est", "sum")).to_dict(),
          "| excesso por tipo:", {k: round(w(v), 1) for k, v in m.groupby("tipo")})
    g.assign(regra=regra).to_csv(f"{OUT}/R24_R1_{regra}_unidades_por_troca.csv", index=False, encoding="utf-8-sig")
    return dict(regra=regra, pares=len(U), unid_mantidas=int(U.mantido.sum()), trocas_com_mantidas=int(U[U.mantido].troca.nunique()),
                exc_trocado=et, exc_mantido=em, dif=et - em, ic_lo=lo, ic_hi=hi)
print("trocas com s_pre = s0-2 (troca depois do dia 15):", (TR.s_pre == TR.s0 - 2).sum(), "de", len(TR))
pd.DataFrame([roda("original"), roda("mes_anterior_a_data")]).to_csv(f"{OUT}/R24_R1_resultados.csv", index=False, encoding="utf-8-sig")
