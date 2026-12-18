"""00_PROTOCOLO_BLOCO1: excesso por destino, origem dos entrantes, saida tardia e perfil de tempo de casa."""
import os, numpy as np, pandas as pd
OUT=os.path.expanduser("~/mnt/TCC/03. Dados/14. Rio - frentes de valor/02. Por que saem - bloco 1/02. Resultados")
X=pd.read_csv(f"{OUT}/B1_ap_mes.csv"); T=X[X.grupo=="troca"].reset_index(drop=True); Bs=X[X.grupo=="base"]
DEST=["mesma_unidade","outra_ESF","residencia","publico_sem_ESF","privado","outra_situacao","fora_cadastro_Rio"]
ORIG=["rede_OS_entrante","ESF_outra_OS","residencia","publico_sem_ESF","privado","outra_situacao","novo_cadastro_Rio"]
for h in (3,6,12):
    for d in DEST:
        for df in (X,T,Bs): pass
def col(df,c): return df[c] if c in df else 0
baseAP=Bs.groupby("AP").sum(numeric_only=True)
def taxa_base(T_,num,den,cond=None):
    w=T_.groupby("AP")[den].sum(); b=baseAP if cond is None else Bs[Bs[cond]==1].groupby("AP").sum(numeric_only=True)
    r=(b[num]/b[den]).reindex(w.index); return float((r*w).sum()/w.sum())
def bloco(T_):
    out={}
    out["saida_troca"]=100*T_.sai.sum()/T_.est.sum(); out["saida_base"]=100*taxa_base(T_,"sai","est")
    for h in (3,6,12):
        cond="h12_ok" if h==12 else None
        for d in DEST:
            c_=f"d{h}_{d}"; tt=100*col(T_,c_).sum()/T_.est.sum(); bb=100*taxa_base(T_,c_,"est",cond) if c_ in X else 0
            out[f"h{h}_{d}_troca"]=tt; out[f"h{h}_{d}_base"]=bb; out[f"h{h}_{d}_exc"]=tt-bb
        tot=sum(out[f"h{h}_{d}_exc"] for d in DEST); out[f"h{h}_exc_total"]=tot
        for d in DEST: out[f"h{h}_{d}_parte"]=out[f"h{h}_{d}_exc"]/tot if tot else np.nan
        for d in DEST: out[f"h{h}_{d}_ret_saidas_troca"]=col(T_,f"d{h}_{d}").sum()/T_.sai.sum()
    for o in ORIG:
        c_=f"o_{o}"; out[f"orig_{o}_troca"]=col(T_,c_).sum()/T_.entr.sum(); out[f"orig_{o}_base"]=taxa_base(T_,c_,"entr")
    out["tardia_troca"]=100*T_.sai_tardia.sum()/T_.fic.sum(); out["tardia_base"]=100*taxa_base(T_,"sai_tardia","fic","tardia_ok")
    for b in ["t<6","t6_11","t12+"]:
        out[f"saida_{b}_troca"]=100*T_[f"sai_{b}"].sum()/T_[f"est_{b}"].sum(); out[f"saida_{b}_base"]=100*taxa_base(T_,f"sai_{b}",f"est_{b}")
    out["H3i_diff_troca"]=out["saida_t12+_troca"]-out["saida_t<6_troca"]; out["H3i_diff_base"]=out["saida_t12+_base"]-out["saida_t<6_base"]
    return out
r=bloco(T); rng=np.random.default_rng(20261123); bs=[bloco(T.iloc[rng.integers(0,len(T),len(T))].reset_index(drop=True)) for _ in range(1000)]
ic=lambda k: np.nanpercentile([b[k] for b in bs],[2.5,97.5])
pd.Series(r).to_csv(f"{OUT}/B1_resultados.csv",encoding="utf-8-sig")
print(f"Saida em 3 meses: troca {r['saida_troca']:.1f}% | base padronizada {r['saida_base']:.1f}% | excesso {r['saida_troca']-r['saida_base']:.1f} pp")
for h in (3,6,12):
    print(f"\n== DESTINO em m+{h} (por 100 vinculos de estoque) | excesso total {r[f'h{h}_exc_total']:.1f}")
    print(f"{'categoria':20s} {'troca':>7s} {'base':>7s} {'excesso':>8s} {'parte do excesso':>18s} {'IC95 parte':>18s} {'% das saidas troca':>18s}")
    for d in DEST:
        lo,hi=ic(f"h{h}_{d}_parte"); print(f"{d:20s} {r[f'h{h}_{d}_troca']:7.1f} {r[f'h{h}_{d}_base']:7.1f} {r[f'h{h}_{d}_exc']:8.1f} {100*r[f'h{h}_{d}_parte']:17.0f}% [{100*lo:5.0f}%, {100*hi:5.0f}%] {100*r[f'h{h}_{d}_ret_saidas_troca']:17.1f}%")
print("\n== ORIGEM dos entrantes (composicao)")
for o in ORIG: print(f"{o:20s} troca {100*r[f'orig_{o}_troca']:5.1f}% | base {100*r[f'orig_{o}_base']:5.1f}%")
print(f"\n== SAIDA TARDIA (m+6/m+7) de quem atravessou: troca {r['tardia_troca']:.1f}% | base {r['tardia_base']:.1f}% | IC troca {ic('tardia_troca').round(1)}")
print("\n== TEMPO DE CASA: taxa de saida em 3 meses")
for b in ["t<6","t6_11","t12+"]: print(f"{b:6s} troca {r[f'saida_{b}_troca']:.1f}% | base {r[f'saida_{b}_base']:.1f}%")
print(f"diferencial (>=12 - <6): troca {r['H3i_diff_troca']:.1f} | base {r['H3i_diff_base']:.1f} | dif-em-dif {r['H3i_diff_troca']-r['H3i_diff_base']:.1f} IC {np.percentile([b['H3i_diff_troca']-b['H3i_diff_base'] for b in bs],[2.5,97.5]).round(1)}")
ret6=r["h6_mesma_unidade_ret_saidas_troca"]; ret12=r["h12_mesma_unidade_ret_saidas_troca"]
bret6=r["h6_mesma_unidade_base"]/r["saida_base"]; bret12=r["h12_mesma_unidade_base"]/r["saida_base"]
print(f"retorno a mesma unidade entre quem saiu: 6m troca {100*ret6:.1f}% vs base {100*bret6:.1f}% | 12m troca {100*ret12:.1f}% vs base {100*bret12:.1f}%")
print("\n== REGRAS")
print("H1:", "SUPORTADA" if r["orig_rede_OS_entrante_troca"]>=.25 and r["orig_rede_OS_entrante_troca"]>=2*r["orig_rede_OS_entrante_base"] else "NAO SUPORTADA")
h3i=r['H3i_diff_troca']-r['H3i_diff_base']>=5; h3ii=(ret6>=.10 and ret6>=2*bret6) or (ret12>=.10 and ret12>=2*bret12)
print("H3:", "SUPORTADA" if (h3i or h3ii) else "NAO SUPORTADA", f"(i {h3i}, ii {h3ii})")
print("H6:", "SUPORTADA" if r["tardia_troca"]-r["tardia_base"]>=3 else "NAO SUPORTADA")
print("H7:", "SUPORTADA" if r["h6_publico_sem_ESF_parte"]+r["h6_privado_parte"]>=.25 else "NAO SUPORTADA", f"({100*(r['h6_publico_sem_ESF_parte']+r['h6_privado_parte']):.0f}%)")
print("H8:", "SUPORTADA" if max(r["h6_residencia_parte"],r["h12_residencia_parte"])>=.10 else "NAO SUPORTADA")
print("H9:", "SUPORTADA" if r["h12_fora_cadastro_Rio_parte"]>=.5 else "NAO SUPORTADA", f"({100*r['h12_fora_cadastro_Rio_parte']:.0f}%)")
