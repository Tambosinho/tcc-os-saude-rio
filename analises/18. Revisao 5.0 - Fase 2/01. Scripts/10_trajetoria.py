"""Item 2.3 (00_PROTOCOLO_FASE2_itens22_23.md + adendos 1 e 2): trajetoria de quem estava na AP em k-1.
Fonte: 13/04. tbCargaHoraria ESF mensal (mar/2019-dez/2024), so linhas do Rio. Saidas agregadas."""
import os, sys, glob, pickle, numpy as np, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados")
sys.path.insert(0, f"{D}/04. CNES Profissionais (H1)/01. Scripts"); sys.path.insert(0, f"{D}/17. Revisao 5.0 - Fase 1/01. Scripts")
from comum import APOIO, mapa_recadastro
from f1_comum import eventos
SRC = f"{D}/13. Expansao nacional (viabilidade)/04. tbCargaHoraria ESF mensal"; OUT = f"{D}/18. Revisao 5.0 - Fase 2/02. Resultados"
CA = os.path.expanduser("~/work/f23cache.pkl")
def add(ym, k):
    y, m = divmod(ym, 100); m += k; y += (m - 1) // 12; m = (m - 1) % 12 + 1; return y * 100 + m
c = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype=str)
APm = {a: c[c.ano == str(a)].dropna(subset=["AP_fixa"]).set_index("CNES").AP_fixa.to_dict() for a in range(2019, 2025)}
REC = mapa_recadastro()
if os.path.exists(CA): M, V = pickle.load(open(CA, "rb"))
else:
    M, V = {}, []
    for f in sorted(glob.glob(f"{SRC}/esf_*.csv.gz")):
        ym = int(f[-13:-7]); d = pd.read_csv(f, sep=";", dtype=str, keep_default_na=False)
        d = d[d.CO_UNIDADE.str.startswith("330455")]
        res = d.IND_VINCULACAO.str[:2].eq("05"); d = d[~res]
        vaz = d.EMP_RAIZ.eq(""); v01 = d.IND_VINCULACAO.str[:2].eq("01")
        V.append(dict(ym=ym, linhas=len(d), vazio=vaz.mean(), vazio_nao01=(vaz & ~v01).sum() / max((~v01).sum(), 1)))
        d = d.assign(CNES=d.CO_UNIDADE.str[6:].replace(REC))
        d["AP"] = d.CNES.map(APm[min(ym // 100, 2024)])
        d["emp"] = np.where(~vaz, d.EMP_RAIZ, np.where(v01, "PUBLICO", "?"))
        g = d.groupby(["CO_PROFISSIONAL_SUS", "CNES"]).agg(emp=("emp", lambda s: s.value_counts().index[0]), AP=("AP", "first"))
        M[ym] = g
    pickle.dump((M, V), open(CA, "wb"))
V = pd.DataFrame(V); V.to_csv(f"{OUT}/F2_23_viabilidade_cnpj.csv", index=False, encoding="utf-8-sig")
T = eventos(); PR = [("2.2", 202303), ("3.1", 202304), ("3.3", 202305), ("5.2", 202305), ("5.1", 202307), ("5.3", 202308), ("3.2", 202309), ("4.0", 202405), ("1.0", 202406)]
PRall = PR + [("1.0", 202606), ("2.1", 202504), ("2.2", 202503), ("3.1", 202504), ("3.2", 202509), ("3.3", 202505), ("5.1", 202507), ("5.2", 202505), ("5.3", 202508), ("4.0", 202605)]
viab_k = V.set_index("ym").vazio_nao01.reindex([add(m, -1) for _, m in T + PR])
print("viabilidade: meses k-1 com vazio (nao empregaticio) <= 30%:", (viab_k <= .30).mean().round(3), "| max", viab_k.max().round(3))
pessoas = {ym: set(g.index.get_level_values(0)) for ym, g in M.items()}
def classifica(ap, s, h):
    a = M.get(s); b = M.get(add(s, h))
    if a is None or b is None: return None
    a = a[a.AP == ap]; n = len(a)
    if n == 0: return None
    j = a.join(b[["emp"]].rename(columns={"emp": "emp_h"}), how="left")
    mesma = j.emp_h.notna(); ind = mesma & ((j.emp == "?") | (j.emp_h == "?"))
    A = (mesma & ~ind & (j.emp != j.emp_h)).sum(); Bq = (mesma & ~ind & (j.emp == j.emp_h)).sum()
    fora = j[~mesma]; noMun = ~fora.index.get_level_values(0).isin(pessoas[add(s, h)])
    return dict(n=n, A=A / n, B=Bq / n, IND=ind.sum() / n, C=(~noMun).sum() / n, D=noMun.sum() / n, A_AB=A / (A + Bq) if A + Bq else np.nan)
rows = []
for tipo, evs in [("troca", T), ("prorrogacao", PR)]:
    for ap, m0 in evs:
        s = add(m0, -1)
        for h in [3, 6]:
            r = classifica(ap, s, h)
            if r: rows.append(dict(tipo=tipo, AP=ap, m0=m0, h=h, **r))
        prim = next((k for k in range(0, 7) if (lambda r: r and r["A"] > r["B"])(classifica(ap, s, k + 1))), None)
        rows.append(dict(tipo=tipo, AP=ap, m0=m0, h="primeiro_k_A_maior_B", n=np.nan, A_AB=prim))
E = pd.DataFrame(rows)
# janelas-base
meses = sorted(M); evall = [(a, m) for a, m in T] + [("3.3", 202003)] + PRall
B = []
for ap in sorted({a for a, _ in T + PR}):
    for s in meses:
        if add(s, 3) not in M: continue
        if any(a == ap and abs((m // 100 * 12 + m % 100) - (s // 100 * 12 + s % 100)) <= 12 for a, m in evall): continue
        r = classifica(ap, s, 3)
        if r: B.append(dict(AP=ap, s=s, **r))
B = pd.DataFrame(B); base = B.groupby("AP")[["A_AB", "A", "B", "IND", "C", "D"]].mean()
E.to_csv(f"{OUT}/F2_23_trajetoria_por_evento.csv", index=False, encoding="utf-8-sig"); B.to_csv(f"{OUT}/F2_23_janelas_base.csv", index=False, encoding="utf-8-sig")
k3 = E[E.h == 3].copy(); k3["base_A_AB"] = k3.AP.map(base.A_AB); k3["dif_base"] = k3.A_AB - k3.base_A_AB
rng = np.random.default_rng(20261124)
t = k3[k3.tipo == "troca"].A_AB.dropna().values; p = k3[k3.tipo == "prorrogacao"].A_AB.dropna().values
bt = np.array([rng.choice(t, len(t)).mean() - rng.choice(p, len(p)).mean() for _ in range(9999)])
d0 = t.mean() - p.mean(); ic = np.percentile(bt, [2.5, 97.5])
db = k3[k3.tipo == "troca"].dif_base.dropna().values; bb = np.array([rng.choice(db, len(db)).mean() for _ in range(9999)]); icb = np.percentile(bb, [2.5, 97.5])
print(f"\nC2.3: A/(A+B) em k+3 troca {t.mean():.3f} (n={len(t)}) vs prorrogacao {p.mean():.3f} (n={len(p)}); dif {d0:.3f} IC [{ic[0]:.3f}, {ic[1]:.3f}] =>", "SUPORTADA" if ic[0] > 0 else "NAO SUPORTADA")
print(f"C2.3-base: dif troca - base da AP {db.mean():.3f} IC [{icb[0]:.3f}, {icb[1]:.3f}] =>", "SUPORTADA" if icb[0] > 0 else "NAO SUPORTADA", "| base media A/(A+B)", round(B.A_AB.mean(), 3), "janelas", len(B))
for tipo in ["troca", "prorrogacao"]:
    for h in [3, 6]:
        x = E[(E.tipo == tipo) & (E.h == h)]
        print(tipo, "k+%d" % h, "eventos", len(x), x[["A", "B", "IND", "C", "D", "A_AB"]].mean().round(3).to_dict())
print("base k+3", B[["A", "B", "IND", "C", "D"]].mean().round(3).to_dict())
print("primeiro k com A>B (trocas):", E[(E.tipo == "troca") & (E.h == "primeiro_k_A_maior_B")].A_AB.tolist())
pd.DataFrame([dict(troca=t.mean(), prorrogacao=p.mean(), dif=d0, ic_lo=ic[0], ic_hi=ic[1], dif_base=db.mean(), icb_lo=icb[0], icb_hi=icb[1])]).to_csv(f"{OUT}/F2_23_criterio.csv", index=False, encoding="utf-8-sig")
print(k3[["tipo", "AP", "m0", "n", "A", "B", "IND", "C", "D", "A_AB", "base_A_AB"]].round(2).to_string(index=False))
