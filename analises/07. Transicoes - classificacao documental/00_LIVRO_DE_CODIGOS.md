# Livro de códigos: classificação documental das transições de gestor
Registrado em 20/11/2026 22:10 (horário do computador), ANTES da leitura dos documentos e ANTES de cruzar a classificação com qualquer medida de permanência.

## Objetivo
Classificar as 25 trocas de gestor da ESF (tabela 3.1 da H1) com critérios observáveis nos documentos contratuais, independentes do resultado (permanência, corte de equipes). Isso evita a circularidade de chamar de "desorganizada" uma transição porque ela teve muitas saídas ou corte.

## Fontes
Os 314 PDFs da CTGOS/SMS-Rio (TCC/02. Documentos Claude/01. Contratos OS (PDFs)): contratos de gestão, termos aditivos, termos de resilição, rescisão e encerramento. Para a RioSaúde, o relatório de monitoramento da Controladoria (jun/2022), em 05. Trocas de gestor (Fase 3)/fontes. São lidas as primeiras páginas (preâmbulo, objeto, forma de seleção, vigência) e as últimas (data e assinaturas) de cada instrumento. Os documentos digitalizados passam por OCR em português.

## Variáveis (uma linha por troca)
V1 Término do contrato do gestor que sai
- regular: encerramento ao fim da vigência (prazo contratual esgotado, inclusive após aditivos de prorrogação), sem rescisão;
- antecipado: rescisão, resilição (unilateral ou consensual), distrato, intervenção ou desqualificação antes do fim da vigência então em curso;
- indeterminado: sem documento que permita decidir.

V2 Forma de seleção do gestor que entra
- convocação pública: seleção por convocação/chamamento público regular;
- emergencial: contratação emergencial, dispensa de convocação, ou instrumento que se declara emergencial;
- convênio com empresa pública: convênio direto com a RioSaúde;
- indeterminado.

V3 Vigência inicial do instrumento do gestor que entra, em meses (curta: 12 meses ou menos).

V4 Intervalo, em dias, entre o fim do instrumento que sai e o início do que entra (negativo = sobreposição), quando as duas datas constarem dos documentos.

V5 Previsão de absorção ou sucessão do pessoal do gestor anterior no instrumento que entra: sim / não encontrada nas páginas lidas.

Cada valor é registrado com a evidência: arquivo, página e trecho curto.

## Regra principal (pré-registrada)
Transição DESORGANIZADA = V1 antecipado OU V2 emergencial.
Transição ORGANIZADA = V1 regular E V2 convocação pública.
Convênio com empresa pública conta como organizado na regra principal, desde que V1 seja regular; se V1 for antecipado, a transição é desorganizada pela própria regra.

## Variantes (sensibilidade, definidas agora)
- S1: convênio com empresa pública também conta como desorganizado (V2 diferente de convocação pública).
- S2: acrescenta vigência curta (V3 de 12 meses ou menos) como critério de desorganização.
- S3: escore de 0 a 3 = V1 antecipado + V2 não competitiva (emergencial ou convênio) + V3 curta, usado de forma linear.
- Casos com V1 ou V2 indeterminado ficam fora da regra principal e entram numa variante que os trata como organizados e noutra que os trata como desorganizados.

## Teste (definido agora)
Modelo M2 da Fase 5 (EF de AP e ano, variação do estoque, transições com 30 ou mais vínculos, EP por AP, WCR Webb 9.999), com dois regressores: troca desorganizada e troca organizada. Hipótese: o efeito da troca desorganizada é mais negativo. Também se testa a diferença (interação) e se repete o teste sem as trocas de 2019 com corte (4.0, 5.1, 5.2), para ver se o resultado depende daquele episódio.

## Limitação declarada
O autor da codificação já conhecia os resultados agregados da Fase 5 e alguns fatos das trocas (por exemplo, os contratos emergenciais de 2019). A codificação usa só o texto dos documentos e registra a evidência de cada valor, para que possa ser auditada.
