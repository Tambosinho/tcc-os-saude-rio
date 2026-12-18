"""T4c (pre-registro 01_PRE_REGISTRO_ITENS_4_5.md): equipes de Saude da Familia sem medico.
Equipes: definicao harmonizada (mesma funcao do script 27, CNES-EP de dezembro, recadastramentos unificados).
Medicos: medicos da ESF sem residencia na unidade em dezembro (pessoas; variante: soma de fte).
% equipes descobertas na AP = soma de max(0, equipes - medicos) / total de equipes x 100.
Modelo: EF AP e ano, controle variacao % de equipes da AP dez/t -> dez/t+1, indicadores k=0 e k=+1."""
import os, numpy as np, pandas as pd
from comum import APOIO, mapa_recadastro
import est_fase5 as E5
from obj_comum import OUT, TRO
HARM = ['01', '02', '03', '04', '10', '11', '33', '34', '35', '36', '37', '38']
rec = mapa_recadastro()
ca = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str); ca["ano"] = ca.ano.astype(int)
def equipes_dez(ano):
    if ano <= 2024:
        e = pd.read_csv(os.path.expanduser(f"~/work/ep/ep_rio_{ano}12.csv.gz"), dtype=str, keep_default_na=False)
        ym = ano * 100 + 12; dd = pd.to_numeric(e.DT_DESAT, errors="coerce"); e = e[(dd > ym) | (dd == 900001)]
        e = e[e.TIPO_EQP.isin(HARM)] if ano < 2020 else e[e.TIPO_EQP == "70"]
    else:
        e = pd.read_csv(os.path.join(APOIO, f"ep_esf_rio_{ano}.csv.gz"), dtype=str, keep_default_na=False)
    e = e.merge(ca.loc[ca.ano == ano, ["CNES", "AP_fixa"]], on="CNES", how="left")
    e["CNES_u"] = e.CNES.replace(rec)
    g = e.groupby("CNES_u").agg(equipes=("CNES", "size"), AP=("AP_fixa", "first")).reset_index(); g["ano"] = ano
    return g
EQ = pd.concat([equipes_dez(a) for a in range(2010, 2026)])
print("equipes sem AP:", int(EQ.loc[EQ.AP.isna(), "equipes"].sum()), "de", int(EQ.equipes.sum()))
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
b["residente"] = b.residente.astype(str) == "True"
m = b[(b.categoria == "medico") & ~b.residente].drop_duplicates(["ano", "CPF_PROF", "CNES_unificado"])
m = m.groupby(["ano", "CNES_unificado"]).agg(medicos=("CPF_PROF", "size"), medicos_fte=("fte", "sum")).reset_index().rename(columns={"CNES_unificado": "CNES_u"})
u = EQ.merge(m, on=["ano", "CNES_u"], how="left").fillna({"medicos": 0, "medicos_fte": 0})
u["desc"] = (u.equipes - u.medicos).clip(lower=0); u["desc_fte"] = (u.equipes - u.medicos_fte).clip(lower=0)
a = u.dropna(subset=["AP"]).groupby(["AP", "ano"]).agg(equipes=("equipes", "sum"), desc=("desc", "sum"), desc_fte=("desc_fte", "sum")).reset_index()
a["pct_descobertas"] = 100 * a.desc / a.equipes; a["pct_descobertas_fte"] = 100 * a.desc_fte / a.equipes
a = a.sort_values(["AP", "ano"]); a["var_equipes"] = 100 * a.groupby("AP").equipes.pct_change()
s = a[a.ano >= 2011].dropna(subset=["var_equipes"]).copy()
s = s[s.AP.isin(E5.painel().AP.unique())]
TODAS = s.copy()
s = s[s.equipes >= 30].copy()  # regra comum do pre-registro: celulas com >= 30 observacoes (aqui, equipes em dez/t+1)
for k, n in [(0, "k_p0"), (1, "k_p1")]: TODAS[n] = [float((y - k) in TRO.get(ap, [])) for ap, y in zip(TODAS.AP, TODAS.ano)]; s[n] = [float((y - k) in TRO.get(ap, [])) for ap, y in zip(s.AP, s.ano)]
print(s.groupby("ano")[["equipes", "pct_descobertas"]].agg({"equipes": "sum", "pct_descobertas": "mean"}).round(1).T.to_string())
res = []
for amostra, s in [("celulas >= 30 equipes (registrada)", s), ("todas as celulas (rodada inicial, sem a regra)", TODAS)]:
  for y, B in [("pct_descobertas", 9999), ("pct_descobertas_fte", 999)]:
    for ctrl, lab in [(["var_equipes"], "com var. equipes"), ([], "sem controle")]:
        for r in E5.estimar(s, y, ["k_p0", "k_p1"], ctrl, B=B if ctrl else 999):
            r.update(amostra=amostra, trocas_k0=int(s.k_p0.sum()), desfecho=y, especificacao=lab, media_sem_troca=s.loc[(s.k_p0 == 0) & (s.k_p1 == 0), y].mean()); res.append(r)
            print(f"{amostra[:22]:22s} {y:20s} {lab:17s} {r['regressor']} {r['coef']:6.2f} ({r['ep']:.2f}) p={r['p_wcr']:.4f} n={r['n']} media={r['media_sem_troca']:.1f}", flush=True)
pd.DataFrame(res).to_csv(os.path.join(OUT, "T4c_equipes_sem_medico.csv"), index=False, encoding="utf-8-sig")
a.to_csv(os.path.join(OUT, "T4c_equipes_descobertas_ap_ano.csv"), index=False, encoding="utf-8-sig")
