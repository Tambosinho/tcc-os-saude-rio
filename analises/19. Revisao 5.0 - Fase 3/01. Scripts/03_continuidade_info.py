"""Item 3.2 (00_PROTOCOLO_FASE3_item32.md, 2026-11-24T14:47:16Z): codificacao I1-I6 por busca + trecho. Corpus em ~/work/f32/txt (descompactado do zip da pasta 10)."""
import glob, re, os, pandas as pd
T = os.path.expanduser("~/work/f32/txt"); OUT = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3/02. Resultados")
P = {
 "I1_guarda_OS": r"guarda[^.;]{0,60}prontu[aá]rio|prontu[aá]rio[^.;]{0,60}guarda",
 "I2_prontuario_da_unidade": r"prontu[aá]rio[^.;]{0,150}(perten\w+|permanec\w+)[^.;]{0,80}(unidade|munic|contratante|sms)",
 "I3_PEP_contratado_pela_OS": r"empresa (prestadora de servi[cç]os )?de prontu[aá]rio eletr[oô]nico( por ela contratada)?",
 "I4_dados_do_municipio": r"(banco|base)s? de dados[^.;]{0,120}propriedade d[ao] (contratante|munic|sms|secretaria)|dados[^.;]{0,60}propriedade d[ao] (contratante|munic)",
 "I5_backup_migracao": r"backup|c[oó]pia de seguran[cç]a|migra[cç][aã]o dos dados",
 "I5b_entrega_ao_fim": r"(t[eé]rmino|encerramento|extin[cç][aã]o|rescis[aã]o)[^.;]{0,160}(dados|prontu[aá]rio|sistema|banco de dados)[^.;]{0,80}(entreg|devol|transfer|disponibiliz)",
}
rows = []
for c in sorted({os.path.basename(f).split("__p")[0] for f in glob.glob(f"{T}/*.txt")}):
    pags = sorted(glob.glob(f"{T}/{c}__p*.txt"))
    for item, pat in P.items():
        hit = None
        for f in pags:
            t = open(f, errors="ignore").read().replace("\n", " ")
            m = re.search(pat, t, flags=re.I)
            if m: hit = (int(f[-8:-4]), t[max(0, m.start() - 160):m.end() + 200].strip()); break
        rows.append(dict(contrato=c, item=item, achado="sim" if hit else "nao localizado", pagina=hit[0] if hit else None, trecho=hit[1] if hit else ""))
R = pd.DataFrame(rows)
# conferencia manual (OCR truncado na p. 41 do CG 002/2021 da AP 3.3: mesma clausula dos demais contratos de 2021-2022)
for it in ["I3_PEP_contratado_pela_OS", "I4_dados_do_municipio"]:
    k = (R.contrato.str.startswith("AP3.3__Contrato-de-Gestao-002_2021")) & (R.item == it)
    R.loc[k, ["achado", "pagina", "trecho"]] = ["sim (OCR truncado; conferir imagem)", 41, "p. 41: 'O banco de dados de todos os pacientes e de propri[edade]... A CONTRATADA ou a empresa de prontuario [eletronico]...'"]
# I6: termos de encerramento/resilicao/rescisao
E = os.path.expanduser("~/mnt/TCC/03. Dados/08. Custos da troca (pre-registrado)/04. Textos OCR")
for f in sorted(glob.glob(f"{E}/*")):
    if not re.search(r"encerr|resili|rescis", f, re.I): continue
    t = open(f, errors="ignore").read().replace("\n", " "); m = re.search(r"prontu[aá]rio|banco de dados|base de dados|sistema de informa|dados dos pacientes", t, re.I)
    rows.append(dict(contrato=os.path.basename(f)[:-4], item="I6_termo_menciona_info", achado="sim" if m else "nao localizado", pagina=None, trecho=t[max(0, m.start()-200):m.end()+200] if m else ""))
R = pd.concat([R, pd.DataFrame([r for r in rows if r["item"] == "I6_termo_menciona_info"])]); R.to_csv(f"{OUT}/F3_32_itens_por_contrato_bruto.csv", index=False, encoding="utf-8-sig")
print(R[R.item!="I6_termo_menciona_info"].pivot(index="contrato", columns="item", values="achado").to_string())
print(R[R.item=="I6_termo_menciona_info"][["contrato","achado","trecho"]].to_string())
