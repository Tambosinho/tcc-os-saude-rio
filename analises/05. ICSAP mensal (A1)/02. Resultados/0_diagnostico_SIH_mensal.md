# A1, etapa 0: os microdados do SIH têm o mês? (20/11/2026)

Fonte: Downloads/TCC_dados_AP/sih_rio_resid/rd_AAMM.csv.gz, os mesmos arquivos da Parte 2.
São 216 arquivos mensais por competência (jan/2008–dez/2025), com residentes no Rio. Script: 01. Scripts/00_diagnostico_sih_mensal.py.

1. **Há data de internação ao dia (DT_INTER)**, válida em 100% das AIH normais (IDENT = 1; 3.961.961 registros). A série anual da Parte 2 usa a competência (mês de processamento), não a data de internação.
2. **A competência atrasa em relação à internação:** 41% no mesmo mês, 32% um mês depois, 14% dois meses, 10% três meses, 3% quatro meses ou mais. Uma análise mensal tem de usar DT_INTER; a competência borraria a data em 1 a 3 meses.
3. **Corte no fim da série:** pela data de internação, out–dez/2025 estão incompletos (faltam as competências de 2026). A série utilizável vai de jan/2008 a set/2025. Não afeta as trocas: a última é de jun/2022.
4. **CEP → AP:** só 121 registros sem AP (0,003%).
5. **Consistência:** os totais anuais de ICSAP por data de internação ficam a ±3% dos totais por competência (exceto 2025, por causa do corte).
6. **Volume por AP-mês:** a média de ICSAP vai de 101 (AP 2.2) a 436 (AP 3.3). O ruído mensal em torno da média móvel de 13 meses fica entre 6% e 11%.
7. **Trocas próximas entre si:** 4 pares com menos de 12 meses de intervalo (5.1 e 5.2 em jul/2019 → dez/2019; 4.0 em 2019 → 2020; 5.3 em 2020 → 2021). 4 trocas caem entre fev e dez/2020 (pandemia; 2.1 e 3.1 em 21/02/2020, um mês antes do início da covid-19).
