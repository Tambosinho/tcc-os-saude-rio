"""Versão 7.0, comentário #21 (Leon): quem é o grupo placebo 'fora da ESF' (y4)?
Composição média, de jul/2019 a jun/2022, por tipo de estabelecimento, tipo de vínculo e esfera da mantenedora. Só agregados."""
import os, pickle, pandas as pd
D = os.path.expanduser("~/mnt/TCC/03. Dados"); OUT = f"{D}/20. Revisao 7.0 - Bloco 6/02. Resultados"
M = f"{D}/09. CNES-PF mensal (trocas)/02. Microdados Rio (mensal)"
def meses():
    y, m = 2019, 7
    while (y, m) <= (2022, 6):
        yield y * 100 + m; m += 1
        if m > 12: y, m = y + 1, 1
TP = {"05": "hospital geral", "07": "hospital especializado", "73": "pronto atendimento", "20": "pronto-socorro geral",
      "21": "pronto-socorro especializado", "04": "policlínica", "36": "clínica ou centro de especialidade", "70": "CAPS"}
# códigos da tabela de forma de contratação do CNES (estabelecimento + empregador)
VI = {"0101": "vínculo empregatício, estatutário efetivo", "0102": "vínculo empregatício, empregado público celetista",
      "0103": "vínculo empregatício, contratado temporário", "0804": "intermediado, celetista",
      "0805": "intermediado, autônomo", "0802": "intermediado, contratado temporário"}
MAN = {"29468055": "municipal (Fundo Municipal de Saúde)", "42498717": "estadual", "00394544": "federal (Ministério da Saúde)", "00000000": "CNPJ próprio do estabelecimento"}
L = []
for ym in meses():
    _, P, _ = pickle.load(open(os.path.expanduser(f"~/work/f2cache/m_{ym}.pkl"), "rb"))
    f = pd.read_csv(f"{M}/pf_rio_{ym}.csv.gz", dtype=str, keep_default_na=False, usecols=["CPF_PROF", "CNES", "TP_UNID", "CNPJ_MAN", "VINCULAC"]).drop_duplicates(["CPF_PROF", "CNES"])
    x = P.merge(f, on=["CPF_PROF", "CNES"], how="left")
    x["tipo_estab"] = x.TP_UNID.map(TP).fillna("outros"); x["vinculo"] = x.VINCULAC.str[:4].map(VI).fillna("outros")
    x["mantenedora"] = x.CNPJ_MAN.str[:8].map(MAN).fillna("outra")
    L.append(pd.concat([x[c].value_counts(normalize=True).rename("p").reset_index().rename(columns={c: "categoria"}).assign(dimensao=c, ym=ym, n=len(x))
                        for c in ["tipo_estab", "vinculo", "mantenedora"]]))
R = pd.concat(L); T = R.groupby(["dimensao", "categoria"]).p.mean().mul(100).round(1).reset_index().sort_values(["dimensao", "p"], ascending=[True, False])
T.to_csv(f"{OUT}/R21_composicao_placebo.csv", index=False, encoding="utf-8-sig")
print("estoque médio:", round(R.drop_duplicates("ym").n.mean())); print(T.to_string(index=False))
