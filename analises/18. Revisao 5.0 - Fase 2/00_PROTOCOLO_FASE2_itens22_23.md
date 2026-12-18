# Protocolo da Fase 2, itens 2.2 e 2.3: estabilidade da equipe e trajetória individual

Registrado antes de baixar os dados por equipe e antes de qualquer estimação. Mesmos eventos, painel, modelo e inferência do item 2.1 (00_PROTOCOLO_FASE2_item21.md): 20 trocas (T) e 24 prorrogações (P); M-JP com EF de AP e de mês; CR1 por AP; WCR restrito com pesos de Webb, 9.999 réplicas, semente 20261124.

## Fonte
BASE_DE_DADOS_CNES mensal (DATASUS, ftp.datasus.gov.br/cnes). Baixam-se só os membros necessários do arquivo ZIP, por leitura parcial, e só as linhas do município do Rio (330455):
- rlEstabEquipeProf (profissional na equipe, com datas de entrada e desligamento);
- tbEquipe (equipe, tipo, INE, ativação e desativação);
- tbCargaHorariaSus (profissional na unidade, CBO, vínculo e CNPJ do empregador), só para o item 2.3.

O identificador da pessoa é o CO_PROFISSIONAL_SUS do próprio CNES (código interno, não é CPF nem CNS). Colunas de nome, registro em conselho e usuário operador são descartadas na leitura e nunca gravadas.

Meses: jun/2018 a out/2026 (rlEstabEquipeProf e tbEquipe); para tbCargaHorariaSus, os meses k −1 a +6 de cada evento.

## Definições (2.2)
- **Equipe de saúde da família:** tipos harmonizados da pasta 06 (até abr/2020: 01, 02, 03, 04, 10, 11, 33, 34, 35, 36, 37 e 38; depois: 70), ativa na competência. Identificador: INE (CO_EQUIPE); sem INE, unidade + SEQ_EQUIPE.
- **AP da equipe:** AP fixa da unidade (cnes_ap_ano; 2026 usa 2025).
- **Membro no mês t:** linha da equipe na competência t sem data de desligamento anterior ao fim do mês. Residentes (vínculo 05) fora.
- **Categorias:** médico = CBO 2251, 2252 ou 2253 (inclui 225142 e 225130, para não depender da recodificação de 2026); enfermeiro = CBO 2235; ACS = 515105.
- **Base:** equipes ativas em t−1, t e t+1.

## Desfechos por AP-mês (%)
- **z1, perda do médico:** equipes com médico em t−1 cujos médicos de t−1 não estão na equipe nem em t nem em t+1.
- **z2, perda do par:** equipes com médico e enfermeiro em t−1 que perdem os dois no mesmo critério.
- **z3, equipe sem médico:** equipes ativas em t sem nenhum médico (nível, não fluxo).
- **z4, perda de ACS:** ACS de t−1 ausentes da equipe em t e t+1, entre os ACS de t−1.
- **z5, descontinuidade da equipe:** equipes ativas em t−1 que não estão ativas em t nem em t+1.

## Critérios (2.2)
- **C2.2a:** "a troca rompe o vínculo entre médico e equipe" se J_T em z1 for positivo com p < 0,05.
- **C2.2b:** "a troca rompe o par médico–enfermeiro" se J_T em z2 for positivo com p < 0,05.
- **C2.2c:** "a prorrogação não rompe o vínculo médico–equipe" se J_P em z1 tiver p ≥ 0,05 e coeficiente menor que metade de J_T em z1.
- z3, z4 e z5: relatados sem critério.
- **Descritivo de vacância:** entre as equipes que perdem o médico em k 0 a +2 de uma troca, meses até haver de novo médico na equipe (mediana e distribuição), comparados às perdas de médico fora das janelas de ±12 meses de qualquer evento.

## Definições e critério (2.3)
- **População:** médicos e enfermeiros (mesmos CBO) com carga horária em unidade com equipe de saúde da família da AP no mês k −1 de cada evento.
- **Situação em k +3 e k +6:** (A) mesma unidade, CNPJ empregador diferente do de k −1 (recontratado pela nova entidade); (B) mesma unidade, mesmo CNPJ; (C) outra unidade do município; (D) fora do CNES do município.
- **Intervalo:** meses entre k −1 e o primeiro mês em que a pessoa aparece na mesma unidade com outro CNPJ.
- **C2.3:** "a troca muda o empregador de quem fica" se, em k +3, a parcela (A) entre os que estão na mesma unidade for maior nas trocas que nas prorrogações, com IC 95% da diferença acima de zero (bootstrap por evento, 9.999 réplicas, mesma semente).
- **Viabilidade:** se o CNPJ empregador estiver vazio em mais de 30% das linhas de médicos e enfermeiros da ESF, 2.3 fica descritivo e isso é relatado.

## Privacidade
Identificador interno do CNES só em arquivos filtrados ao Rio, dentro da pasta do TCC; saídas agregadas por AP-mês ou por evento; nenhuma linha de microdado no console.
