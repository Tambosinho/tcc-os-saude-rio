import os, pandas as pd
from estilo_fig import *
import matplotlib.patches as mp
B = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3")
C = pd.read_csv(f"{B}/02. Resultados/F3_32_itens_por_contrato.csv", encoding="utf-8-sig", index_col=0)
nome = lambda c: {"AP4.0__CONTRATO-DE-GESTAO-002_2020-EMERGENCIAL-CAP-4_compressed": "4.0 – CG 002/2020 (emerg.)", "AP4.0__Contrato-de-Gestao-0112019-Emergencial": "4.0 – CG 011/2019 (emerg.)"}.get(c)
import re
def rot(c):
    n = nome(c)
    if n: return n
    ap = c[2:5]; m = re.search(r"(\d{1,3})[._-]?(20\d\d|21)(?!\d)", c.split("__")[1].replace("CG_002_21", "002_2021"))
    num = re.search(r"(?:CG|Gestao|Gestão)[-_ ]?(?:no-|n[oº]-)?0*(\d+)[._-](20\d\d)", c.split("__")[1]) or re.search(r"(\d{3})[._]?(20\d\d)", c)
    return f"{ap} – CG {int(num.group(1)):03d}/{num.group(2)}" if num else f"{ap} – CG 002/2021"
IT = [("I4_dados_do_municipio", "Dados dos\npacientes são\ndo Município"), ("I5_backup_migracao", "Backup e\npadrões de\nmigração"),
      ("I3_PEP_contratado_pela_OS", "Prontuário\neletrônico\ncontratado\npela OS"), ("I5b_entrega_ao_fim", "Entrega de\ndados no texto\noriginal do\ncontrato"),
      ("I2_prontuario_da_unidade", "Prontuário\npermanece\nna unidade"), ("I7_devolucao_SMS_TA_LGPD_2025", "Devolução à\nSMS até 10 dias\napós o término\n(aditivo 2025)")]
fig, ax = plt.subplots(figsize=(15 * CM, 10.5 * CM)); n = len(C)
for i, (c, r) in enumerate(C.iterrows()):
    for j, (k, _) in enumerate(IT):
        v = str(r[k]); s = v.startswith("sim"); nv = v.startswith("nao verif"); na = v.startswith("nao se aplica")
        ax.add_patch(mp.Rectangle((j, n - 1 - i), 1, 1, fc=AZUL if s else "white", ec=CINZA, lw=.5, hatch="..." if nv else None))
        ax.text(j + .5, n - .5 - i, "Sim" if s else ("?" if nv else ("n/a" if na else "–")), ha="center", va="center", fontsize=7, color="white" if s else TEXTO)
ax.axhline(n - 10, color=TEXTO, lw=1.2)
ax.text(len(IT) + .1, n - 5, "Vigentes\n(2021–2022)", va="center", fontsize=7.5); ax.text(len(IT) + .1, n - 10 - 3.5, "Encerrados\n(2019–2020)", va="center", fontsize=7.5)
ax.set_xlim(0, len(IT) + 1.6); ax.set_ylim(0, n); ax.set_xticks([j + .5 for j in range(len(IT))]); ax.set_xticklabels([l for _, l in IT], fontsize=6.4); ax.xaxis.tick_top()
ax.set_yticks([n - .5 - i for i in range(n)]); ax.set_yticklabels([rot(c) for c in C.index], fontsize=7)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
salvar(fig, f"{B}/03. Figuras/F3_32a_continuidade_informacao")
print([rot(c) for c in C.index])
