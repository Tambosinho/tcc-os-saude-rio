"""Diagnóstico do identificador e permanência da ESF. Só imprime contagens."""
import glob, re
import pandas as pd

CBO_ESF = {"225142", "223565"}
bases = {}
for f in sorted(glob.glob("cnes_pf_rj/rio_*.csv")):
    comp = re.search(r"rio_(\d{4})\.csv", f).group(1)
    bases[comp] = pd.read_csv(f, dtype=str, keep_default_na=False)

linhas = []
for comp, df in bases.items():
    cns = df.CNS_PROF.str.strip(); cpf = df.CPF_PROF.str.strip(); nome = df.NOMEPROF.str.strip()
    cns_ok = cns.str.fullmatch(r"\d{15}") & ~cns.str.fullmatch(r"9{15}")
    esf = df.CBO.str.strip().isin(CBO_ESF)
    # consistência: quantos CNS por CPF e CPF por CNS
    par = df.loc[cns_ok, ["CPF_PROF", "CNS_PROF"]].drop_duplicates()
    linhas.append({
        "comp": "20" + comp,
        "vinculos": len(df),
        "vinc_esf": int(esf.sum()),
        "cns_valido_%": round(100 * cns_ok.mean(), 1),
        "cns_98_%": round(100 * cns.str.startswith("98").mean(), 1),
        "nome_ok_%": round(100 * (nome != "").mean(), 1),
        "cpf_11dig_%": round(100 * cpf.str.fullmatch(r"\d{11}").mean(), 1),
        "cpf_len_tipico": cpf.str.len().mode().iat[0],
        "cns_distintos": cns[cns_ok].nunique(),
        "cpf_distintos": cpf.nunique(),
        "cpf_com_2+cns_%": round(100 * (par.groupby("CPF_PROF").size() > 1).mean(), 2),
    })
diag = pd.DataFrame(linhas)
print(diag.to_string(index=False))
diag.to_csv("diagnostico_identificador.csv", index=False)

def pares(df, chave):
    d = df[df.CBO.str.strip().isin(CBO_ESF)]
    return set(zip(d[chave].str.strip(), d.CNES.str.strip()))

print("\nPermanência ESF (médico 225142 + enfermeiro 223565), dez/t -> dez/t+1")
res = []
comps = sorted(bases)
for t, t1 in zip(comps, comps[1:]):
    if int(t1[:2]) - int(t[:2]) != 1:
        continue
    for chave in ["CNS_PROF", "CPF_PROF"]:
        a, b = pares(bases[t], chave), pares(bases[t1], chave)
        pb = {p for p, _ in b}
        res.append({"de": "20"+t, "para": "20"+t1, "chave": chave, "n_t": len(a),
                    "mesma_unidade_%": round(100*len(a & b)/len(a), 1),
                    "segue_no_rio_%": round(100*sum(p in pb for p, _ in a)/len(a), 1)})
perm = pd.DataFrame(res)
print(perm.to_string(index=False))
perm.to_csv("permanencia_esf.csv", index=False)

# CNS que mudam entre anos: pessoas com mesmo CPF e CNS diferente entre t e t+1
print("\nCPF com CNS diferente entre dezembros consecutivos (estabilidade do CNS):")
for t, t1 in zip(comps, comps[1:]):
    if int(t1[:2]) - int(t[:2]) != 1:
        continue
    m = (bases[t][["CPF_PROF","CNS_PROF"]].drop_duplicates()
         .merge(bases[t1][["CPF_PROF","CNS_PROF"]].drop_duplicates(), on="CPF_PROF", suffixes=("_t","_t1")))
    cpfs = m.CPF_PROF.nunique()
    mudou = m.groupby("CPF_PROF").apply(lambda g: not set(g.CNS_PROF_t) & set(g.CNS_PROF_t1)).sum()
    print(f"20{t}->20{t1}: {cpfs} CPFs presentes nos dois; {mudou} ({100*mudou/cpfs:.2f}%) sem CNS em comum")
