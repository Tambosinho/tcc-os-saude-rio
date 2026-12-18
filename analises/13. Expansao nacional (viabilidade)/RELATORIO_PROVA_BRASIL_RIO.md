# Verificação, afirmação por afirmação, da comparação Brasil × Rio (22/11/2026)

## Arquivos
- **Scripts:** 11_event_study.py (figura), 12_verificacao.py (robustez), 13_figura_event_study.py e 14_destino_dif.py.
- **Resultados:** `03. Resultados/ES_*.csv` e `V_*.csv`.
- **Figura:** `06. Figuras/Figura N-1 - efeito mes a mes Rio e Brasil` (.png 300 dpi e .pdf).
- **Status dos testes:** as verificações V_* NÃO foram pré-registradas. São testes de robustez feitos depois da bateria e estão declarados como tal.

## Nota sobre o número do Rio na figura
- **Especificação registrada (T0, janelas exclusivas):** +4,02 (IC 95% de 1,44 a 6,60; 10 APs).
- **Figura (um indicador por mês relativo, k = −12 a +12):** +4,89 (IC de 2,86 a 6,92). Nas APs com duas trocas a menos de 12 meses, o mesmo mês conta para os dois eventos.
- As duas especificações são válidas. No texto, usar a registrada e explicar a da figura em nota.

## Tabela de prova

| Afirmação | Evidência | Veredito |
|---|---|---|
| 1. No Brasil, a troca entre terceiros aumenta a saída nos meses 0 a +2 | J = +5,20 (IC de 2,48 a 7,91; p < 0,001; 5.287 clusters). Permutação: p = 0,001 (média dos falsos −0,12; percentil 95 = 2,08). Excluindo um município tratado por vez (42 rodadas): J entre 4,44 e 6,04, todas com p < 0,005. Sem peso: +4,30 (p 0,004) | **Conclusivo** |
| 2. O efeito é da mesma ordem do Rio | Brasil − Rio (T0) = +1,18 (EP 1,80; p 0,51); IC da diferença de −2,3 a +4,7. Contra a especificação da figura: +0,30 (p 0,86). O método nacional aplicado ao próprio Rio (detecção automática, 49 unidades, 10 blocos): +6,45 (p < 0,001) | **Compatível**: não há diferença detectável. Não prova igualdade, porque o intervalo admite até 4,7 p.p. a mais no Brasil |
| 3. A saída "praticamente dobra" | Base dos controles: 5,12%/mês. Ponto: +5,20 (×2,0). Limite inferior: +2,48 (×1,5) | **Conclusivo** que aumenta pelo menos 50%; "dobra" é só a estimativa pontual |
| 4. Não há antecipação na troca entre terceiros | P3 = +1,72 (IC de −0,94 a +4,38; p 0,20). No event study, k−2 = +3,0 (p 0,10). Sem peso, P3 = −0,23 | **Não detectada, mas não descartada**: o intervalo admite antecipação moderada |
| 5. O choque se concentra no mês 0 | Brasil: k0 = +11,5 (IC de 2,6 a 20,4); k+1 = +3,3 (ns); k+2 = +1,0 (ns). Rio: k0 = +8,1 e k+1 = +4,1 (ambos significativos) | **Conclusivo** para o mês 0. No Rio o efeito se espalha pelos meses 0 e +1 |
| 6. Também acontece quando o município terceiriza ou reestatiza | P→T: +6,56 (IC de 4,36 a 8,76). T→P: +7,92 (IC de 6,48 a 9,37). Permutação p = 0,001 nos dois | **Conclusivo** para o aumento de saída. Ressalvas: P3 significativo nos dois tipos (+1,4 em P→T; −1,8 em T→P), e parte das passagens pode ser mudança de preenchimento do CNPJ |
| 7. "O custo vem da mudança de empregador em geral" | Critério registrado: T1 nos três tipos, cumprido | **Conclusivo** como critério registrado. A causalidade fina (empregador ou entidade) segue em hipótese |
| 8. Permanência anual: na troca entre terceiros "não se repete" | −4,6 (IC de −11,5 a +2,4; p 0,20). P→T: −15,1 e T→P: −15,5 (p < 0,001). Rio: −8,2 | **Inconclusivo** para a troca entre terceiros. O intervalo inclui tanto zero quanto o valor do Rio. "Não se repete" era formulação forte demais |
| 9. A maioria de quem sai deixa a ESF do município (56% na troca entre terceiros) | Teste direto (saída para fora do município menos saída para outra unidade do município): T→T +0,64 (p 0,71); P→T +1,72 (p 0,08); T→P +4,80 (p < 0,001) | **NÃO provado na troca entre terceiros**: os 56% são razão de pontos, sem diferença significativa. **Provado só na devolução ao município** (T→P) |
| 10. Comparação de destino com o Rio (~80%) | No Rio, os ~80% vieram do teste anual C2, com outra definição (saída da ESF do Rio, incluindo serviços fora da ESF) | **Não comparável diretamente**; retirar a comparação numérica |
| 11. Veteranos na troca entre terceiros | +3,18 (p 0,14); diferença veteranos − novatos de −1,62 (p 0,58) | **Inconclusivo** |
| 12. Sem vacância médica na troca entre terceiros | Unidade sem médico: −0,46 (IC de −2,2 a +1,3) | **Conclusivo** que não há aumento acima de cerca de 1,3 p.p. Mas o Rio mediu horas médicas (−5,6%), outra medida: a comparação é imperfeita |
| 13. Quem fica é recontratado | T→T: y3 +19,8 | **Fraco como prova**: em parte decorre da própria definição do evento (mudança do empregador principal) |
| 14. Mais absorção, menos saída | Spearman entre blocos: −0,67 (T→T, 50 blocos), −0,50 e −0,23 | **Descritivo**: correlação, sujeita a seleção. É hipótese a favor da cláusula de sucessão, não prova |
| 15. O efeito é maior em blocos de 3–4 unidades | 3–4: +11,9; 5 ou mais: +3,2. A diferença não foi testada | **Não afirmar** sem teste |

## O que se pode afirmar no texto
- **Com segurança:**
  - a troca de empregador das equipes de ESF aumenta a saída de médicos e enfermeiros da unidade nos três primeiros meses, no Brasil como no Rio (2019–2022), com efeito de magnitude compatível com o carioca;
  - isso vale também quando o município terceiriza ou reestatiza;
  - não é artefato de datas (permutação) nem de um município específico.
- **Com ressalva:**
  - a ausência de antecipação: não detectada, mas não descartada;
  - a concentração no mês 0.
- **Não afirmar:**
  - que a maioria deixa a ESF do município na troca entre terceiros;
  - que a perda anual "não se repete";
  - comparações numéricas de destino com o Rio;
  - que absorção reduz a saída (afirmar só como associação).
