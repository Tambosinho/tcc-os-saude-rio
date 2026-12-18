"""00_PROTOCOLO_FASE1.md, item 1.5: pessoas com rescisao lancada no OSINFO por evento, de k -3 a +6.
Usa o agregado /tmp/cn/osinfo_agg.pkl (contrato x mes, nomes so como hash com sal aleatorio, fora da pasta do TCC).
So contagens sao gravadas.
Definicoes operacionais (fixadas antes de ver as series por evento; declaradas no relatorio):
- lancamento por pessoa: pessoas unicas / documentos >= 0,25 na janela -3..+6; caso contrario, "sem medida por pessoa";
- pico: mes com mais pessoas; "sem pico" se esse maximo for menor que 3 vezes a media mensal de -3..-1 e menor que 50 pessoas."""
import os, sys, pickle, numpy as np, pandas as pd; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_comum import D, OUT, idx, eventos
O = pd.read_csv(f"{D}/15. Despesas OSINFO/02. Resultados/OS_resultados_com_estoque.csv")
A = pickle.load(open("/tmp/cn/osinfo_agg.pkl", "rb"))["RES"]
def ym_(i): return ((i - 1) // 12) * 100 + (i - 1) % 12 + 1
mapa = {r.evento: (r.sigla, str(r.contrato), r.est_todas_CBO_trocado) for r in O.itertuples()}
EV = [(f"{a}/{m // 100}", a, m) for a, m in eventos()]
EV.append(("3.3/2020 (resilicao)", "3.3", 202003))      # R1: Viva Rio -> RioSaude, 21/02/2020 (m0 = mar/2020 pela regra do dia 15)
rows = []; ser = []
for lab, ap, m0 in EV:
    if lab not in mapa: continue
    sig, ct, est = mapa[lab]; tot_p = set(); tot_d = 0; porm = {}
    for k in range(-3, 7):
        m = ym_(idx(m0) + k); v = A.get((sig, ct, m))
        n_d, ps = (v[0], v[1]) if v else (0, set())
        porm[k] = len(ps); tot_p |= ps; tot_d += n_d
        ser.append(dict(evento=lab, k=k, ym=m, documentos=n_d, pessoas=len(ps)))
    por_pessoa = tot_d > 0 and len(tot_p) / tot_d >= 0.25
    kmax = max(porm, key=porm.get); pre = np.mean([porm[k] for k in (-3, -2, -1)])
    if not por_pessoa: cls = "sem medida por pessoa"
    elif porm[kmax] < max(3 * pre, 50): cls = "sem pico"
    elif 0 <= kmax <= 2: cls = "pico na janela (k 0 a +2)"
    elif kmax >= 3: cls = "pico depois (k +3 a +6)"
    else: cls = "pico antes (k -3 a -1)"
    jan = sum(porm[k] for k in (0, 1, 2)); dep = sum(porm[k] for k in range(3, 7))
    rows.append(dict(evento=lab, entidade_que_sai=sig, contrato=ct, pessoas_unicas_m3_m6=len(tot_p), documentos=tot_d,
                     pessoas_k0_k2=jan, pessoas_k3_k6=dep, k_pico=kmax, pessoas_no_pico=porm[kmax], media_k_m3_m1=pre,
                     estoque_ESF_CNES=est, razao_k0_k2_sobre_estoque=(jan / est if est and est == est else np.nan), classificacao=cls))
R = pd.DataFrame(rows); R.to_csv(f"{OUT}/F1_15_rescisoes_por_evento.csv", index=False, encoding="utf-8-sig")
pd.DataFrame(ser).to_csv(f"{OUT}/F1_15_rescisoes_serie_k.csv", index=False, encoding="utf-8-sig")
print(R.drop(columns=["contrato"]).round(2).to_string()); print(R.classificacao.value_counts().to_string())
