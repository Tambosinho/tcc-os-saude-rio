# Protocolo da Fase 2, item 2.6: validação documental do proxy nacional de troca de empregador

Registrado antes do sorteio da amostra e de qualquer busca.

## Pergunta
Os eventos da réplica nacional, definidos pela mudança do CNPJ empregador principal dos vínculos de ESF da unidade no CNES (tbCargaHorariaSus), correspondem a mudanças reais de gestão ou de empregador da atenção primária no município?

## Amostra
- **Universo:** blocos da amostra principal da réplica estendida (13/02. Scripts/25_extensao_testes.py, função amostra: blocos com 3 unidades ou mais, fora do Rio, sem outro evento na mesma unidade a ±12 meses), por tipo: TT (terceiro → terceiro), PT (município → terceiro) e TP (terceiro → município).
- **Sorteio:** 8 blocos por tipo (24 no total), aleatório simples dentro de cada tipo, numpy default_rng(20261124), ordem dos blocos pelo identificador.
- **Informações por bloco:** município, mês do evento (m0), razão social e CNPJ das entidades A (sai) e B (entra), número de unidades.

## Procedimento de busca (fixo)
- Até 5 buscas na web e até 4 leituras de página por bloco, nesta ordem:
  - nome da entidade que entra (ou que sai, no TP) com o município e "saúde";
  - "contrato de gestão" ou "chamamento" ou "credenciamento" com o município e "atenção básica", "atenção primária" ou "saúde da família", com o ano;
  - rescisão ou encerramento com o nome da entidade que sai e o município.
- **Fontes aceitas:** diário oficial (municipal, estadual ou de associação de municípios), portal da prefeitura ou da câmara, portal da transparência, tribunal de contas, Ministério Público, Judiciário e veículo jornalístico identificado.
- O que se registra: o URL e uma descrição curta do achado, sem trechos longos.

## Classificação
- **C, confirmado:** documento mostra B assumindo a gestão ou o emprego da atenção primária ou da ESF do município (ou A deixando, no TP), com data a até 6 meses de m0.
- **P, parcial:** documento mostra vínculo de B (ou A) com a saúde do município no período, sem data compatível ou sem especificar a atenção primária.
- **N, não localizado:** nada encontrado dentro do limite de busca.
- **X, contradito:** documento mostra que não houve mudança real, por exemplo mesma entidade com outro CNPJ ou nova razão social, erro de cadastro ou entidade sem relação com a atenção primária do município.

## Critérios (fixados agora)
- **C2.6a, precisão:** entre os blocos conclusivos (C ou X), a parcela C é de pelo menos 80%.
- **C2.6b, cobertura documental:** C ou P em pelo menos 50% dos 24 blocos.
- **Reestimação (descritiva):** o modelo da réplica estendida (mesmo código, mesma ponderação e mesmo agrupamento por município), com os três tipos juntos, restrito aos blocos C e depois a C + P, comparado ao mesmo modelo com os 24 blocos sorteados e com a amostra completa. Com poucos clusters, relatar CR1 e WCR por município.

## Limites declarados de antemão
- A ausência de documento online não prova ausência de mudança, sobretudo em municípios pequenos.
- A validação mede precisão (eventos reais), não cobertura (eventos reais não detectados).
