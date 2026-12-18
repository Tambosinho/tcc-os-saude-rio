"""A1.2: calendario de eventos. Uma linha por troca de gestor (lista base de 25, etapa 3.1 da H1), com o mes
de inicio do novo gestor (data_inicio) e marcas das variantes:
- R1: acrescenta a AP 3.3 em 21/02/2020 (convenio 016/2020 da RioSaude; caso ambiguo da etapa 3.3);
- R2: retira a troca parcial da AP 4.0 em 27/07/2020; R3: retira as trocas de 2011;
- primeira_do_grupo: retira a segunda troca quando ha outra troca na mesma AP nos 12 meses anteriores;
- isolada: so trocas sem outra troca na mesma AP a menos de 12 meses (antes ou depois)."""
import os, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRO = os.path.join(os.path.dirname(BASE), "04. CNES Profissionais (H1)", "05. Trocas de gestor (Fase 3)", "3.1_trocas_gestor.csv")
t = pd.read_csv(TRO, dtype={"AP": str})
t["data"] = pd.to_datetime(t.data_inicio, dayfirst=True)
t = t[["id", "AP", "data", "gestor_saida", "gestor_entrada"]].copy()
t = pd.concat([t, pd.DataFrame([dict(id="R1-3.3", AP="3.3", data=pd.Timestamp("2020-02-21"),
                                     gestor_saida="SPDM", gestor_entrada="RioSaude (convenio 016/2020)")])], ignore_index=True)
t = t.sort_values(["AP", "data"]).reset_index(drop=True)
t["mes_evento"] = t.data.dt.to_period("M").astype(str)
r1 = t.id == "R1-3.3"
t["base"] = ~r1
t["R1"] = True
t["R2"] = ~r1 & ~((t.AP == "4.0") & (t.data.dt.year == 2020))
t["R3"] = ~r1 & (t.data.dt.year != 2011)
b = t[t.base].copy()
b["gap_ant"] = b.groupby("AP").data.diff().dt.days / 30.44
b["gap_post"] = -b.groupby("AP").data.diff(-1).dt.days / 30.44
t["primeira_do_grupo"] = False; t.loc[b.index, "primeira_do_grupo"] = ~(b.gap_ant < 12)
t["isolada"] = False; t.loc[b.index, "isolada"] = ~(b.gap_ant < 12) & ~(b.gap_post < 12)
t["data"] = t.data.dt.strftime("%d/%m/%Y")
t.to_csv(os.path.join(BASE, "03. Bases", "eventos_trocas.csv"), index=False, encoding="utf-8-sig")
print(t.drop(columns=["gestor_saida"]).to_string(index=False))
print({c: int(t[c].sum()) for c in ["base", "R1", "R2", "R3", "primeira_do_grupo", "isolada"]})
