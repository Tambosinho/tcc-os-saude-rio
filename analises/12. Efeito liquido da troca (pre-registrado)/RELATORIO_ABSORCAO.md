# Previsão de absorção das equipes nos contratos de entrada

Pré-registro: `02_PRE_REGISTRO_ABSORCAO.md` (02:37 UTC de 22/11/2026, md5 d240e78d…).

## Parte 1: busca no texto completo
- **Corpus:**
  - instrumentos de entrada de todas as trocas com OS privada entrando, com texto completo em OCR (2009–2011 e 2019–2022 integrais; 2013–2015 páginas 1–20 e 21+);
  - camada de texto do 002/2021 (2.1) e do 001/2021 (3.1);
  - os 16 termos de resilição, rescisão e encerramento.
- **Ocorrências encontradas e por que não contam como absorção:**
  - "Cooperar com o grupo de transição": obrigação genérica da OS que sai, presente desde 2013. Não trata do pessoal.
  - Planos de trabalho para desmobilização (encerramentos de 2014 e rescisões de 2010): inventário e transferência de bens e atividades. Não preveem contratação dos profissionais pela OS que entra.
  - "Manter os profissionais cadastrados no SCNES": trata do cadastro do NASF, não de transição.
- **Única ocorrência de absorção:** 009/2021 (Gnosis, AP 5.1), p. 822, conferida na imagem. No manual de RH anexo à proposta da OS:
  - o item "Rescisão de colaboradores sub-rogados" diz que, para quem pertencia a outras OS, todos os direitos serão mantidos, contando o passivo trabalhista desde a admissão na OS anterior;
  - nas p. 824–825, cita a sucessão de empregadores (CLT, art. 448).
  - **Codificação: ABS-2.** É uma política da OS que pressupõe a sub-rogação. Não é uma obrigação imposta pela SMS.
- **Demais instrumentos de entrada de OS privada em 2019–2022 (15): ABS-0.**
  - Ressalva: o 02/2021 (3.1, Alemão) é um PDF comprimido com pouco texto e não é verificável.
  - O OCR de 2019–2022 foi feito a 130 dpi, o que pode ter perdido trechos.

## Parte 2: teste (NÃO roda, por falta de contraste)
- Uma troca com previsão contra 15 sem. O registro exigia ao menos 3 em cada grupo.
- **Resultado descritivo:** nenhum contrato de gestão da APS do Rio obriga ou prioriza a contratação das equipes da OS anterior. A absorção, quando ocorre, depende da política da OS que entra (Gnosis 2021) ou de ação da SMS fora do contrato (RioSaúde em 2020).

## Exploratório (fora do registro): excesso de saída por troca
Saída média nos meses 0 a +2, menos a média da AP fora das janelas, em p.p./mês (`AB_excesso_por_troca_exploratorio.csv`).
- **Amplitude:** de −1,2 (3.3/2021, 5.2/2021) e −1,0 (1.0/2022) até +12,3 (5.1/2019); mediana de cerca de +6,7.
- **5.1/2021 (Gnosis, com política de sub-rogação):** +3,1, abaixo da mediana. É um caso só, não serve como teste.
- **y3 (mudança do tipo de vínculo de quem fica):** fica perto de zero na maioria das trocas e alto em 5.3/2020 (31,9%), 3.3/2021 (26,0%), 2.1/2021 (25,4%) e 3.1/2021 (18,8%). Isso indica reenquadramento contratual de quem permaneceu, não necessariamente mais ou menos saída: 3.3/2021 tem excesso −1,2, mas 5.3/2020 tem +10,8.
- **Leitura:** mesmo sem cláusula, o custo varia muito entre trocas. Em três delas (3.3/2021, 5.2/2021, 1.0/2022), a saída não superou a média da AP, o que mostra que uma transição sem perda de equipe é possível. A cláusula serviria para tornar regra o que hoje depende de cada OS. Esse é um exercício descritivo, sem teste.
