# Protocolo exploratório: trocas sem perda e o papel do gerente (frente 1, R-1 e H-c)

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo.

**Natureza:** exploratória. Serve para decidir se a frente merece enfoque. Os resultados são descritivos e associativos.

## Já conhecido antes do registro
- O perfil das 20 trocas de 2019-2022 (pasta 12, PF_perfil_20_trocas.csv): excesso por troca e características F1 a F7 e V1 a V4.
- O desvio-padrão de 15,5 pp na perda entre bairros de uma mesma troca.
- Nenhuma medida por unidade e nenhuma medida sobre gerentes foram calculadas.

## Dados
- **Microdados:** CNES-PF mensal do Rio (pasta 09), de jun/2018 a jun/2023.
- **Unidades:** as que têm ESF e AP_fixa (cnes_ap_ano), com o mapa de recadastramento.
- **Trocas:** as 20 de PF_perfil_20_trocas.csv, com AP e m0.

## Medidas por unidade
- **Profissionais:** médicos e enfermeiros da ESF (CBO 225142 e 223565), sem residentes (VINCULAC ≠ 05), identificados por CPF_PROF mascarado.
- **S(u, m):** proporção do estoque da unidade no mês m−1 que está ausente da ESF da unidade nos meses m+2 e m+3. É a saída na janela de 0 a +2 sem retorno imediato.
- **Base da unidade:** média de S(u, m) em todos os meses m sem troca da AP entre m−3 e m+5, de out/2018 a fev/2023.
- **Excesso(u)** = S(u, m0) − base da unidade, em pp. É o excesso acumulado em 3 meses.
- **Gerente:** pessoa com CBO 131210, 131205 ou 1312C1 na unidade em m0−1.
  - **G_fica:** algum desses gerentes está na unidade, com qualquer CBO, em m0+2.
  - **G_sai:** havia gerente, e nenhum deles está na unidade em m0+2.
  - **G_sem:** nenhum gerente registrado em m0−1.

## Análises
1. **Distribuição do excesso por unidade dentro de cada troca:** mediana, quartis e proporção de unidades com excesso ≤ 0.
2. **Média do excesso por status do gerente,** ponderada pelo estoque.
   - Regressão do excesso em G_sai e G_sem (referência: G_fica), com efeito fixo de troca, peso igual ao estoque e erro agrupado por troca, com t(19).
   - Também: p por permutação do status do gerente dentro de cada troca, com 1.999 sorteios.
3. **Endogeneidade:** proporção de G_sai em que o gerente saiu antes da troca (ausente em m0) contra depois.
4. **Descritivo por OS:** excesso médio por troca, por OS que entra e por OS que sai.
5. **Outras covariáveis da unidade, só descritivas:**
   - tamanho do estoque;
   - proporção de médicos;
   - proporção com 12 meses ou mais na unidade.

## Regra de decisão para enfoque (fixada agora)
A frente "gerente" é candidata a enfoque se as duas condições forem satisfeitas:
- o coeficiente de G_sai for de pelo menos +3 pp em relação a G_fica;
- o p da permutação for menor que 0,10.

Caso contrário, a frente é relatada como sem sinal.

## Privacidade
O CPF mascarado só é usado em memória. As saídas são agregadas por unidade ou por troca, e nenhum código de pessoa é gravado.
