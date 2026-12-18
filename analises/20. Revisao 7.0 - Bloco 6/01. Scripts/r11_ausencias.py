"""Versão 7.0, comentário #11 (Leon): artefato de cadastro.
(a) Distribuição do tempo de ausência de quem sai (regra y1) e volta à mesma unidade.
(b) Variante y1_r3: só conta como saída quem não volta à mesma unidade até t+3 (exclui ausências de 2 e 3 meses).
Usa o cache mensal da Fase 2 (~/work/f2cache, mesmas regras de 18/01_painel_ampliado.py). Grava só agregados."""
import os, pickle, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/20. Revisao 7.0 - Bloco 6/02. Resultados"
CA = os.path.expanduser("~/work/f2cache")
def meses(a=(2018, 6), b=(2026, 10)):
    y, m = a
    while (y, m) <= b:
        yield y * 100 + m; m += 1
        if m > 12: y, m = y + 1, 1
ks = list(meses()); pos = {m: i for i, m in enumerate(ks)}
k = ["CPF_PROF", "CNES_u", "categoria"]
S = {}
for ym in ks:
    E, P, F = pickle.load(open(f"{CA}/m_{ym}.pkl", "rb"))
    S[ym] = (E, set(map(tuple, E[k].values)))
# primeira volta de cada chave a partir de um índice: dicionário chave -> lista ordenada de índices de presença
pres = {}
for i, ym in enumerate(ks):
    for key in S[ym][1]: pres.setdefault(key, []).append(i)
import bisect
rows, dist = [], []
for i in range(1, len(ks) - 1):
    t0, t, t1 = ks[i - 1], ks[i], ks[i + 1]
    if t > 202305: break           # mesmo período do painel principal (jul/2018 a mai/2023)
    a, _ = S[t0]; keys = list(map(tuple, a[k].values))
    st, st1 = S[t][1], S[t1][1]
    sai = np.array([x not in st and x not in st1 for x in keys])
    L = np.full(len(keys), np.nan)   # meses de ausência até voltar (nan = não volta até out/2026)
    for j in np.where(sai)[0]:
        lst = pres.get(keys[j], []); p = bisect.bisect_left(lst, i)
        if p < len(lst): L[j] = lst[p] - i
    df = pd.DataFrame(dict(AP=a.AP.values, sai=sai, L=L))
    df["sai_r3"] = df.sai & ~(df.L <= 3)          # volta em t+2 ou t+3 (ausência de 2 ou 3 meses) deixa de contar
    df["sai_r6"] = df.sai & ~(df.L <= 6)
    g = df.groupby("AP").agg(estoque=("sai", "size"), y1=("sai", "mean"), y1_r3=("sai_r3", "mean"), y1_r6=("sai_r6", "mean"))
    for c in ["y1", "y1_r3", "y1_r6"]: g[c] = 100 * g[c]
    g["ym"] = t; rows.append(g.reset_index())
    s = df[df.sai].copy(); s["ym"] = t; dist.append(s[["AP", "ym", "L"]])
pd.concat(rows).to_csv(f"{OUT}/R11_painel_ap_mes_ausencias.csv", index=False, encoding="utf-8-sig")
pd.concat(dist).groupby(["AP", "ym"]).L.apply(lambda x: pd.Series({
    "saidas": len(x), "volta_L2": (x == 2).sum(), "volta_L3": (x == 3).sum(), "volta_L4_6": x.between(4, 6).sum(),
    "volta_L7_12": x.between(7, 12).sum(), "volta_L13mais": (x >= 13).sum(), "nao_volta": x.isna().sum()})).unstack().reset_index() \
    .to_csv(f"{OUT}/R11_distribuicao_ausencias_ap_mes.csv", index=False, encoding="utf-8-sig")
print("ok", len(rows))
