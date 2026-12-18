# Pré-registro: custo financeiro das trocas de gestor (frentes A e B)

Registrado em 21/11/2026, antes de qualquer estimação ou busca de resultado.
Antes deste registro só foram vistas: a estrutura dos arquivos (colunas de despesa_contratos_aps_2012_2025.csv e equipes_esf_ap_mes.csv)
e a tela de login do Contas Transparentes. Nenhum dado de despesa foi cruzado com trocas.
Todo resultado será relatado, cumprindo ou não o critério. O que não estiver aqui será rotulado como exploratório.

## Frente A: o que os contratos dizem sobre o custo das rescisões

Pergunta: quem arca com as verbas rescisórias quando um contrato termina ou é resilido, e esse custo está previsto em orçamento?

- Corpus: os 314 PDFs de 02. Documentos Claude/01. Contratos OS (PDFs).
  - PDFs com camada de texto: texto completo (pdftotext).
  - PDFs digitalizados: as 62 extrações já feitas por OCR (classificação documental) e OCR completo (tesseract, por) de todos os termos de
    resilição, rescisão e encerramento e de todos os contratos de gestão iniciais que não tiverem texto (os aditivos digitalizados ficam fora,
    por custo; isso será declarado).
- Termos buscados (sem acento e sem caixa): rescis, verbas rescis, rescisori, provis, provisionamento, desmobiliz, passivo trabalh,
  encargos trabalh, aviso previo, fgts, multa, sucess, absorc, aproveitamento de pessoal, transicao.
- Codificação, por contrato de gestão ou convênio (uma linha por contrato), com a página e um trecho curto de cada evidência:
  - Q1 Responsabilidade: o contrato atribui as obrigações trabalhistas e rescisórias à OS, ao município, a ambos, ou não diz;
  - Q2 Previsão orçamentária: há rubrica, linha de custeio ou percentual de provisão para rescisões/encargos no plano de trabalho ou cronograma (sim/não/não verificável);
  - Q3 Desmobilização: o termo de resilição ou encerramento prevê pagamento ou repasse do município para rescisões ou desmobilização, com valor (sim, com valor / sim, sem valor / não / sem termo).
- Saída: tabela descritiva, sem inferência estatística. Ambiguidades ficam marcadas, não resolvidas por suposição.

## Frente B: a despesa sobe nos anos de troca?

Fonte: painel Contas Transparentes (aba FINANCEIRO OSINFO, SMS), mesma API e mesmos contratos de despesa_aps_serie_completa.md.

### B0 Verificação de estrutura (permitida antes dos testes)
- Verificar se a API/painel discrimina a despesa por natureza ou rubrica (pessoal, encargos, rescisões/verbas rescisórias, serviços etc.)
  e por unidade. Essa verificação define se B1 roda.

### B1 Despesa com rescisões (só se B0 encontrar a rubrica)
- Desfecho: despesa anual com rescisões/verbas rescisórias por AP, em R$ de 2025 (IPCA, mesmos fatores da série), dividida pela média anual
  de equipes de Saúde da Família da AP (definição harmonizada da A2). Somam-se todos os contratos de APS da AP no ano, inclusive os do gestor que sai.
- Modelo: efeitos fixos de AP e de ano; regressores troca (ano de início do novo gestor, lista base) e renovação (conjunto da B4:
  2.1/2014, 3.1/2014, 3.3/2014, 5.3/2014, 3.2/2015, 4.0/2015, 5.1/2015, 5.2/2015). EP por AP, p-valor por wild cluster bootstrap restrito, Webb, 9.999.
- Critério: troca positiva e p < 0,05 ⇒ "a troca gera custo rescisório adicional". Relatar renovação e a diferença troca − renovação.
- Magnitude: coeficiente × média de equipes nas APs-ano com troca, em R$ milhões de 2025 por troca.

### B2 Despesa total por equipe (roda sempre)
- Desfecho: despesa anual dos contratos de APS da AP em unidades de APS (excluídas UPA, CAPS, policlínicas, hospitais, CER e centros
  de especialidades, como na série do texto), em R$ mil de 2025, dividida pela média anual de equipes harmonizadas da A2.
- Atribuição a AP: o AP do contrato (meta.py). Convênio RioSaúde 013/2020 (APs 2.1 e 5.1): por unidade, se B0 mostrar que a API filtra unidades;
  se não, rateio proporcional às equipes de 2.1 e 5.1 em 2020, com sensibilidade que exclui 2.1/2020 e 5.1/2020. O 002/2021 Pessoal
  (coordenadorias) e o 023/2020 (hospitais) ficam fora.
- Amostra: 10 APs, 2012–2025 (trocas de 2011 ficam fora por falta de despesa).
- Modelo e inferência: os mesmos de B1, com troca e renovação.
- Critério: troca positiva e p < 0,05 ⇒ "o ano de troca custa mais por equipe". Relatar renovação, troca − renovação e, como descritivo,
  um event study com k = −1, 0, +1.
- Sensibilidade registrada: sem as trocas de 2019 com corte (4.0, 5.1, 5.2), porque o corte de equipes mexe no denominador.

## Limites reconhecidos antes de rodar
- A despesa do painel é por mês de referência informado pela OS; rescisões pagas fora do ano da troca caem em outro ano.
- Com 10 APs e cerca de 20 trocas no período com despesa, o poder é limitado; a diferença mínima detectável será relatada.
