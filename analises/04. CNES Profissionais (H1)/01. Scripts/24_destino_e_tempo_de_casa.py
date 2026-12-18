"""C2 (etapa 1): destino de quem sai e tempo de casa (20/11/2026). Medicos e enfermeiros da ESF, sem residentes.
DESTINO em dez/t+1 (categorias excludentes, nesta ordem):
  1 mesma unidade (regra R3 da Fase 4);
  2 outra unidade da ESF na mesma AP;
  3 ESF em outra AP (marca se a AP de destino esta com o gestor que saiu da AP de origem: "seguiu a OS");
  4 fora da ESF, mas no cadastro do Rio: 4a unidade publica sem eSF (hospital, UPA, CAPS etc.; natureza juridica 1xxx),
    4b unidade privada sem eSF, 4c outra ocupacao em unidade com eSF;
  5 fora do cadastro do Rio.
TEMPO DE CASA em dez/t: dezembros consecutivos na mesma unidade como profissional da ESF, contando dez/t
  (1 = chegou no ultimo ano). A serie comeca em 2010, entao so e comparavel a partir de t = 2013 (faixas 1, 2, 3 ou mais).
GESTOR da AP em dez/y: gestor que entrou na ultima troca com inicio ate 31/12/y (tabela 3.1); antes da primeira troca,
  o gestor que saiu nela. Entidades separadas por "+"; FIOTEC nao conta como gestor da ESF."""
import os, re, numpy as np, pandas as pd
from comum import APOIO, RES, pf, st, trocas, mapa_recadastro, trocas_variante
p = pd.read_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
for c in ["fica_unidade", "fica_AP", "fica_ESF_Rio", "segue_no_cadastro_Rio", "residente"]: p[c] = p[c].astype(str) == "True"
p = p[~p.residente].copy()
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
# tempo de casa
u = b[["ano", "CPF_PROF", "CNES_unificado"]].drop_duplicates().sort_values(["CPF_PROF", "CNES_unificado", "ano"])
quebra = (u.groupby(["CPF_PROF", "CNES_unificado"]).ano.diff() != 1).cumsum()
u["tempo_casa"] = u.groupby(quebra).cumcount() + 1
p = p.merge(u.rename(columns={"ano": "de"}), on=["de", "CPF_PROF", "CNES_unificado"], how="left")
# gestor por AP e ano
t = trocas(); t["data"] = pd.to_datetime(t.data_inicio, dayfirst=True)
def ents(nome): return {re.sub(r"\(.*?\)", "", x).strip() for x in str(nome).split("+")} - {"FIOTEC", ""}
def gestor(ap, ano):
    g = t[t.AP == ap].sort_values("data"); g0 = g[g.data <= pd.Timestamp(f"{ano}-12-31")]
    return ents(g0.iloc[-1].gestor_entrada) if len(g0) else ents(g.iloc[0].gestor_saida)
G = {(ap, a): gestor(ap, a) for ap in t.AP.unique() for a in range(2009, 2026)}
# destino 3: AP(s) de destino na ESF em t+1
apdest = b.groupby(["ano", "CPF_PROF"]).AP.agg(lambda s: set(s)).to_dict()
# destino 4: tipo de unidade em t+1
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
rec = mapa_recadastro(); c["CNES_u"] = c.CNES.replace(rec)
tipo4 = {}
for a in range(2011, 2026):
    f = pf(a)[["CPF_PROF", "CNES"]]
    f = f.merge(c[c.ano == str(a)][["CNES", "tem_esf"]], on="CNES", how="left").merge(st(a)[["CNES", "NAT_JUR"]].drop_duplicates("CNES"), on="CNES", how="left")
    f["k"] = np.where(f.tem_esf.eq("True"), 3, np.where(f.NAT_JUR.fillna("").str[:1].eq("1"), 1, 2))
    tipo4[a] = f.groupby("CPF_PROF").k.min().to_dict()
lab4 = {1: "4a publica sem eSF", 2: "4b privada sem eSF", 3: "4c outra ocupacao em unidade com eSF"}
dest, seguiu = [], []
for r in p.itertuples():
    if r.fica_unidade: d = "1 mesma unidade"
    elif r.fica_AP: d = "2 outra unidade ESF mesma AP"
    elif r.fica_ESF_Rio: d = "3 ESF em outra AP"
    elif r.segue_no_cadastro_Rio: d = lab4[tipo4[r.para].get(r.CPF_PROF, 3)]
    else: d = "5 fora do cadastro do Rio"
    s = np.nan
    if d.startswith("3"):
        sai = G.get((r.AP, r.para - 1), set())   # gestor da AP de origem em dez/t
        destinos = apdest.get((r.para, r.CPF_PROF), set()) - {r.AP}
        s = any(len(sai & G.get((ad, r.para), set())) > 0 for ad in destinos)
    dest.append(d); seguiu.append(s)
p["destino"] = dest; p["seguiu_gestor_anterior"] = seguiu
TRO = trocas_variante("base"); p["troca"] = [b_ in TRO.get(a_, []) for a_, b_ in zip(p.AP, p.para)]
p["faixa_casa"] = pd.cut(p.tempo_casa, [0, 1, 2, 99], labels=["1 ano", "2 anos", "3+ anos"])
cols = ["de", "para", "AP", "categoria", "CPF_PROF", "CNES_unificado", "tipo_vinculo", "tempo_casa", "faixa_casa", "destino", "seguiu_gestor_anterior", "troca"]
p[cols].to_csv(os.path.join(APOIO, "painel_destinos_esf.csv.gz"), index=False)
pd.set_option("display.width", 200)
print(pd.crosstab(p.destino, p.troca, normalize="columns").mul(100).round(1).to_string())
q = p[p.destino.str.startswith("3")]
print("\nESF em outra AP: seguiu o gestor anterior (%):", q.seguiu_gestor_anterior.astype(float).groupby(q.troca).mean().mul(100).round(1).to_dict(), "| n:", q.groupby("troca").size().to_dict())
r3 = p[p.de >= 2013]
print("\nPermanencia na unidade por tempo de casa (t >= 2013):")
print(r3.groupby(["faixa_casa", "troca"], observed=True).fica_unidade.mean().mul(100).round(1).unstack().to_string())
print("\nComposicao (t>=2013, com troca): % 3+ anos entre quem fica / quem sai:",
      r3[r3.troca].groupby("fica_unidade").faixa_casa.apply(lambda s: round(100 * (s == "3+ anos").mean(), 1)).to_dict())
