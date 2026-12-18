"""T4d, T5a e T5b (pre-registro 01_PRE_REGISTRO_ITENS_4_5.md, 20/11/2026 22:52 UTC).
T4d: entre vinculos de dez/t fora da ESF do Rio em dez/t+1, % presente na ESF do Rio (qualquer unidade) em dez/t+2.
T5a: entre vinculos que ficaram na unidade em t->t+1, % que fica de novo em t+1->t+2; troca em t->t+1 (interesse) e em t+1->t+2 (controle).
T5b: entre os que ficaram na unidade, % com mudanca do tipo de vinculo no CNES entre dez/t e dez/t+1 (descritivo, tres grupos).
Modelo M2 (EF de AP e ano, var_estoque, CR1 por AP, WCR Webb 9.999)."""
import os, numpy as np, pandas as pd
from comum import APOIO
import est_fase5 as E5
from obj_comum import OUT, TRO

p = pd.read_csv(os.path.join(APOIO, "painel_transicoes_esf.csv.gz"), dtype={"AP": str, "CNES_unificado": str})
for c in ["fica_unidade", "fica_ESF_Rio", "residente"]: p[c] = p[c].astype(str) == "True"
b = pd.read_csv(os.path.join(APOIO, "profissionais_esf_ano.csv.gz"), dtype={"AP": str, "CNES_unificado": str, "VINCULAC": str})
b["residente"] = b.residente.astype(str) == "True"
pn = p[~p.residente].copy()
painel = E5.painel()[["AP", "ano", "var_estoque", "troca"]]
def troca(a, y): return float(y in TRO.get(a, []))
res = []

# ---------- T4d ----------
esf = set(zip(b.CPF_PROF, b.ano))  # presenca na ESF do Rio (qualquer unidade, qualquer condicao) por dezembro
s = pn[~pn.fica_ESF_Rio & (pn.para <= 2024)].copy()
s["volta_esf_t2"] = [(c, y + 1) in esf for c, y in zip(s.CPF_PROF, s.para)]
g = s.groupby(["AP", "para"]).agg(saidas=("volta_esf_t2", "size"), pct_volta=("volta_esf_t2", lambda x: 100 * x.mean())).reset_index().rename(columns={"para": "ano"})
d = g.merge(painel, on=["AP", "ano"]); d = d[d.saidas >= 30]
for r in E5.estimar(d, "pct_volta", ["troca"], ["var_estoque"], B=9999):
    r.update(teste="T4d", desfecho="pct_saidas_esf_que_voltam_t2", media_sem_troca=d[d.troca == 0].pct_volta.mean(),
             media_com_troca=d[d.troca == 1].pct_volta.mean(), trocas=int(d.troca.sum())); res.append(r)
print("T4d", res[-1], flush=True)

# ---------- T5a ----------
k = ["CPF_PROF", "CNES_unificado", "categoria"]
fic = pn[pn.fica_unidade & (pn.para <= 2024)][["AP", "de", "para"] + k]
nxt = pn[["de"] + k + ["fica_unidade"]].rename(columns={"de": "para", "fica_unidade": "fica_de_novo"})
m = fic.merge(nxt, on=["para"] + k, how="left")
print("T5a: ficaram sem linha em t+1->t+2 (viraram residentes ou duplicidade):", int(m.fica_de_novo.isna().sum()), "de", len(m))
m = m.dropna(subset=["fica_de_novo"]).drop_duplicates(["para"] + k)
m["fica_de_novo"] = m.fica_de_novo.astype(bool)
g = m.groupby(["AP", "para"]).agg(ficaram=("fica_de_novo", "size"), pct_fica_de_novo=("fica_de_novo", lambda x: 100 * x.mean())).reset_index()
g["ano"] = g.para  # ano = t+1
g["troca_t"] = [troca(a, y) for a, y in zip(g.AP, g.para)]
g["troca_t1"] = [troca(a, y + 1) for a, y in zip(g.AP, g.para)]
ve = painel.rename(columns={"ano": "ano2", "var_estoque": "var_estoque_t1"})[["AP", "ano2", "var_estoque_t1"]]
g["ano2"] = g.para + 1; d5 = g.merge(ve, on=["AP", "ano2"]); d5 = d5[d5.ficaram >= 30]
for r in E5.estimar(d5, "pct_fica_de_novo", ["troca_t", "troca_t1"], ["var_estoque_t1"], B=9999):
    r.update(teste="T5a", desfecho="pct_que_ficou_e_fica_de_novo", dmd80=3.15 * r["ep"],
             media_sem_troca=d5[(d5.troca_t == 0) & (d5.troca_t1 == 0)].pct_fica_de_novo.mean(), trocas=int(d5.troca_t.sum())); res.append(r)
    print("T5a", r, flush=True)
c = res[-2]["coef"]; pv = res[-2]["p_wcr"]
leitura = ("absorcao duravel" if c >= -3 else ("absorcao so adia a saida" if pv < 0.05 else "inconclusivo"))
print("T5a leitura registrada:", leitura)
pd.DataFrame(res).assign(leitura_T5a=leitura).to_csv(os.path.join(OUT, "T4d_T5a_retorno_e_durabilidade.csv"), index=False, encoding="utf-8-sig")

# ---------- T5b ----------
bv = b[~b.residente].groupby(["ano"] + k).agg(vinc=("VINCULAC", lambda x: "|".join(sorted(set(x)))),
                                              tipo=("tipo_vinculo", lambda x: "|".join(sorted(set(x))))).reset_index()
f = pn[pn.fica_unidade][["AP", "de", "para"] + k].drop_duplicates()
f = f.merge(bv.rename(columns={"ano": "de", "vinc": "vinc_t", "tipo": "tipo_t"}), on=["de"] + k, how="left")
f = f.merge(bv.rename(columns={"ano": "para", "vinc": "vinc_t1", "tipo": "tipo_t1"}), on=["para"] + k, how="left")
f = f.dropna(subset=["vinc_t", "vinc_t1"])
RS = {("2.1", 2020), ("3.1", 2020), ("5.1", 2020), ("5.2", 2020)}
f["grupo"] = ["troca para a RioSaude 2020" if (a, y) in RS else ("demais trocas" if troca(a, y) else "sem troca") for a, y in zip(f.AP, f.para)]
f["muda_codigo"] = f.vinc_t != f.vinc_t1; f["muda_tipo"] = f.tipo_t != f.tipo_t1
f["de_os_para_empregaticio"] = f.vinc_t.str.contains("80400") & f.tipo_t1.str.contains("empregaticio") & ~f.tipo_t.str.contains("empregaticio")
t5 = f.groupby("grupo").agg(ficaram=("muda_codigo", "size"), pct_muda_codigo=("muda_codigo", lambda x: 100 * x.mean()),
                            pct_muda_tipo=("muda_tipo", lambda x: 100 * x.mean()),
                            pct_OS_para_empregaticio=("de_os_para_empregaticio", lambda x: 100 * x.mean())).reset_index()
print(t5.to_string())
t5.to_csv(os.path.join(OUT, "T5b_mudanca_de_vinculo.csv"), index=False, encoding="utf-8-sig")
# destino do vinculo (de -> para) nas trocas para a RioSaude, por AP
dd = f[f.grupo == "troca para a RioSaude 2020"].groupby(["AP", "tipo_t", "tipo_t1"]).size().rename("n").reset_index()
dd["pct_na_AP"] = 100 * dd.n / dd.groupby("AP").n.transform("sum")
print(dd.sort_values(["AP", "n"], ascending=[True, False]).to_string())
dd.to_csv(os.path.join(OUT, "T5b_destino_vinculo_riosaude.csv"), index=False, encoding="utf-8-sig")
# por AP x transicao, para descrever cada troca (sem inferencia)
pa = f[f.grupo != "sem troca"].groupby(["AP", "para", "grupo"]).agg(ficaram=("muda_tipo", "size"),
     pct_muda_tipo=("muda_tipo", lambda x: 100 * x.mean()), pct_OS_para_empregaticio=("de_os_para_empregaticio", lambda x: 100 * x.mean())).reset_index()
print(pa.to_string()); pa.to_csv(os.path.join(OUT, "T5b_por_troca.csv"), index=False, encoding="utf-8-sig")
