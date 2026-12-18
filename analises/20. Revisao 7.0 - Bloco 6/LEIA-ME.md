# Revisão 7.0, Bloco 6: reanálises pedidas na banca (16/12/2026)

Resposta aos comentários #11, #13, #21, #24, #26 e #27 do Prof. Leon. As análises foram feitas depois da banca, com os resultados principais já conhecidos. Por isso não são confirmatórias: são verificações de robustez e descritivas. Os scripts gravam só agregados. Os microdados (CPF mascarado do DATASUS) não saem desta pasta nem dos caches em ~/work.

| Script | Comentário | O que faz | Resultado |
|---|---|---|---|
| r11_ausencias.py e r11_estima.py | #11 | Mede o tempo de ausência de quem sai e volta à mesma unidade e reestima o modelo (2) contando como permanência as ausências de até 3 e de até 6 meses | y1 reproduzido exatamente (diferença máxima 0). Nas trocas, só 1,3% das saídas voltam em 2–3 meses (2,5% nos meses longe de trocas), e 93,5% não voltam até out./2026. J: 4,87 → 4,89 (p = 0,0025) e 4,90 (p = 0,0021) |
| r13.py (rodado com os painéis agregados) | #13 | Acrescenta ao modelo (2) a % de equipes desativadas (z5) e a variação líquida de equipes entre t−1 e t+1 | J de 4,88 a 5,13 (p ≤ 0,003). Nos meses J, z5 é 0,05% contra 0,31% nos demais |
| r21_placebo.py | #21 | Composição do placebo y4, de jul./2019 a jun./2022 | 80% em hospitais, 11% em pronto atendimento e pronto-socorro; 51% estatutários, 14% temporários, cerca de 25% intermediados (contra 86% na ESF) |
| r24_R1_datacao.py | #24 | Reproduz o R1 (14/06) e o refaz com o empregador do mês anterior à data da troca | Original reproduzido (+13,5 / +5,6 / +7,9 [2,9; 14,3]). Corrigido: 12 unidades mantidas em 9 trocas (159 profissionais), +13,2 / +2,4 / +10,7 [5,2; 16,5]. Na AP 5.1, sob o IPCEP (jul.–nov./2019), o empregador registrado era o IPCEP; a RioSaúde só aparece em dez./2019, mês da passagem |
| r26_resilicao_33.py | #26 | Resilição da AP 3.3 (mês 0 = mar./2020): série, posição entre as janelas sem evento, coeficiente próprio e mudança de empregador | y1 em mar./2020 de 35,3%; excesso de 0 a +2 de 11,1 p.p., maior que todas as 153 janelas sem evento (máximo 8,9). Coeficiente próprio de 9,4 (WCR p = 0,34, com uma só AP tratada). Em k+3: A = 21%, B = 33%, D = 30% |
| (leitura de 18/01 08 e 09) | #27 | Identificação na RAIS | Município 330455, CBO 225142 e 223565, natureza jurídica 3999 e 3069; cobertura de cerca de 67% do CNES em 2022 |

Resultados em "02. Resultados" (R11_*, R13_*, R21_*, R24_*, R26_*).
