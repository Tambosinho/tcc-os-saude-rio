"""3.2: consolidacao com conferencias manuais (registradas aqui) e inclusao de 2.1/2021 e 3.1/2021 (camada de texto do PDF, pdftotext)."""
import pandas as pd, os
O = os.path.expanduser("~/mnt/TCC/03. Dados/19. Revisao 5.0 - Fase 3/02. Resultados")
R = pd.read_csv(f"{O}/F3_32_itens_por_contrato_bruto.csv", encoding="utf-8-sig")
C = R[R.item != "I6_termo_menciona_info"].pivot(index="contrato", columns="item", values="achado")
C = C.map(lambda x: "sim" if str(x).startswith("sim") else "nao localizado")
# I1: falsos positivos (tabelas de indicadores com 'salvaguardas') em 2.2 e 5.3; 5.1/2021 so na proposta da OS (p. 379)
C.loc["AP2.2__Contrato-de-Gestao-003_2021", "I1_guarda_OS"] = "nao localizado"
C.loc["AP5.3__Contrato-de-Gestao-004_2021-1", "I1_guarda_OS"] = "nao localizado"
C.loc["AP5.1__00-CG-009-2021-CAP5.1-ASSINADO-Copia_compressed", "I1_guarda_OS"] = "so na proposta da OS (p. 379: guarda pela unidade de saude)"
for c, p in [("AP2.1__0-CG-02.2021-GNOSIS-ASSINADO", 42), ("AP3.1__Contrato-de-Gestao-no-01_2021", 43)]:
    C.loc[c] = {"I1_guarda_OS": "nao verificado", "I2_prontuario_da_unidade": "nao verificado", "I3_PEP_contratado_pela_OS": f"sim (p. {p})",
                "I4_dados_do_municipio": f"sim (p. {p})", "I5_backup_migracao": f"sim (p. {p})", "I5b_entrega_ao_fim": "nao verificado"}
# Adicao (desvio declarado, achado durante o item 3.6): termos aditivos LGPD de 2025, Clausula Vigesima Quarta (OCR da p. 5, conferida em 11 de 11 TAs)
C["I7_devolucao_SMS_TA_LGPD_2025"] = "nao se aplica"
C["ano"] = [int(x) if x == x else 2021 for x in C.index.str.extract(r"(20\d\d)", expand=False)]
C["vigente"] = (C.ano >= 2021) & ~C.index.str.contains("EMERG")
C.loc[C.vigente, "I7_devolucao_SMS_TA_LGPD_2025"] = "sim: devolver a SMS os dados do prontuario em ate 10 dias apos o termino; depois eliminar copias"
C = C.sort_values(["vigente", "ano"], ascending=[False, True]); C.to_csv(f"{O}/F3_32_itens_por_contrato.csv", encoding="utf-8-sig")
print(C.to_string())
