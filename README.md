# Trocas de entidade gestora e permanência de médicos e enfermeiros na Estratégia Saúde da Família do Município do Rio de Janeiro

Scripts, protocolos de análise e relatórios do Trabalho de Conclusão de Curso de **João Pedro Tambosi** (Graduação em Administração, FGV EBAPE, aprovado em 9 de dezembro de 2026), orientado pelo Prof. Dr. Flavio Carneiro Guedes Alcoforado.

O trabalho mede o que acontece com os médicos e enfermeiros das equipes de Saúde da Família quando a Secretaria Municipal de Saúde do Rio de Janeiro substitui a Organização Social (OS) que gere uma área de planejamento, comparando as trocas de entidade com as prorrogações contemporâneas dos mesmos contratos.

Este repositório existe para que as análises do texto possam ser **auditadas e replicadas**. Ele contém o código e a documentação; **não contém dados**.

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| `analises/` | Uma subpasta por frente de análise, com o mesmo nome e numeração usados no projeto (por exemplo, `09. CNES-PF mensal (trocas)`). Em cada uma: os scripts (`01. Scripts/`), os protocolos escritos antes da execução (`00_PRE_REGISTRO_*.md`, `00_PROTOCOLO_*.md`), os adendos e desvios declarados (`*_ADENDO_*.md`, `*_DESVIO_*.md`) e os relatórios com os resultados agregados (`RELATORIO_*.md`). |
| `figuras_do_texto/` | Scripts que geram as figuras da versão final do texto. |

Os protocolos listados no Apêndice C do TCC estão nas subpastas de `analises/`, com o mesmo nome. As revisões posteriores à defesa estão em `analises/20. Revisao 7.0 - Bloco 6/` e `analises/21. Revisao 7.0 - Bloco 5/` e são declaradas no texto como análises feitas depois da banca.

## Dados

Todas as bases são públicas e podem ser obtidas nas fontes originais:

- **CNES** (profissionais, equipes e carga horária), DATASUS: arquivos de disseminação no FTP do DATASUS e tabelas do CNES.
- **SIH/SUS** e **SINASC**, DATASUS (internações por condições sensíveis à atenção primária e pré-natal).
- **RAIS** (microdados públicos por vínculo), Ministério do Trabalho e Emprego (PDET).
- **OSINFO / Contas Transparentes**, painel de prestação de contas das OS da Prefeitura do Rio de Janeiro.
- **Contratos de gestão, termos aditivos e relatórios da CGM**, publicados pela Prefeitura do Rio de Janeiro e no Diário Oficial do Município.

Os microdados **não foram incluídos** porque contêm identificadores de profissionais (nome, CNS e CPF mascarado). Os scripts usam esses identificadores apenas para ligar registros da mesma pessoa ao longo do tempo; tudo o que é gravado fora da pasta de trabalho são agregados.

## Como executar

- Python 3.10 ou superior com `pandas`, `numpy`, `scipy`, `matplotlib`, `pyreaddbc`, `dbfread` e `shapely`. Os scripts de leitura de contratos usam também `pdftoppm`/`pdftotext` (Poppler) e `tesseract`.
- Os scripts assumem a estrutura de pastas do projeto original, com a raiz em `$HOME/mnt/TCC` e as análises em `03. Dados/<subpasta>`. Para replicar, recrie essa estrutura (ou ajuste as constantes de caminho no início de cada script) e baixe os dados das fontes acima.
- Dentro de cada subpasta, os scripts são numerados na ordem de execução. Os módulos sem número (`comum.py`, `est_fase5.py`, `f1_comum.py`, `est_mensal.py`, `fe_nac.py`) concentram funções compartilhadas, como a estimação com efeitos fixos e a inferência por *wild cluster bootstrap* restrito com pesos de Webb.
- Onde há sorteio (bootstrap e permutação), a semente está fixada no próprio script.

## Uso de inteligência artificial

A pergunta de pesquisa, as hipóteses, o desenho dos testes, a escolha das fontes e a interpretação dos resultados são do autor. O Claude (Anthropic) foi usado como apoio na escrita e na depuração do código, na leitura dos contratos digitalizados e na revisão da redação. Os números do texto foram conferidos com os arquivos de resultado produzidos por estes scripts.

## Licença

- Código (`*.py`, `*.sh`): licença MIT, ver `LICENSE`.
- Protocolos, relatórios e demais textos (`*.md`): Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), ver `LICENSE-DOCS.md`.

## Como citar

TAMBOSI, João Pedro. **Trocas de entidade gestora e permanência de médicos e enfermeiros na Estratégia Saúde da Família do Município do Rio de Janeiro**: scripts e protocolos de análise. Rio de Janeiro: FGV EBAPE, 2026. Repositório de código.
