"""Etapa 2.1: tabela unidade x ano -> AP, para todas as unidades do municipio (ST), com marca de eSF ativa (EP).
Regra da AP: DISTRSAN do proprio ano (EP para unidades com eSF, ST para as demais); se vazio, AP mais frequente
do mesmo CNES nos outros anos; se ainda vazio, fica sem AP. Tambem grava a correspondencia de recadastramentos (2.2).
"""
import os
import pandas as pd
from comum import *

partes = []
for a in ANOS:
    s = st(a)[["CNES", "COD_CEP", "DISTRSAN", "TP_UNID"]].assign(ano=a)
    e = ep(a).groupby("CNES").agg(n_equipes_esf=("IDEQUIPE", "nunique"), DISTRSAN_ep=("DISTRSAN", "first")).reset_index()
    d = s.merge(e, on="CNES", how="outer")
    d["ano"] = a; d["n_equipes_esf"] = d.n_equipes_esf.fillna(0).astype(int); d["tem_esf"] = d.n_equipes_esf > 0
    d["AP_ano"] = d.DISTRSAN_ep.map(norm_ap).where(d.tem_esf).fillna(d.DISTRSAN.map(norm_ap))
    partes.append(d)
t = pd.concat(partes, ignore_index=True)
moda = t.dropna(subset=["AP_ano"]).groupby("CNES").AP_ano.agg(lambda s: s.mode().iloc[0])
t["AP"] = t.AP_ano.fillna(t.CNES.map(moda))
t["fonte_AP"] = "DISTRSAN do ano"
t.loc[t.AP_ano.isna() & t.AP.notna(), "fonte_AP"] = "outro ano do mesmo CNES"
t.loc[t.AP.isna(), "fonte_AP"] = "sem AP"
# AP fixa por unidade com eSF: a mais frequente nos anos com eSF (3 unidades tem 1-2 anos com AP diferente)
moda_esf = t[t.tem_esf].groupby("CNES").AP.agg(lambda s: s.mode().iloc[0])
t["AP_fixa"] = t.CNES.map(moda_esf).fillna(t.AP)
cols = ["ano", "CNES", "AP", "AP_fixa", "fonte_AP", "tem_esf", "n_equipes_esf", "TP_UNID", "COD_CEP"]
t[cols].to_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), index=False)

# Recadastramentos confirmados na 2.2 (mesmo CEP; >= 70% dos profissionais passaram para o codigo novo)
rec = pd.DataFrame([("5.1", 2010, 2011, "6023924", "2270579"), ("5.2", 2010, 2011, "5653193", "2270293"),
                    ("5.3", 2010, 2011, "3785017", "2708183"), ("3.1", 2013, 2014, "5456967", "5456932")],
                   columns=["AP", "ano_ultimo_codigo_antigo", "ano_primeiro_codigo_novo", "cnes_antigo", "cnes_novo"])
rec.to_csv(os.path.join(APOIO, "cnes_recadastramentos.csv"), index=False)

# Checagens
esf = t[t.tem_esf]
print("Unidades com eSF sem AP:", int(esf.AP.isna().sum()), "| por fonte:", esf.fonte_AP.value_counts().to_dict())
print("Todas as unidades, por fonte:", t.fonte_AP.value_counts().to_dict())
ap_mud = esf.groupby("CNES").AP.nunique(); print("Unidades com eSF cuja AP muda entre anos:", int((ap_mud > 1).sum()), list(ap_mud[ap_mud > 1].index)[:10])
chk = []
for a in ANOS:
    p = pf(a); p = p[p.CBO.isin(["225142", "223565"])].merge(t[t.ano == a][["CNES", "AP", "tem_esf"]], on="CNES", how="left")
    chk.append({"ano": a, "vinc_cbo_esf": len(p), "em_unid_com_esf_%": round(100 * p.tem_esf.fillna(False).mean(), 1),
                "sem_AP_%": round(100 * p.AP.isna().mean(), 2), "fora_do_ST_%": round(100 * p.tem_esf.isna().mean(), 2)})
c = pd.DataFrame(chk); print(c.to_string(index=False))
c.to_csv(os.path.join(RES, "2.1_checagem_ap_vinculos_esf.csv"), index=False, encoding="utf-8-sig")
