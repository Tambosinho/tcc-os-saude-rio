# Pré-registro: o efeito vale para as OS? Classificação dos empregadores pela natureza jurídica

Data: 22/11/2026 (UTC). Registrado antes de consultar a natureza jurídica e antes de qualquer estimativa por natureza.

## Já visto antes do registro
- Resultados da bateria nacional por tipo de evento (T→T, P→T, T→P).
- Número de raízes de CNPJ envolvidas: 206 nos blocos de 3 ou mais e 1.925 em todos os eventos.
- Nenhuma natureza jurídica consultada, exceto a da Viva Rio no teste da ferramenta (3999, Associação Privada).

## Classificação
- **Fonte:** Cadastro Nacional da Pessoa Jurídica (Receita Federal), consultado pela BrasilAPI (/api/cnpj/v1) no CNPJ da matriz (raiz + 0001 + dígitos verificadores). Se a BrasilAPI falhar, usa-se minhareceita.org, com a mesma base da Receita. Ficam registrados a data de consulta, a razão social e o código de natureza jurídica.
- **Grupos (pelo código de natureza jurídica):**
  - **SFL, entidade privada sem fins lucrativos** (grupo em que estão as OS): códigos 3xxx (por exemplo, 3999 associação privada, 3069 fundação privada, 3220 organização religiosa);
  - **EMP, empresa privada:** códigos 2xxx, exceto 2143, 2011 e 2038;
  - **COOP, cooperativa:** 2143;
  - **PUB, administração pública direta ou indireta:** códigos 1xxx (inclusive consórcios públicos, autarquias e fundações públicas), 2011 (empresa pública) e 2038 (sociedade de economia mista);
  - **NI, não identificada:** consulta sem resposta.
- **Limitação declarada:** a natureza jurídica não comprova a qualificação como OS, que é dada por lei do ente federativo. O grupo SFL é tratado como aproximação de OS. Uma amostra de razões sociais será relatada para inspeção.

## Testes (mesmo modelo, amostras e controles da bateria nacional: blocos de 3 ou mais, primeiro evento, fora do Rio)
- **Principal, N1:** troca entre terceiros em que A e B são SFL ("OS → OS"). Critério: J > 0 e p < 0,05.
- **Secundários (relatados):**
  - **N2:** na troca entre terceiros, J separado por categoria do par (SFL → SFL; demais pares). Diferença SFL→SFL − demais, com p;
  - **N3:** na passagem do município a um terceiro, J por natureza de B (SFL, EMP, COOP, PUB);
  - **N4:** na devolução ao município, J por natureza de A (SFL, EMP, COOP, PUB).
- **Mínimo para estimar uma célula:** 5 blocos. Abaixo disso, relata-se só a contagem.
- Os grupos NI entram apenas na contagem.
