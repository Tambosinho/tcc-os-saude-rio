# Passo 0: portão de qualidade do registro de gerentes (resultado)

- **Pré-registro:** `00_PRE_REGISTRO_PORTAO.md` (03:19 UTC de 22/11/2026, md5 a3b21f4e…).
- **Script:** `02. Scripts/01_portao_rio.py`.
- **Dados:** 10 snapshots de rlAdmGerenciaCnes (jan./2018 a jan./2026 e out./2026). No Rio, a união tem 1.144 registros em 441 unidades.

## Critério principal: CUMPRIDO
- **Recall** nas 20 trocas de 2019–2022: **16/20 = 80%** (limiar de 70%).
- **Não captadas:**
  - 2.1/2021 (RioSaúde → Gnosis): o registro manteve o gerente de raiz 19402975 até mar./2022. Pelas datas (início em fev./2020 e fim em mar./2022, iguais às do convênio 013/2020), parece ser a RioSaúde [PENDENTE: confirmar o CNPJ];
  - 4.0/2020 (entrada do CEPP + Gnosis): o CEPP tem o mesmo CNPJ do CEP 28, então a ausência de mudança é esperada;
  - 4.0/2022 e 5.1/2021: unidades sem gerente registrado no período.

## Relatados (sem efeito no portão)
- **Trocas de 2011–2015: 0/5.** O registro não tem histórico útil antes de 2019.
- **Regra frouxa** (pelo menos uma unidade com mudança): 17/20.
- **Erro de data:** mediana de 0 mês nas captadas.
- **Cobertura:** 97,5% das unidades de ESF do Rio em 2019–2022 aparecem no registro.
- **Precisão (meses-AP de 2019–2022 com pelo menos 50% das unidades mudando):** 17/29 = 59%. Fica acima de 50%, então o pré-registro não exige filtro adicional.

## Diagnóstico (não registrado; `02_diagnostico_fp.py` e `03_regra_substituicao.py`)
- **A maioria das mudanças detectadas é início ou fim de registro (vazio → cheio, cheio → vazio), não substituição A → B.**
  - Várias trocas verdadeiras foram captadas assim, porque o registro começa ou termina na data do contrato.
  - Os falsos positivos são do mesmo tipo: primeiro cadastramento em 2019 (2.2, 3.1, 5.3) e fim de registro sem sucessor (1.0/2021, 3.2/2020, 4.0/2020).
- **Parte dos "falsos positivos" são mudanças reais fora da definição de troca.** É o caso da entrada e do fim do convênio parcial da RioSaúde na AP 3.3 (fev./2020 a mar./2022) e do fim do convênio da RioSaúde na 2.1 (mar./2022).
- **O registro segue a vigência formal do instrumento, não a operação.** Exemplo: a RioSaúde ficou registrada na AP 2.1 por 11 meses depois da entrada da Gnosis.
- **Regra estrita** (substituição da raiz do CNPJ A → B entre t−3 e t+3, em pelo menos 50% das unidades):
  - recall de 5/20 (1.0/2019, 2.1/2020, 2.2/2021, 5.3/2020, 5.3/2021);
  - precisão de 5/5 episódios.

## Implicação para o Passo 1
- **Janela nacional:** 2019 ou depois.
- **Regra frouxa:** capta a maioria das trocas, mas cerca de 40% dos eventos não são trocas. Isso diluiria o efeito em direção a zero.
- **Regra estrita:** capta poucas, mas limpas.
- Para estimar efeito, a precisão importa mais que o recall: perder trocas reduz a amostra, mas não distorce o resultado se as perdas não estiverem ligadas ao desfecho. **A definição natural do Passo 1 é a regra estrita**, no nível da unidade, desde que haja eventos suficientes no país.
- **Antes do Passo 1:** contar os eventos estritos em unidades de APS no país (2019–2025). É descritivo, sem desfecho.
