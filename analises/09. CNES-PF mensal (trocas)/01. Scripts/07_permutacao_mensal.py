"""Adendo 3: permutacao das datas de troca, coeficiente de J (y1) por MQO com EF de AP e de mes."""
import os, numpy as np, pandas as pd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.join(B, "03. Resultados")
d = pd.read_csv(os.path.join(R, "painel_ap_mes.csv"), dtype={"AP": str}).reset_index(drop=True)
ev = {"1.0": [201911, 202206], "2.1": [202003, 202104], "2.2": [202103], "3.1": [202003, 202104], "3.2": [202109], "3.3": [202105],
      "4.0": [201908, 202008, 202205], "5.1": [201907, 202001, 202108], "5.2": [201907, 202001, 202105], "5.3": [202010, 202108]}
def idx(ym): return (ym // 100) * 12 + ym % 100
FE = pd.get_dummies(d.AP, prefix="a", drop_first=True, dtype=float).join(pd.get_dummies(d.ym, prefix="t", drop_first=True, dtype=float))
Y = d.y1.values; I = d.ym.map(idx).values; AP = d.AP.values
def coefJ(evs):
    X = np.zeros((len(d), 4))
    for ap, ms in evs.items():
        s = AP == ap
        for m0 in ms:
            k = I - idx(m0)
            X[:, 0] += s & (k >= 0) & (k <= 2); X[:, 1] += s & (k >= -3) & (k <= -1)
            X[:, 2] += s & (k >= -12) & (k <= -4); X[:, 3] += s & (k >= 4) & (k <= 12)
    M = np.column_stack([np.ones(len(d)), X, FE.values])
    return np.linalg.lstsq(M, Y, rcond=None)[0][1]
obs = coefJ(ev); print("observado", round(obs, 3))
rng = np.random.default_rng(20261121)
cand = []; y, m = 2019, 7
while (y, m) <= (2022, 6):
    cand.append(y * 100 + m); m += 1
    if m > 12: y, m = y + 1, 1
cand = np.array(cand); P = []
for _ in range(2000):
    P.append(coefJ({ap: list(rng.choice(cand, len(ms), replace=False)) for ap, ms in ev.items()}))
P = np.array(P); p = (np.abs(P) >= abs(obs)).mean()
print("p permutacao", p, "| percentis 2,5/50/97,5:", np.round(np.percentile(P, [2.5, 50, 97.5]), 2))
pd.DataFrame({"coef_J_permutado": P}).to_csv(os.path.join(R, "P_permutacao_mensal.csv"), index=False)
pd.DataFrame([{"coef_observado": obs, "p_permutacao": p, "n_perm": 2000}]).to_csv(os.path.join(R, "P_permutacao_resumo.csv"), index=False, encoding="utf-8-sig")
