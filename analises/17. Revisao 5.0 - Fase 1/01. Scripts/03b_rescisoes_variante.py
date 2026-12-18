"""Item 1.5, VARIANTE DECLARADA DEPOIS DE VER OS DADOS (nao confirmatoria).
Motivo: a regra registrada (media de k -3..-1 como referencia; pessoas/documentos >= 0,25) classificou mal
(a) as saidas da Viva Rio em 2020, cujo pico cai em k -1 porque a passagem foi em 21/02 e a regra do dia 15 leva m0 a marco,
e (b) a RioSaude 2.1/2021, que lanca varios documentos por pessoa.
Variante: referencia = media de k -9..-4; lancamento por pessoa = pelo menos 50 pessoas unicas em k -3..+6; mesmo limiar de pico."""
import os, sys, pickle, numpy as np, pandas as pd; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_comum import D, OUT, idx, eventos, trocas
O = pd.read_csv(f"{D}/15. Despesas OSINFO/02. Resultados/OS_resultados_com_estoque.csv")
A = pickle.load(open("/tmp/cn/osinfo_agg.pkl", "rb"))["RES"]
def ym_(i): return ((i - 1) // 12) * 100 + (i - 1) % 12 + 1
mapa = {r.evento: (r.sigla, str(r.contrato)) for r in O.itertuples()}
t = trocas(); t["dt"] = pd.to_datetime(t.data_inicio, dayfirst=True)
EV = [(f"{a}/{m // 100}", a, m) for a, m in eventos()] + [("3.3/2020 (resilicao)", "3.3", 202003)]
rows = []
for lab, ap, m0 in EV:
    if lab not in mapa: continue
    sig, ct = mapa[lab]; porm = {}; tot = set()
    for k in range(-9, 7):
        v = A.get((sig, ct, ym_(idx(m0) + k))); ps = v[1] if v else set(); porm[k] = len(ps)
        if k >= -3: tot |= ps
    base = np.mean([porm[k] for k in range(-9, -3)]); win = {k: porm[k] for k in range(-3, 7)}
    kmax = max(win, key=win.get)
    if len(tot) < 50: cls = "lancamento agregado"
    elif win[kmax] < max(3 * base, 50): cls = "sem pico"
    elif kmax == -1: cls = "pico em k -1"
    elif 0 <= kmax <= 2: cls = "pico na janela (k 0 a +2)"
    elif kmax >= 3: cls = "pico depois (k +3 a +6)"
    else: cls = "pico antes (k -3 a -2)"
    dia = t[(t.AP == ap) & (t.dt.map(lambda x: x.year * 100 + x.month) <= m0)].dt.max() if lab != "3.3/2020 (resilicao)" else pd.Timestamp("2020-02-21")
    rows.append(dict(evento=lab, entidade_que_sai=sig, data_inicio_nova=str(dia.date()) if pd.notna(dia) else "", m0=m0, k_pico=kmax,
                     pessoas_no_pico=win[kmax], media_k_m9_m4=round(base, 1), pessoas_k_m3_k6=len(tot), classificacao_variante=cls))
R = pd.DataFrame(rows); R.to_csv(f"{OUT}/F1_15b_rescisoes_variante_posterior.csv", index=False, encoding="utf-8-sig")
print(R.to_string()); print(R.classificacao_variante.value_counts().to_string())
