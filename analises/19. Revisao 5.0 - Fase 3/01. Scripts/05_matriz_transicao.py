"""3.3 (00_PROTOCOLO_FASE3_item33.md, 2026-11-24T14:44:10Z): matriz fonte x dimensao com evidencia. Fontes acessadas em 24/11/2026."""
import os, pandas as pd
from estilo_fig import *
import matplotlib.patches as mp
B = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3")
S, P, N, X = "Prevê", "Prevê em parte", "Não localizado", "[PENDENTE]"
M = [
 ("Rio de Janeiro (Município)", "Contratos de gestão vigentes (2021–2022); Decreto 55.809/2025", [
   (P, "Cl. Nona, XXX: na extinção, a OS coopera com o 'grupo de transição' e presta informações; sem prazo de operação conjunta"),
   (N, "Nenhum contrato obriga ou prioriza o aproveitamento da equipe (busca no texto integral, 22/11/2026)"),
   (N, "Sem cronograma de assunção nas cláusulas lidas"),
   (P, "Banco de dados dos pacientes é da CONTRATANTE, com backup e padrões de migração (10 de 10 contratos vigentes); aditivos LGPD de 2025, Cl. 24ª: devolver à SMS os dados do prontuário em até 10 dias após o término (11 de 11). Nada sobre a passagem à sucessora durante a transição"),
   (P, "Conta de provisionamento e projeção mensal do custo de rescisão; destino do saldo na troca não definido"),
   (N, "Sem regra; antecedência observada de 3 a 52 dias (item 3.1). Aditivos de 2026: o contrato pode ser resolvido assim que concluído o chamamento público (Cl. Quinta)"),
   (P, "Indicador de rotatividade da equipe mínima (até 5% por trimestre, CG 01/2021 AP 3.1), sem vínculo com a transição"),
   (P, "Dever de cooperar com o grupo de transição (Cl. Nona, XXX)")]),
 ("São Paulo (Município)", "Chamamento Público 002/2025 SMS/SEGA-CPCS e Anexo XV (minuta)", [
   (S, "Item 10.1–10.2: as duas OS atuam em conjunto por até 60 dias a partir da ordem de início"),
   (S, "Item 7.3.2, III, iii: diretriz de 'preservar a força de trabalho em exercício'; plano de transição de cargos e vínculos para 12 meses; sub-rogação (item v); até 10 pontos (8.2.3)"),
   (S, "Anexo VII e minuta cl. 2.2: no mínimo 50% das unidades em 30 dias, o restante nos 30 seguintes; cronograma pontuado (até 7 pontos)"),
   (P, "Item 7.3.2, III, viii: prontuário eletrônico e sistemas da SMS priorizados; minuta cl. 4.33: a contratante detém e controla os dados. Entrega ao fim não localizada"),
   (P, "Minuta cl. 10.1.2: contas de provisionamento; destino do saldo não localizado"),
   (N, "Seleção não vinculada ao fim do contrato vigente"),
   (P, "Minuta cl. 2.4: metas monitoradas na transição sem efeito financeiro; sem meta de retenção"),
   (P, "Item 10.1: atuação conjunta 'para assegurar a regularidade e a continuidade dos serviços'")]),
 ("Espírito Santo (Estado)", "Lei Complementar 993/2021", [
   (N, "Só a desativação para o Estado (art. 18, § 2º; art. 22)"), (N, "Art. 15: obrigações trabalhistas integrais da OS; sem aproveitamento"),
   (N, "Sem cronograma"), (N, "Sem regra de entrega de prontuário ou dados"),
   (S, "Art. 7º, VII: mecanismo de provisão das verbas trabalhistas de desmobilização de pessoal"),
   (N, "Vigência de até 10 anos, prorrogável até 20 (art. 13); sem antecedência"), (N, "Sem meta de transição"),
   (P, "Art. 21: atividades indispensáveis à assistência mantidas na rescisão, por servidor designado")]),
 ("Rio de Janeiro (Estado)", "Lei 8.986/2020", [(X, "Texto oficial não acessível em 24/11/2026 (ALERJ)")] * 8),
 ("Bahia (Estado)", "Lei 15.176/2026; Resolução CONGEOS 77/2023", [
   (N, "Não trata de transição entre OS"), (N, "Só cessão de servidores estaduais (arts. 63–64)"), (N, "Sem cronograma"),
   (N, "Só guarda de documentos de prestação de contas (art. 59)"),
   (S, "Res. CONGEOS 77/2023, art. 7º: saldo da conta vinculada devolvido após as rescisões; só segue para novo contrato se for a mesma OS e houver reaproveitamento dos empregados"),
   (N, "Contrato de até 5 anos, renovável até 10 (art. 37); sem antecedência"), (N, "Sem meta de transição"),
   (P, "Art. 47, I: na extinção unilateral, o Estado pode assumir a execução para manter a continuidade")]),
 ("Pernambuco (Estado)", "Decreto 58.200/2025", [
   (N, "Não trata de transição entre OSS"), (N, "Só normas de recrutamento da OSS (art. 26)"), (N, "Sem cronograma"),
   (N, "Sem regra de entrega de prontuário ou dados"),
   (S, "Art. 29, III: conta específica para o provisionamento previsto na Lei 15.210/2013"),
   (N, "Art. 27: assinatura em até 10 dias da homologação; sem antecedência mínima em relação ao fim do contrato"),
   (N, "Sem meta de transição"), (P, "Art. 44: na intervenção, o Estado assume o serviço com o pessoal empregado, para a continuidade")]),
]
DIM = ["D1 Operação conjunta", "D2 Força de trabalho", "D3 Cronograma de assunção", "D4 Prontuário e dados", "D5 Verbas rescisórias",
       "D6 Antecedência da seleção", "D7 Meta de transição", "D8 Continuidade do serviço"]
rows = [dict(fonte=f, instrumento=i, dimensao=DIM[j], codigo=c, evidencia=e) for f, i, cel in M for j, (c, e) in enumerate(cel)]
pd.DataFrame(rows).to_csv(f"{B}/02. Resultados/F3_33_matriz.csv", index=False, encoding="utf-8-sig")
# figura
COR = {S: AZUL, P: "#8fa3bf", N: "white", X: "white"}; TX = {S: "Sim", P: "Parcial", N: "–", X: "?"}
fig, ax = plt.subplots(figsize=(16 * CM, 8.2 * CM)); nr, nc = len(M), len(DIM)
for i, (f, _, cel) in enumerate(M):
    for j, (c, _) in enumerate(cel):
        ax.add_patch(mp.Rectangle((j, nr - 1 - i), 1, 1, fc=COR[c], ec=CINZA, lw=.6, hatch="///" if c == X else None))
        ax.text(j + .5, nr - .5 - i, TX[c], ha="center", va="center", fontsize=7.5, color="white" if c == S else TEXTO)
ax.set_xlim(0, nc); ax.set_ylim(0, nr); ax.set_xticks([j + .5 for j in range(nc)]); ax.set_xticklabels(["D1\nOperação\nconjunta","D2\nForça de\ntrabalho","D3\nCronograma\nde assunção","D4\nProntuário\ne dados","D5\nVerbas\nrescisórias","D6\nAntecedência\nda seleção","D7\nMeta de\ntransição","D8\nContinuidade\ndo serviço"], fontsize=6.8)
ax.xaxis.tick_top(); ax.set_yticks([nr - .5 - i for i in range(nr)]); ax.set_yticklabels([m[0] for m in M], fontsize=7.5)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
h = [mp.Patch(fc=AZUL, ec=CINZA, label="Prevê"), mp.Patch(fc="#8fa3bf", ec=CINZA, label="Prevê em parte"), mp.Patch(fc="white", ec=CINZA, label="Não localizado"),
     mp.Patch(fc="white", ec=CINZA, hatch="///", label="Texto oficial pendente")]
ax.legend(handles=h, loc="upper center", bbox_to_anchor=(.45, -.03), ncol=4, fontsize=7.5, handlelength=1.4)
salvar(fig, f"{B}/03. Figuras/F3_33a_matriz_transicao")
print(pd.DataFrame(rows).pivot(index="fonte", columns="dimensao", values="codigo").to_string())
