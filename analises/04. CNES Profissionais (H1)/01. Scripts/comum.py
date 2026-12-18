"""Funcoes e tabelas comuns aos scripts da H1."""
import os
import pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APOIO = os.path.join(BASE, "04. Tabelas de apoio (unidades e equipes)")
PF = os.path.join(BASE, "02. Microdados PF Rio (dezembros)")
RES = os.path.join(BASE, "03. Resultados")
ANOS = range(2010, 2026)
APS = {'10': '1.0', '21': '2.1', '22': '2.2', '31': '3.1', '32': '3.2', '33': '3.3', '40': '4.0', '51': '5.1', '52': '5.2', '53': '5.3'}

def norm_ap(x):
    """Mesma regra do esf_ap.py (16/11): DISTRSAN '0021' -> 2.1."""
    s = str(x or '').strip().replace('.', '')
    if not s.isdigit(): return None
    s = s.lstrip('0')
    if s == '4': s = '40'
    if s == '1': s = '10'
    return APS.get(s)

# Trocas de gestor: tabela definitiva da etapa 3.1 (05. Trocas de gestor (Fase 3)/3.1_trocas_gestor.csv), 25 trocas,
# identica a lista usada em testes.py da Parte 2. Entradas iniciais (adm. direta -> OS) nao contam como troca.
TROCAS_CSV = os.path.join(BASE, "05. Trocas de gestor (Fase 3)", "3.1_trocas_gestor.csv")
def trocas():
    return pd.read_csv(TROCAS_CSV, dtype={"AP": str})
TROCAS_PROV = {ap: sorted(g.ano_troca.astype(int)) for ap, g in trocas().groupby("AP")}  # nome mantido por compatibilidade

def ep(ano): return pd.read_csv(os.path.join(APOIO, f"ep_esf_rio_{ano}.csv.gz"), dtype=str, keep_default_na=False)
def st(ano): return pd.read_csv(os.path.join(APOIO, f"st_rio_{ano}.csv.gz"), dtype=str, keep_default_na=False)
def pf(ano): return pd.read_csv(os.path.join(PF, f"pf_rio_{ano}12.csv.gz"), dtype=str, keep_default_na=False)

# ---- Regras consolidadas da Fase 2 (20/11/2026) ----
# Profissional da ESF (D2-b): CBO de ESF em unidade com eSF ativa no ano.
CBO_ESF = {2010: {"223116": "medico", "2235C1": "enfermeiro"}}   # 2010: codificacao antiga (etapa 2.4)
CBO_ESF_PADRAO = {"225142": "medico", "223565": "enfermeiro"}  # 2011 em diante
# Tipo de vinculo (2 primeiros digitos de VINCULAC, ficha de cadastro do CNES):
# 01 empregaticio, 02 autonomo, 03 cooperativa, 04 outros, 05 residencia, 06 estagio, 07 bolsa, 08 intermediado, 09 informal
VINCULO = {"01": "empregaticio", "02": "autonomo", "03": "cooperativa", "04": "outros", "05": "residencia",
           "06": "estagio", "07": "bolsa", "08": "intermediado", "09": "informal"}
# Decisao de 20/11: residentes (vinculo 05) FORA da medida principal; incluidos so no teste de robustez.

def mapa_recadastro():
    """Codigo antigo -> codigo novo das 4 unidades recadastradas no mesmo endereco (etapa 2.2)."""
    r = pd.read_csv(os.path.join(APOIO, "cnes_recadastramentos.csv"), dtype=str)
    return dict(zip(r.cnes_antigo, r.cnes_novo))

def profissionais_esf(ano, cnes_ap=None):
    """Medicos e enfermeiros da ESF em dezembro do ano: uma linha por pessoa x unidade x categoria."""
    if cnes_ap is None:
        cnes_ap = pd.read_csv(os.path.join(APOIO, "cnes_ap_ano.csv.gz"), dtype={"CNES": str})
    p = pf(ano); p["categoria"] = p.CBO.map(CBO_ESF.get(ano, CBO_ESF_PADRAO)); p = p[p.categoria.notna()]
    u = cnes_ap[(cnes_ap.ano == ano) & cnes_ap.tem_esf][["CNES", "AP_fixa"]]
    p = p.merge(u, on="CNES", how="inner")
    h = (pd.to_numeric(p.HORA_AMB, errors="coerce").fillna(0) + pd.to_numeric(p.HORAOUTR, errors="coerce").fillna(0))
    p["fte"] = h.clip(upper=40) / 40
    p["tipo_vinculo"] = p.VINCULAC.str[:2].map(VINCULO).fillna("nao informado")
    p["residente"] = p.tipo_vinculo == "residencia"
    p["CNES_unificado"] = p.CNES.replace(mapa_recadastro())
    p = (p.sort_values(["residente", "fte"], ascending=[True, False])          # se a pessoa tem 2 vinculos na mesma
          .drop_duplicates(["CPF_PROF", "CNES", "categoria"]))                  # unidade/categoria, fica o nao residente
    p["ano"] = ano
    return p[["ano", "CPF_PROF", "CNES", "CNES_unificado", "AP_fixa", "categoria", "CBO", "VINCULAC", "tipo_vinculo",
              "residente", "fte"]].rename(columns={"AP_fixa": "AP"})

# ---- Variantes de troca (etapa 3.3, 20/11/2026) ----
def trocas_variante(nome="base"):
    """base = 25 trocas; R1 = + AP 3.3 em 2020; R2 = sem a troca parcial da AP 4.0 em 2020; R3 = sem as trocas de 2011.
    Devolve dict AP -> lista de anos."""
    t = trocas(); t["ano_troca"] = t.ano_troca.astype(int)
    if nome == "R2": t = t[t.entra_em_R2_sem_troca_parcial == "sim"]
    if nome == "R3": t = t[t.entra_em_R3_sem_2011 == "sim"]
    out = {ap: sorted(g.ano_troca) for ap, g in t.groupby("AP")}
    if nome == "R1": out["3.3"] = sorted(out.get("3.3", []) + [2020])
    return out
