# Testes por natureza jurídica do empregador (N1 a N4) e verificação de artefato

- **Pré-registro:** `06_PRE_REGISTRO_NATUREZA_EMPREGADOR.md` (12:40 UTC, md5 14d8cb7b…).
- **Scripts:** `20_testes_natureza.py` e `21_retorno_rapido.py`.
- **Resultados:** `NJ_N1..N4.csv`, `V_retorno_rapido.csv` e `V_absorcao_por_par.csv`.
- **Grupos:** SFL = sem fins lucrativos (aproximação de OS), EMP = empresa, COOP = cooperativa, PUB = ente público.
- **Unidade de medida:** efeito na saída da unidade nos meses 0 a +2, em p.p./mês. Base dos controles: 5,1%.

## N1, principal: troca entre terceiros SFL → SFL ("OS → OS"): CRITÉRIO NÃO CUMPRIDO
- **Amostra:** 147 unidades, 25 blocos e 21 municípios.
- **Efeito:** J = +3,17 (EP 2,18; p 0,145; IC de −1,10 a 7,44). P3 = +0,27 (p 0,86).
- **Leitura:**
  - o efeito é positivo, mas não significativo;
  - o intervalo inclui o valor do Rio (+4,0), então é compatível com ele, mas sozinho não prova o efeito.

## N2: troca entre terceiros, SFL → SFL contra os demais pares
- **Demais pares** (33 blocos e 88 unidades, com empresas, cooperativas e entes públicos): **J = +8,55 (p < 0,001)**.
- **Diferença SFL → SFL − demais:** **−5,12 (p 0,033)**.
- **Leitura:** o efeito nacional da troca entre terceiros (+5,2) é puxado pelas trocas que envolvem empresas, cooperativas e entes públicos. Entre entidades sem fins lucrativos, ele é menor.

## N3: município → terceiro, por natureza de quem entra
| Entra | Unidades / blocos / municípios | J | P3 |
|---|---|---|---|
| SFL | 412 / 104 / 91 | **+6,11 (p 0,004)** | +2,38 (p 0,001) |
| EMP | 161 / 38 / 33 | **+4,39 (p < 0,001)** | +0,27 (ns) |
| COOP | 73 / 22 / 21 | **+9,61 (p < 0,001)** | +0,47 (ns) |
| PUB | 385 / 142 / 106 | **+7,74 (p < 0,001)** | +0,96 (p 0,10) |

Diferenças contra PUB: SFL −1,6 (ns); EMP −3,4 (p 0,01); COOP +1,9 (ns).

## N4: terceiro → município, por natureza de quem sai
| Sai | Unidades / blocos / municípios | J |
|---|---|---|
| SFL | 81 / 19 / 18 | **+7,51 (p 0,002)** |
| EMP | 35 / 14 / 14 | **+6,99 (p < 0,001)** |
| COOP | 45 / 11 / 9 | **+9,29 (p < 0,001)** |
| PUB | 376 / 157 / 100 | **+7,98 (p < 0,001)** |

## Verificação de artefato (NÃO registrada): a saída é só recadastramento?
- **Teste:** se a "saída" fosse um efeito de recadastramento, quem sai voltaria à mesma unidade em 1 a 3 meses.
- **Resultado:** a parte do efeito que volta à mesma unidade em até 3 meses fica entre 0% e 13% em todos os grupos. Quase toda a saída adicional é de pessoas que não voltam à unidade.
- **Exemplos:**
  - SFL → SFL: 0%;
  - demais pares entre terceiros: 10%;
  - município → PUB: −2%.
- **Conclusão:** a saída não é um artefato de recadastramento. Isso vale inclusive nas passagens entre o município e um ente público, que, portanto, também envolvem troca real de pessoal (provável mudança da forma de contratação dentro do setor público).
- **Ressalva:** essa verificação exige t+3, então exclui as células finais da série, e os coeficientes não são idênticos aos da bateria.

## Descritivo (NÃO registrado): absorção por tipo de par
- Nos blocos SFL → SFL, a recontratação de quem fica nos meses 0 a +2 foi maior: mediana de 17%, contra 6% nos demais pares (22 contra 28 blocos).
- É coerente com o efeito menor nas trocas entre entidades sem fins lucrativos, mas é só uma descrição.

## Implicações para a tese
1. **No Brasil, a evidência de que a troca "OS → OS" (entre entidades sem fins lucrativos) aumenta a saída é fraca:** +3,2 sem significância.
   - A evidência forte de troca entre OS continua sendo a do Rio, onde as trocas são documentadas e os contratos, grandes.
2. **A mudança de empregador custa profissionais em todos os outros arranjos:** passagem do município a OS, empresa ou cooperativa, devolução ao município e trocas envolvendo empresas ou cooperativas (+4 a +10 p.p./mês).
3. **As trocas entre entidades sem fins lucrativos absorvem mais quem fica e perdem menos.** Isso é coerente com a recomendação de regra de sucessão, mas só como descrição.
4. **O texto deve ajustar a frase:** de "a troca de OS custa profissionais no Brasil" para "a mudança de empregador das equipes custa profissionais no Brasil; na troca entre entidades sem fins lucrativos o efeito é menor e não significativo, e no Rio é significativo".
