"""T4a (pre-registro 01_PRE_REGISTRO_ITENS_4_5.md): experiencia previa de quem entra na unidade.
Entrante = medico/enfermeiro da ESF sem residencia presente na unidade em dez/t+1 e ausente dela em dez/t.
(i) % sem nenhum dezembro anterior na ESF do Rio (qualquer unidade, qualquer condicao, inclusive residencia);
(ii) % sem nenhum dezembro anterior no cadastro PF do Rio (qualquer unidade/ocupacao);
(iii) media de dezembros anteriores na ESF do Rio. Celulas com >= 20 entrantes. M2 (EF AP e ano + var_estoque)."""
import os, numpy as np, pandas as pd
from comum import APOIO, pf
import est_fase5 as E5
from obj_comum import OUT, TRO
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
b["residente"] = b.residente.astype(str) == "True"
anos = sorted(b.ano.unique())
esf_ano = {a: set(b.loc[b.ano == a, "CPF_PROF"]) for a in anos}
pf_ano = {a: set(pf(a).CPF_PROF) for a in anos}
uni = {a: set(zip(b.loc[b.ano == a, "CPF_PROF"], b.loc[b.ano == a, "CNES_unificado"])) for a in anos}
linhas = []
for a in anos[1:]:
    x = b[(b.ano == a) & ~b.residente].drop_duplicates(["CPF_PROF", "CNES_unificado"]).copy()
    x = x[[(c, u) not in uni[a - 1] for c, u in zip(x.CPF_PROF, x.CNES_unificado)]]
    antes = [y for y in anos if y < a]
    x["n_esf_ant"] = [sum(c in esf_ano[y] for y in antes) for c in x.CPF_PROF]
    x["novato_esf"] = x.n_esf_ant == 0
    x["novato_rio"] = [not any(c in pf_ano[y] for y in antes) for c in x.CPF_PROF]
    x["ano"] = a; linhas.append(x)
e = pd.concat(linhas)
e[["ano", "AP", "categoria", "novato_esf", "novato_rio", "n_esf_ant"]].to_csv(os.path.join(OUT, "T4a_entrantes_individual_sem_id.csv.gz"), index=False)
base = E5.painel()[["AP", "ano", "troca", "var_estoque"]]
def celulas(df):
    g = df.groupby(["AP", "ano"]).agg(entrantes=("novato_esf", "size"), pct_novato_esf=("novato_esf", lambda s: 100 * s.mean()),
                                     pct_novato_rio=("novato_rio", lambda s: 100 * s.mean()), anos_esf_ant=("n_esf_ant", "mean")).reset_index()
    return base.merge(g, on=["AP", "ano"])
res = []
def rodar(df, lab, ys, ano_min, B):
    s = celulas(df); s = s[(s.entrantes >= 20) & (s.ano >= ano_min)]
    for y in ys:
        for r in E5.estimar(s, y, ["troca"], ["var_estoque"], B=B):
            r.update(teste=lab, desfecho=y, media_sem_troca=s.loc[s.troca == 0, y].mean(), media_com_troca=s.loc[s.troca == 1, y].mean(),
                     trocas=int(s.troca.sum())); res.append(r)
            print(f"{lab:32s} {y:15s} {r['coef']:7.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']} trocas={int(s.troca.sum())} media s/troca={r['media_sem_troca']:.1f}", flush=True)
rodar(e, "principal (ano>=2013)", ["pct_novato_esf", "pct_novato_rio", "anos_esf_ant"], 2013, 9999)
rodar(e, "sens: ano>=2011", ["pct_novato_esf"], 2011, 999)
rodar(e[e.categoria == "medico"], "sens: medicos", ["pct_novato_esf"], 2013, 999)
rodar(e[e.categoria == "enfermeiro"], "sens: enfermeiros", ["pct_novato_esf"], 2013, 999)
pd.DataFrame(res).to_csv(os.path.join(OUT, "T4a_experiencia_entrantes.csv"), index=False, encoding="utf-8-sig")
