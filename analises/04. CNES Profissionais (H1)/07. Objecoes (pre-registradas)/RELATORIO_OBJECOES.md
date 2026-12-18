# Relatório dos testes de objeções pré-registrados (itens 1, 2, 3 e 6) – 20/11/2026

Pré-registro: `00_PRE_REGISTRO.md`, gravado às 22:39 (md5 51383c56…), antes de rodar os testes. Scripts 31 a 34 em `01. Scripts`. Todos os resultados estão relatados; as análises fora do pré-registro estão marcadas como exploratórias.

## Quadro-resumo

| Teste | Critério pré-registrado | Resultado | Cumpriu? |
|---|---|---|---|
| 1b sem bolsa e estágio | efeito das trocas de 2019 com corte ≥ 11 p.p. em módulo | −23,27 (p 0,013) | Sim |
| 1c só enfermeiros | efeito das trocas de 2019 ≥ 11 p.p. em módulo | −22,34 (p 0,012) | Sim |
| 2b permanência ajustada | p < 0,05 e ≥ 75% do original | −8,27 (p 0,003), 101% | Sim |
| 3a fim de prazo: troca − renovação | ≤ −4 p.p. com p < 0,05 | −8,23 (p 0,030) | Sim |
| 3b o mesmo sem as trocas de 2019 com corte | (variante) | −4,32 (p 0,229) | Não significativo |
| 3c equilíbrio prévio | diferença de permanência < 3 p.p. em módulo e p ≥ 0,10 | −3,03 (p 0,59) | Não, por 0,03 p.p.; teste pouco informativo |
| 6a sem trocas perto da virada | p < 0,05 e ≥ 75% do original | −8,69 (p 0,007), 105% | Sim |
| 6b troca marcada também no ano seguinte | p < 0,05 e ≥ 75% do original | −3,18 (p 0,36) | Não |

## Teste 1. Mais Médicos
- Em dez/2018, os vínculos de bolsa eram 4,9% (4.0), 10,5% (5.1) e 10,0% (5.2) dos médicos dessas APs, e nenhum enfermeiro. Em 2019, a parcela subiu na 5.1 (27,3%) e na 5.2 (18,6%), o que indica entrada, e não saída, de bolsistas.
- Permanência de 2018 para 2019 nas APs 4.0, 5.1 e 5.2: médicos bolsistas 55,0% (n = 40), médicos não bolsistas 22,1%, enfermeiros 44,9%. Nas demais APs: 56,5%, 49,1% e 69,1%.
- Sem bolsa e estágio: trocas de 2019 com corte −23,27; demais trocas −5,79 (p 0,030). Só enfermeiros: −22,34 e −8,84 (p 0,022). Exploratório, só médicos sem bolsa: −25,66 e −5,66 (p 0,25).
- **Conclusão:** a saída do Mais Médicos não explica a crise de 2019. Os bolsistas eram poucos e foram os que mais ficaram. A queda é igual entre enfermeiros, que não eram do programa.

## Teste 2. Artefato de cadastro
- "Sai e volta" (fora da unidade em t+1 e de volta em t+2): 0,69% dos vínculos nos anos sem troca; efeito da troca −0,11 p.p. (p 0,77).
- Permanência ajustada (fica ou volta): −8,27 (p 0,003) contra −8,17 na permanência original (mesma amostra, até 2023→2024).
- **Conclusão:** a queda não é atraso de registro. Quem sai não volta.

## Teste 3. Seleção: desenho do fim de prazo contratual
- 11 trocas no fim do prazo, 8 renovações com o mesmo gestor e 12 outras trocas (regressor à parte).
- 3a: troca no fim do prazo −10,29 (p 0,020); renovação −2,06 (p 0,33); outras trocas −6,35 (p 0,022). **Diferença −8,23 (p 0,030).**
- 3b: sem as trocas de 2019 com corte, a diferença cai para −4,32 (p 0,23). Com 8 trocas contra 8 renovações, o teste perde precisão; o sinal e a ordem de grandeza se mantêm.
- 3c: com efeitos fixos de ano, a diferença prévia de permanência é −3,03 (p 0,59); de estoque, +68 (p 0,07); de ICSAP, +9,9 (p 0,41). As renovações são todas de 2014–2015 e as trocas no fim do prazo, quase todas de 2019–2021. Com efeitos de ano, a comparação depende de muito poucos casos (o estoque de +68 mostra a instabilidade). O teste é pouco informativo.
- **Exploratório:** desvio da permanência no ano anterior ao evento em relação à média das outras APs no mesmo ano: renovações −0,4; trocas −2,6. As trocas de 2020 nas APs 4.0, 5.1 e 5.2 têm como ano anterior outro ano de troca (2019). Sem elas, as trocas estavam +2,8 acima da média antes do evento. Não há sinal de que as APs que trocaram já viessem perdendo profissionais.
- **Conclusão:** quando o contrato chega ao fim do prazo, trocar de gestor custa mais que renovar (−8,2 p.p.). A data de fim do prazo é fixada na assinatura, então esse desenho responde à objeção de que a troca seria sintoma da crise. Sem a crise de 2019, a diferença continua negativa (−4,3), mas não é significativa.

## Teste 6. Trocas perto da virada do ano
- 10 trocas a até 60 dias de 31/12 (1.0/2013, 1.0/2019, 2.1/2020, 2.2/2011, 2.2/2015, 2.2/2021, 3.1/2020, 4.0/2011, 5.1/2020, 5.2/2020).
- 6a: sem essas transições, −8,69 (p 0,007; 15 trocas).
- 6b: marcando a troca também na transição seguinte, −3,18 (p 0,36). Não cumpre o critério.
- **Exploratório:** nessas dez trocas, o desvio em relação ao esperado é −4,1 na transição atribuída e +4,7 na seguinte (+7,4 quando a seguinte não é outra troca). A queda está na transição em que a troca foi datada, e o ano seguinte é de recuperação, como no event study da Fase 5. Marcar o ano seguinte como troca soma anos de recuperação ao grupo tratado e dilui o efeito.
- **Conclusão:** a datação das trocas está correta. O 6b, como especificado, não era um bom teste da objeção. Isso deve ser declarado como falha do critério, não omitido.

## O que muda na tese
1. **Mantida:** a troca reduz a permanência (−8 p.p.), sem artefato de cadastro e sem erro de datação.
2. **Mantida e reforçada:** o episódio de 2019 (−22 p.p.) não é o Mais Médicos.
3. **Nuance necessária:** o desenho mais limpo contra a seleção (fim de prazo) confirma o efeito, mas, sem a crise de 2019, a diferença em relação à renovação (−4,3) perde significância. A evidência para trocas "tranquilas" é consistente na direção e na ordem de grandeza (−4 a −7 p.p. em B4, na classificação documental e aqui), mas cada teste isolado é impreciso. A redação recomendada: "toda troca está associada a perda de permanência, com estimativas de 4 a 8 p.p. em trocas comuns, e a crise de 2019 multiplicou esse custo".
