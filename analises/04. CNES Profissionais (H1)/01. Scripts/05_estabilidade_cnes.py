"""Etapa 2.2: o codigo CNES das unidades com eSF muda quando o gestor (OS) muda?
Para cada AP e transicao dez/t -> dez/t+1: unidades com eSF em t que seguem com eSF (mesmo CNES) em t+1,
que ainda existem no cadastro, unidades novas, e candidatos a recadastramento (unidade que sai + unidade nova
da mesma AP no mesmo CEP; equipe (IDEQUIPE) que migra de CNES). Troca = ano provisorio de entrada do novo gestor.
"""
import os
import pandas as pd
from comum import *

E = {a: ep(a) for a in ANOS}; S = {a: st(a) for a in ANOS}
for a in ANOS:
    E[a]["AP"] = E[a].DISTRSAN.map(norm_ap)
todos = pd.concat(E.values())
moda = todos.dropna(subset=["AP"]).groupby("CNES").AP.agg(lambda s: s.mode().iloc[0])
for a in ANOS:
    E[a]["AP"] = E[a].AP.fillna(E[a].CNES.map(moda))

linhas, casos = [], []
for t in list(ANOS)[:-1]:
    t1 = t + 1
    u_t = E[t].groupby("CNES").AP.first(); u_t1 = E[t1].groupby("CNES").AP.first()
    cep_t = S[t].set_index("CNES").COD_CEP.to_dict(); cep_t1 = S[t1].set_index("CNES").COD_CEP.to_dict()
    st_t1 = set(S[t1].CNES)
    eq_t = E[t][["IDEQUIPE", "CNES"]].drop_duplicates(); eq_t1 = E[t1][["IDEQUIPE", "CNES"]].drop_duplicates()
    m = eq_t.merge(eq_t1, on="IDEQUIPE", how="left", suffixes=("_t", "_t1"))
    for ap in sorted(set(u_t.dropna()) | set(u_t1.dropna())):
        U = set(u_t[u_t == ap].index); U1 = set(u_t1[u_t1 == ap].index)
        sai = U - set(u_t1.index); nova = U1 - set(u_t.index)
        ceps_novas = {cep_t1.get(c) for c in nova}
        recad = sorted(c for c in sai if cep_t.get(c) and cep_t.get(c) in ceps_novas)
        mm = m[m.CNES_t.isin(U)]
        migr = mm[mm.CNES_t1.notna() & (mm.CNES_t1 != mm.CNES_t)]
        for c in recad:
            novos = sorted(n for n in nova if cep_t1.get(n) == cep_t.get(c))
            casos.append({"AP": ap, "de": t, "para": t1, "cnes_que_saiu": c, "cnes_novo_mesmo_cep": ";".join(novos),
                          "cep": cep_t.get(c), "sai_do_cadastro": c not in st_t1})
        linhas.append({"AP": ap, "de": t, "para": t1, "troca_prov": t1 in TROCAS_PROV.get(ap, []),
                       "unid_esf_t": len(U), "seguem_com_esf_%": round(100 * len(U & set(u_t1.index)) / len(U), 1) if U else None,
                       "seguem_no_cadastro_%": round(100 * len(U & st_t1) / len(U), 1) if U else None,
                       "unid_saem": len(sai), "unid_novas": len(nova), "recadastro_mesmo_cep": len(recad),
                       "equipes_t": len(mm), "equipes_mesmo_id_t1_%": round(100 * mm.CNES_t1.notna().mean(), 1) if len(mm) else None,
                       "equipes_que_mudam_de_cnes": len(migr)})
r = pd.DataFrame(linhas); c = pd.DataFrame(casos)
r.to_csv(os.path.join(RES, "2.2_estabilidade_cnes_ap_transicao.csv"), index=False, encoding="utf-8-sig")
c.to_csv(os.path.join(RES, "2.2_casos_recadastramento.csv"), index=False, encoding="utf-8-sig")
pd.set_option("display.width", 250)
print(r.groupby("troca_prov")[["seguem_com_esf_%", "seguem_no_cadastro_%", "equipes_mesmo_id_t1_%"]].mean().round(1))
print(r.groupby("troca_prov")[["unid_saem", "unid_novas", "recadastro_mesmo_cep", "equipes_que_mudam_de_cnes"]].sum())
print("\nTransicoes com troca:"); print(r[r.troca_prov].to_string(index=False))
print("\nMunicipio por transicao:"); print(r.groupby("para")[["unid_esf_t", "unid_saem", "unid_novas", "recadastro_mesmo_cep", "equipes_t", "equipes_que_mudam_de_cnes"]].sum().assign(eq_id_ok=r.groupby("para").apply(lambda g: round((g["equipes_mesmo_id_t1_%"]*g.equipes_t).sum()/g.equipes_t.sum(),1))).to_string())
print("\nCasos de recadastramento:", len(c)); print(c.to_string(index=False) if len(c) else "")
