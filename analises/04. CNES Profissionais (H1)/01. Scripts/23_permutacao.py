"""B2: inferencia por permutacao para o efeito da troca na permanencia (Fase 5, modelo M2).
Em cada sorteio, as trocas de cada AP sao realocadas a anos aleatorios da propria AP (mesmo numero de trocas por AP,
sem repeticao, entre as transicoes da amostra); o coeficiente e reestimado com os mesmos EF de AP e ano e o controle
da variacao do estoque. p = parcela dos 10.000 sorteios com |coef| >= |coef observado|.
Variante restrita: sorteia so entre 2019 e 2022, para comparar com trocas falsas no mesmo periodo de crise."""
import os, numpy as np, pandas as pd
from comum import RES
import est_fase5 as E5
rng = np.random.default_rng(20261120)
def rodar(d, y="perm_unidade", anos_sorteio=None, R=10000, rotulo=""):
    X, nomes = E5._design(d, ["troca", "var_estoque"]); j = nomes.index("troca")
    F = np.delete(X, j, axis=1); P = np.eye(len(d)) - F @ np.linalg.pinv(F.T @ F) @ F.T
    yt = P @ d[y].values
    def coef(tr): z = P @ tr; return (z @ yt) / (z @ z)
    obs = coef(d.troca.values.astype(float))
    grupos = []
    for ap, g in d.groupby("AP"):
        idx = g.index.values; k = int(g.troca.sum())
        pool = idx if anos_sorteio is None else g[g.ano.isin(anos_sorteio)].index.values
        grupos.append((pool, min(k, len(pool))))
    sim = np.empty(R)
    for i in range(R):
        tr = np.zeros(len(d))
        for pool, k in grupos:
            if k: tr[rng.choice(pool, k, replace=False)] = 1
        sim[i] = coef(tr)
    p = (np.abs(sim) >= abs(obs)).mean()
    print(f"{rotulo:52s} coef {obs:6.2f} | p permutacao {p:.4f} | sorteios: media {sim.mean():5.2f}, 2,5%-97,5% {np.percentile(sim,2.5):6.2f} a {np.percentile(sim,97.5):5.2f}", flush=True)
    return dict(teste=rotulo, desfecho=y, coef=obs, p_permutacao=p, media_sorteios=sim.mean(),
                p2_5=np.percentile(sim, 2.5), p97_5=np.percentile(sim, 97.5), sorteios=R)
d = E5.painel().reset_index(drop=True)
res = [rodar(d, rotulo="principal: anos sorteados em toda a serie (2011-2025)"),
       rodar(d, anos_sorteio=range(2019, 2023), rotulo="restrita: anos sorteados so em 2019-2022"),
       rodar(d, y="perm_AP", rotulo="permanencia na AP, toda a serie")]
pd.DataFrame(res).to_csv(os.path.join(RES, "B2_permutacao.csv"), index=False, encoding="utf-8-sig")
