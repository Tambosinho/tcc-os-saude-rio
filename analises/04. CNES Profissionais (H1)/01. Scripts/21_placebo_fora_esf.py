"""B1 (etapa 1): painel placebo - permanencia de medicos e enfermeiros que NAO trabalham na ESF, por AP e transicao.
Se a queda de permanencia nas trocas fosse um problema geral da AP ou do cadastro do CNES naquele ano, ela tambem
apareceria aqui; se e efeito da troca do gestor da APS, nao deveria aparecer.
- Profissionais: medicos (CBO 2251, 2252, 2253; em 2010 tambem 2231) e enfermeiros (CBO 2235), exceto os CBO da ESF
  (225142, 223565, 223116, 2235C1) e os residentes (vinculo 05). Dezembros de 2010 a 2025 (CNES-PF).
- Unidades: sem equipe de Saude da Familia ativa em dez/t (tem_esf = False em cnes_ap_ano).
- AP da unidade: AP_fixa (DISTRSAN, etapa 2.1); sem ela, CEP de 8 digitos e depois de 5 digitos (mapas CNEFE da Parte 2).
- Grupos: todas as unidades sem eSF; publicas (natureza juridica 1xxx: orgaos publicos, autarquias, fundacoes publicas);
  privadas e demais (2xxx, 3xxx, 4xxx).
- Medida: par pessoa-unidade em dez/t que continua na mesma unidade em dez/t+1 (qualquer CBO)."""
import os, pandas as pd, numpy as np
from comum import RES, APOIO, pf, st, trocas_variante
SIH = os.path.expanduser("~/mnt/Downloads/TCC_dados_AP")
m8 = pd.read_csv(f"{SIH}/mapa_cep8_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
m5 = pd.read_csv(f"{SIH}/mapa_cep5_ap_cnefe.csv", dtype={"CEP": str}).set_index("CEP").AP.astype(str)
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
cep = c.COD_CEP.fillna("").str.zfill(8)
c["AP_u"] = c.AP_fixa.fillna(cep.map(m8)).fillna(cep.str[:5].map(m5))
ESFCBO = {"225142", "223565", "223116", "2235C1"}
def grupo_prof(ano):
    f = pf(ano)
    med = f.CBO.str[:4].isin(["2251", "2252", "2253"] + (["2231"] if ano == 2010 else []))
    enf = f.CBO.str[:4].eq("2235")
    f = f[(med | enf) & ~f.CBO.isin(ESFCBO) & ~f.VINCULAC.str[:2].eq("05")].copy()
    f["categoria"] = np.where(f.CBO.str[:4].eq("2235"), "enfermeiro", "medico")
    u = c[c.ano == str(ano)][["CNES", "tem_esf", "AP_u"]]
    n = st(ano)[["CNES", "NAT_JUR"]].drop_duplicates("CNES")
    f = f.merge(u, on="CNES", how="left").merge(n, on="CNES", how="left")
    f = f[f.tem_esf.eq("False")]
    f["publica"] = f.NAT_JUR.fillna("").str[:1].eq("1")
    return f[["CPF_PROF", "CNES", "AP_u", "categoria", "publica"]].dropna(subset=["AP_u"]).drop_duplicates(["CPF_PROF", "CNES"])
anos = range(2010, 2026); P = {a: grupo_prof(a) for a in anos}
todos = {a: set(zip(pf(a).CPF_PROF, pf(a).CNES)) for a in anos}
TRO = {v: trocas_variante(v) for v in ["base", "R1", "R2", "R3"]}
L = []
for t in range(2010, 2025):
    a, b = P[t], P[t + 1]
    a = a.assign(fica=[(p, u) in todos[t + 1] for p, u in zip(a.CPF_PROF, a.CNES)])
    for gnome, mask_a, mask_b in [("todas sem eSF", a.index == a.index, b.index == b.index),
                                  ("publicas sem eSF", a.publica, b.publica), ("privadas sem eSF", ~a.publica, ~b.publica)]:
        for ap in sorted(a.AP_u.unique()):
            x = a[mask_a & (a.AP_u == ap)]; y = b[mask_b & (b.AP_u == ap)]
            if len(x) == 0: continue
            L.append(dict(grupo=gnome, AP=ap, de=t, para=t + 1, vinculos_t=len(x), vinculos_t1=len(y),
                          perm_unidade=round(100 * x.fica.mean(), 1),
                          troca=(t + 1) in TRO["base"].get(ap, []), troca_R3=(t + 1) in TRO["R3"].get(ap, [])))
    print(t, len(a), flush=True)
o = pd.DataFrame(L); o.to_csv(os.path.join(RES, "B1_placebo_permanencia_fora_esf.csv"), index=False, encoding="utf-8-sig")
print(o.groupby(["grupo", "troca"]).agg(perm=("perm_unidade", "mean"), vinc=("vinculos_t", "median")).round(1).to_string())
