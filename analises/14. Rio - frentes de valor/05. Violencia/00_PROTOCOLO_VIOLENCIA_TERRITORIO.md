# PROTOCOLO PRÉ-REGISTRADO — H10: VIOLÊNCIA NO TERRITÓRIO DA UNIDADE E SAÍDA NA TROCA

Frente: Rio, "por que saem". Registrado ANTES de cruzar exposição com qualquer desfecho de saída.
Já visto antes do registro (sem desfecho): (a) cobertura geográfica — 267 unidades ESF, 252 com CEP de 8 dígitos e 15 com CEP de 5 dígitos, 39 CISPs; (b) distribuição das taxas por AP e por CISP; (c) a lista das 20 trocas. Nenhuma saída, excesso ou movimento foi cruzado com violência.

## 1 Pergunta
A troca de gestora gera mais saída excedente em unidades situadas em territórios mais violentos? Quando os profissionais mudam de unidade na troca, eles vão para territórios menos violentos do que na mobilidade comum?

Motivação: o bloco 1 mostrou que o excesso de saída não é explicado por realocação da OS, residência ou mercado privado. A janela de escolha mostrou que a troca amplia a mobilidade comum, com desvio centrípeto (−2,9 km em direção ao Centro) e perda maior na Zona Oeste. A violência é uma condição de trabalho que pode tornar a permanência menos atrativa quando o vínculo é rescindido.

## 2 Dados
- ISP-RJ, BaseDPEvolucaoMensalCisp.csv (mensal por CISP desde 2003) e PopulacaoEvolucaoMensalCisp.csv. Limites: CISPshp.rar (ISP; WGS84; 137 polígonos). Baixados em 23/11/2026 de https://www.ispdados.rj.gov.br/Arquivos/.
- Unidades: cnes_ap_ano (ESF, AP fixa), coordenada pelo CEP (CNEFE; média ponderada dos setores do CEP; quando faltar, prefixo de 5 dígitos), mesma rotina da janela de escolha. Associação ponto-em-polígono à CISP; ponto fora de qualquer polígono vai para a CISP mais próxima.
- Saídas e movimentos: CNES-PF mensal Rio 2018-06..2023-06, mesmas definições dos blocos anteriores. Saída é ausência da unidade ESF em m+2 e m+3. Profissionais ESF (CBO 225142 e 223565), excluindo vínculo de residência (05xx). A base são os meses da AP sem troca em m−3..m+5.

## 3 Exposição (fixa por unidade)
- **Principal:** taxa de letalidade violenta por 100 mil habitantes da CISP da unidade, média anual 2019-2022. Período com 41 CISPs estáveis; a CISP 45 deixa de existir em 2019. Para conter o artefato de CISPs com pouca população residente (CISP 1, Centro, com 1,7 mil habitantes e taxa de 200), usa-se o **percentil** da unidade (0 a 1) entre as 267 unidades.
- **Secundária:** taxa de mortes por intervenção de agente do Estado (proxy de confronto armado e operações policiais), em percentil.
- **Sensibilidade:** letalidade violenta por km² (contagem anual / área da CISP), em percentil.

## 4 Testes
**V1 (principal) — heterogeneidade do excesso.**
- Unidade de análise: unidade × troca, com estoque ESF em s−1 ≥ 3.
- Desfecho: excesso_u = saída na troca (%) − rotatividade de base da própria unidade (%), calculada como na janela de escolha.
- Modelo: MQP de excesso_u em percentil_violência com efeito fixo de troca (comparação dentro da AP e do mesmo evento), peso = estoque.
- Inferência: bootstrap por troca, 2.000 réplicas, semente 20261123.
- **Regra V-1:** H10 é suportada se a inclinação for ≥ +6 pp (ir do fundo ao topo da distribuição aumenta o excesso em pelo menos metade do excesso médio de 12,5 pp) **e** o IC 95% excluir zero. Inclinação positiva com IC incluindo zero = "sinal sem precisão". Abaixo de +6 pp ou negativa = não suportada.
- Reporta-se também, de forma descritiva: excesso por tercil de exposição (tercis entre as 267 unidades), agregado e com efeito fixo de troca; a mesma regressão sem efeito fixo, marcada como confundida por zona.

**V1b (secundária):** V1 com mortes por intervenção do Estado. Mesma regra, aplicada como evidência secundária.

**V1c (sensibilidade):** V1 com letalidade por km²; e V1 excluindo a CISP 1.

**V2 — direção dos movimentos.**
- Para quem sai da unidade e está em outra unidade ESF do Rio em m+3 (mesma definição da janela): d_viol = percentil(v) − percentil(u).
- Comparação: média na troca vs base, com bootstrap por troca (mesma rotina do J1).
- **Regra V-2:** "fuga da violência" é suportada se a diferença troca − base ≤ −0,05 (5 pontos percentuais de percentil) **e** o IC 95% for < 0.
- Descritivo: quanto do desvio centrípeto (d_dist_centro) persiste ao controlar d_viol (MQO de d_dist_centro em grupo + d_viol).

**V3 (descritivo):** a rotatividade de base é maior em unidades mais violentas? Base por tercil. Ajuda a ler V1: violência como motor geral de saída vs. específico da troca.

## 5 Limitações declaradas antes
1. A CISP é grossa: cerca de 6,8 unidades por CISP; as AP 5.1, 5.2 e 5.3 têm 2 ou 3 CISPs. A variação dentro da troca é limitada, sobretudo na Zona Oeste.
2. A letalidade registrada não mede controle territorial armado. Áreas de milícia (parte da Zona Oeste) podem ter baixa letalidade registrada e alto controle. Um resultado nulo não descarta a violência como causa.
3. A exposição é estática (média de 2019 a 2022). Choques de violência perto da troca não são capturados.
4. A coordenada vem do CEP, não do endereço exato.
5. São 20 trocas e 10 AP: a inferência tem poucos clusters.
6. Uma medida fina (tiroteios a X km da unidade) exigiria a API do Fogo Cruzado, que requer cadastro do próprio usuário. Fica como extensão, não neste registro.

## 6 Saídas
Somente agregados: V_exposicao_unidade.csv (sem pessoas), V_resultados_*.csv e RELATORIO_VIOLENCIA.md.
