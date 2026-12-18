"""00_PROTOCOLO_FASE2_item24.md: taxa de rescisao (CODESP) por evento e k; criterio C2.4."""
import os, numpy as np, pandas as pd
B = os.path.expanduser("~/mnt/TCC/03. Dados/18. Revisao 5.0 - Fase 2/02. Resultados")
O = pd.read_csv(f"{B}/CODESP_agregados_24.csv", dtype={"AP": str}); O["ym"] = O.ym_texto.astype(int)
def add(ym, k):
    y, m = divmod(ym, 100); m += k; y += (m - 1) // 12; m = (m - 1) % 12 + 1; return y * 100 + m
PR = [("1.0", 202406), ("1.0", 202606), ("2.1", 202504), ("2.1", 202604), ("2.2", 202303), ("2.2", 202503), ("2.2", 202603), ("3.1", 202304), ("3.1", 202504), ("3.1", 202604),
      ("3.2", 202309), ("3.2", 202509), ("3.3", 202305), ("3.3", 202505), ("3.3", 202605), ("4.0", 202405), ("4.0", 202605), ("5.1", 202307), ("5.1", 202507),
      ("5.2", 202305), ("5.2", 202505), ("5.2", 202605), ("5.3", 202308), ("5.3", 202508)]
T = [("2.2", 202103), ("2.1", 202104), ("3.1", 202104), ("3.3", 202105), ("5.2", 202105), ("5.1", 202107), ("5.3", 202108), ("3.2", 202109), ("4.0", 202205), ("1.0", 202206)]
def serie(ap, m0, ks):
    base = O[(O.AP == ap) & (O.ym == add(m0, -1))]
    if base.empty or base.H.max() == 0: return None, None, {}
    b = base.loc[base.H.idxmax()]; ent, H0 = b.entidade, b.H; r = {}
    for k in ks:
        x = O[(O.AP == ap) & (O.ym == add(m0, k)) & (O.entidade == ent)]
        r[k] = 100 * x.R.sum() / H0 if len(x) else np.nan
    return ent, H0, r
rows = []
for tipo, evs, ks in [("prorrogacao", PR, range(-9, 10)), ("troca", T, range(-3, 4))]:
    for ap, m0 in evs:
        ent, H0, r = serie(ap, m0, ks)
        rows.append(dict(tipo=tipo, AP=ap, m0=m0, entidade=ent, H_k_menos_1=H0, **{f"k{k:+d}": v for k, v in r.items()}))
E = pd.DataFrame(rows); E.to_csv(f"{B}/F2_24_taxa_rescisao_por_evento.csv", index=False, encoding="utf-8-sig")
P = E[E.tipo == "prorrogacao"]; kcols = lambda a, b: [f"k{k:+d}" for k in range(a, b + 1)]
jan = P[kcols(0, 2)]; ref = P[kcols(-9, -4) + kcols(4, 9)]
max_jan = jan.max(axis=1); m_jan = np.nanmean(jan.values); m_ref = np.nanmean(ref.values)
c1 = bool((max_jan.dropna() <= 10).all()); c2 = m_jan < 2 * m_ref
print("prorrogacoes com relatorio em k-1:", P.H_k_menos_1.notna().sum(), "de", len(P))
print("eventos com relatorio por k (0..2):", jan.notna().sum().to_dict())
print(f"max taxa em k0..2 por evento: {max_jan.round(1).tolist()}")
print(f"media k0..2 = {m_jan:.2f}% | media referencia = {m_ref:.2f}% | razao = {m_jan / m_ref:.2f}")
print("C2.4 (i) nenhum mes > 10%:", c1, "| (ii) media < 2x referencia:", c2, "=>", "SUPORTADA" if c1 and c2 else "NAO SUPORTADA")
Tt = E[E.tipo == "troca"]; print("\nTrocas 2021-2022 (entidade que sai; taxa % do H de k-1):")
print(Tt[["AP", "m0", "entidade", "H_k_menos_1"] + kcols(-3, 3)].round(1).to_string(index=False))
pd.DataFrame([dict(eventos=len(P), com_relatorio=int(P.H_k_menos_1.notna().sum()), media_k0_2=m_jan, media_ref=m_ref, razao=m_jan / m_ref,
                   max_evento_k0_2=max_jan.max(), C24_i=c1, C24_ii=c2)]).to_csv(f"{B}/F2_24_criterio.csv", index=False, encoding="utf-8-sig")
