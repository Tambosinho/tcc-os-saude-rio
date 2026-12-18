# Protocolo: por que os profissionais saem na troca. Bloco 1 (origem, destino, momento e perfil)

Data: 23/11/2026 (UTC). Registrado antes de calcular qualquer medida abaixo.

**Natureza:** exploratória, com assinaturas e regras de leitura fixadas agora. As hipóteses estão em `claude/rio_hipoteses_por_que_saem.md`.

## Já conhecido antes do registro
- Frente 1:
  - excesso de saída médio de +12,7 pp em 3 meses;
  - 4,6% das saídas vão para outra AP da mesma OS que sai;
  - cerca de 60% saem da ESF do Rio;
  - destino parecido com o de meses normais.
- Rio mensal: pico no mês 0 (+8,9), +4,1 em k+1, +2,1 em k+2; sem antecipação.
- Nacional: metade de quem sai a mais não está em nenhuma ESF do país após 12 meses.

## Dados
- **Microdados:** CNES-PF mensal do Rio (pasta 09), de jun/2018 a jun/2023. Cobre todos os estabelecimentos do município e todas as CBOs.
- **Natureza jurídica dos estabelecimentos:** st_rio_{ano}.
- **Trocas:** as 20 de 2019-2022 (PF_perfil_20_trocas.csv).
- **OS de cada AP por mês:** reconstruída pela sequência sai/entra, como no adendo 01 da frente 1.

## Definições
- **Estoque (k−1):** médicos e enfermeiros da ESF (CBO 225142 e 223565), sem residentes (VINCULAC ≠ 05), nas unidades com ESF da AP, no mês m−1.
- **Saída:** vínculo (pessoa, unidade) ausente da ESF da unidade em m+2 e em m+3.
- **Meses-troca:** m = m0 de cada troca.
- **Meses-base:** meses sem troca da AP entre m−3 e m+5. A base é padronizada por AP com os pesos do estoque de cada troca.

### Destino de quem sai em m+h (h = 3, 6 e 12), em ordem hierárquica
1. **Mesma unidade,** com qualquer CBO.
2. **Outra unidade com ESF,** como médico ou enfermeiro da ESF.
3. **Residência** (VINCULAC 05) em qualquer estabelecimento do Rio.
4. **Estabelecimento público sem ESF** (NAT_JUR 1xxx): hospital, UPA, policlínica e similares.
5. **Estabelecimento privado** (NAT_JUR 2xxx, 3xxx ou 4xxx).
6. **Outra situação no cadastro do Rio.**
7. **Fora do cadastro do Rio.**

### Origem de quem entra
- **Entrante:** vínculo presente na ESF da unidade em m+2 e ausente do estoque em m−1.
- **Situação do entrante em m−1:**
  1. ESF numa AP gerida pela OS que entra (na base, a OS atual da AP);
  2. ESF de outra OS;
  3. residência;
  4. público sem ESF;
  5. privado;
  6. outra situação;
  7. novo no cadastro do Rio.

### Momento e perfil
- **Saída tardia de quem atravessou a troca:** a pessoa estava presente em m+2 e m+3 e está ausente em m+6 e m+7.
- **Tempo de casa em m−1:** meses consecutivos na ESF da unidade, nas faixas < 6, 6–11 e ≥ 12.

### Medida-chave
- **Excesso por categoria** = taxa na troca − taxa na base padronizada, por 100 vínculos de estoque.
- **Decomposição:** o excesso total de saída é decomposto pelas categorias de destino.

## Assinaturas e regras de leitura (fixadas agora)
- **H1, a OS que entra traz a própria equipe:** a parte de entrantes vindos da rede da OS entrante é de pelo menos 25% e de pelo menos o dobro da base.
- **H3, incentivo da rescisão:** suportada se ao menos uma das condições for satisfeita.
  - (i) O diferencial de saída entre ≥ 12 meses e < 6 meses de casa é pelo menos 5 pp maior na troca do que na base.
  - (ii) O retorno à mesma unidade em 6 ou 12 meses, entre quem saiu na troca, é de pelo menos 10% e de pelo menos o dobro da base.
- **H6, choque de gestão:** a saída tardia de quem atravessou a troca supera a base em pelo menos 3 pp.
- **H7, atração de outros empregos no Rio:** as categorias "público sem ESF" e "privado" somam pelo menos 25% do excesso de saída em 6 meses.
- **H8, ponte para a residência:** "residência" responde por pelo menos 10% do excesso de saída em 6 ou 12 meses.
- **H9, saída do Rio ou do SUS:** "fora do cadastro do Rio" responde por pelo menos 50% do excesso em 12 meses. É o resíduo.
- **Incerteza:** IC de 95% por bootstrap das 20 trocas, com 1.000 réplicas, para as parcelas do excesso. A base é tratada como fixa.

## Privacidade
O CPF mascarado só é usado em memória. As saídas gravadas são agregados.
