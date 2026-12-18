# Pré-registro: o indicador contratual de rotatividade (presença nos contratos e cumprimento estimado)

Registrado em 21/11/2026, antes de procurar o indicador nos contratos de 2009–2011 e de 2019–2022 e antes de calcular a rotatividade trimestral.
Já conhecido: os 11 contratos de 2013–2015 têm o indicador 18, "Rotatividade (turnover) de profissionais nas equipes",
fórmula ((demissões ou substituições + admissões)/2) ÷ ativos, fonte CNES, trimestral, meta máxima de 15% (adendo 1 da frente A).
Também já conhecidos: os resultados mensais de saída (pré-registros 00 a 04 da pasta 09), que usam a mesma base.

## Parte R1: o indicador existe nas outras gerações de contrato?
- Corpus: os contratos de gestão iniciais de 2009–2011 (15) e de 2019–2022 (15) digitalizados, OCR completo (tesseract, por);
  mais os PDFs com camada de texto de qualquer ano (pdftotext). Termos: rotatividade, turnover, tumover, demiss, admiss.
- Codificação por contrato: indicador presente (sim/não/não verificável); fórmula; fonte; periodicidade; meta;
  se o indicador entra no cálculo da parte variável do repasse (sim/não/não diz). Página e trecho curto como evidência.
  Toda meta citada é conferida na imagem da página.
- Saída descritiva, por geração (2009–2011, 2013–2015, 2019–2022).

## Parte R2 e R3: rotatividade trimestral calculada no CNES (cumprimento estimado, não oficial)
- Universo: médicos e enfermeiros de ESF (mesmos CBO e regras da pasta 09; sem bolsistas), em unidades com ESF, por AP.
  Identidade: (CPF, categoria) dentro da AP, para que mudança de unidade dentro da AP não conte como demissão.
- Trimestre civil q: S0 = estoque no último mês do trimestre anterior; S1 = estoque no último mês de q.
  D = |S0 sem S1|; A = |S1 sem S0|; ROT = 100 × ((D + A)/2) / |S0|.
- Períodos: 2010T1–2015T4 e 2018T3–2023T2 (lacuna de mar/2016 a mai/2018 sem extratos).
- R2 (descritivo): proporção de AP-trimestres com ROT > 15%, por período e por AP; média e mediana de ROT.
- R3 (teste): MQO com EF de AP e de trimestre; regressores T0 (trimestre que contém o mês de evento) e T1 (trimestre seguinte),
  separados por período (trocas de 2011–2015 e de 2019–2022, lista base de comum.trocas()). EP por AP, WCR Webb 9.999.
  Critério C-R3: T0 das trocas de 2019–2022 positivo e p < 0,05 ⇒ "a troca eleva a rotatividade contratual no trimestre da troca".
  Relatar sempre T1, o coeficiente do período 2011–2015, a DMD (3,15 × EP) e a proporção de trimestres de troca com ROT > 15%.
- Limites reconhecidos: o contrato inclui técnicos, ACS e saúde bucal (equipe mínima), que ficam fora; licenças e entradas e saídas
  dentro do mesmo trimestre não são vistas; o valor oficial apurado pela SMS não está disponível, então isto é cumprimento estimado.
