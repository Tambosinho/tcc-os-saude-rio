# Perda permanente para a ESF e magnitude nacional (22/11/2026)

## Item 2: perda permanente
- **Pré-registro:** `05_PRE_REGISTRO_PERDA_PERMANENTE.md` (09:41 UTC, md5 1f5a995b…).
- **Script:** `16_perda_permanente.py`. **Resultados:** `PP_perda_permanente.csv`.

| Tipo | Ausentes de toda a ESF 12 meses depois (J) | Em alguma ESF 12 meses depois (J) | Parte que não volta à ESF em 12 meses | Em 6 meses |
|---|---|---|---|---|
| T→T | +2,94 (p 0,069) | +1,11 (p 0,27) | 73% | 70% |
| P→T | **+4,63 (p < 0,001)** | +3,32 (p 0,001) | 58% | 54% |
| T→P | **+5,60 (p < 0,001)** | +2,69 (p < 0,001) | 68% | 61% |

- **Critério ("parte da perda é permanente"):**
  - **cumprido** em P→T e T→P;
  - **não cumprido** em T→T (p 0,069). A estimativa pontual é a maior (73%), mas a amostra é pequena.
- **Ressalvas:**
  - "ausente da ESF" não quer dizer que saiu do SUS: a pessoa pode estar em unidade tradicional, hospital ou setor privado;
  - a base só tem médicos de família e enfermeiros da ESF.
- As amostras dos horizontes de 12 meses excluem os eventos finais (sem t+12). Por isso as somas não reproduzem exatamente o J total.

## Item 3: magnitude nacional (cálculo descritivo, não é teste)
- **Fórmula:** saídas excedentes = J × 3 meses × estoque no mês −1, somadas sobre os eventos. A janela de eventos vai de jul./2019 a jul./2022, ou 3,1 anos.
- **"Não volta à ESF em 12 meses"** = saídas excedentes × a parte estimada no item 2.
- **Arquivo:** `MG_magnitude_nacional.csv`.

**Cenário observado (blocos de 3 ou mais, fora do Rio)**

| Tipo | Saídas excedentes no período (IC) | Por ano | Sem voltar à ESF em 12 meses |
|---|---|---|---|
| T→T | 201 (96 a 306) | 65 | 147 |
| P→T | 830 (552 a 1.108) | 269 | 481 |
| T→P | 666 (545 a 788) | 216 | 453 |
| Total | cerca de 1.700 | cerca de 550 | cerca de 1.080 |

**Extrapolação para todos os eventos detectados, inclusive isolados.** Supõe o mesmo efeito, que nos isolados não foi confirmado (T→T isolado: +5,6, p 0,12):
- cerca de 6.450 saídas excedentes no período (2.100 por ano);
- cerca de 4.100 sem voltar à ESF em 12 meses.

Usar só como cenário superior.

**Leitura:** só nas mudanças de empregador observadas em bloco, fora do Rio, cerca de 550 médicos e enfermeiros por ano deixam suas unidades a mais do que deixariam sem a troca. Cerca de dois terços deles não estão em nenhuma equipe de ESF do país um ano depois.
