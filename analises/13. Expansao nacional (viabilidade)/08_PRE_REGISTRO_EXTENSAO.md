# Pré-registro: extensão da janela nacional (2022-11 em diante)

Data: 22/11/2026 (UTC). Registrado antes de baixar qualquer mês novo.

## Dados
- **Fonte e recorte:** os mesmos de 05_baixar_carga_esf.py, ou seja, tbCargaHorariaSus com as CBOs 225142 e 223565, a partir de 2022-11, em ordem.
- **Fim da janela estendida:** o último mês de uma sequência sem lacunas, contada a partir de 2019-03, que estiver baixado no momento em que a análise for rodada.
- **Condição para rodar:** a análise só roda se a janela chegar pelo menos a 2023-12. Abaixo disso, a extensão é relatada como "não concluída".
- **Definições sem mudança:** painel, eventos (07_painel_nacional.py), empregador, blocos, exclusões e modelo são os da bateria 03, com o desvio 03a.

## Natureza jurídica das raízes novas
As raízes que aparecerem como A ou B em eventos novos são classificadas pelo mesmo procedimento do 06 (BrasilAPI no CNPJ da matriz, mesmos grupos). Raízes não classificadas ficam como "ND" e saem do N1.

## Testes
- **E1:** J da bateria (T→T, P→T, T→P) na janela estendida.
  - Critério: J > 0 com p < 0,05 em cada tipo.
- **E2, N1 replicado (T→T SFL→SFL):** J > 0 com p < 0,05.
  - Também relatado: J só com eventos cujo m0 é posterior a 2022-10 (amostra nova, fora da janela original), se houver 5 ou mais blocos.
- **E3:** diferença entre SFL→SFL e os demais pares T→T, como no N2. Relatada sem critério.

## Interpretação
- E1 e E2 confirmam ou não a validade externa no tempo.
- O resultado original de N1 (não cumprido) continua registrado como foi, seja qual for o resultado de E2.
