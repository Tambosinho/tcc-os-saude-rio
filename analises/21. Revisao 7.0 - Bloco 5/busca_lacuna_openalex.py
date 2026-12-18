"""Busca documentada (#4), versão final: OpenAlex, filtro title_and_abstract.search (título e resumo), 2000-2026.
Grava os registros de cada consulta para triagem por título."""
import json, urllib.request, urllib.parse, csv, time
Q = [
 ("pt", '("organização social" OR "organizações sociais") AND (rotatividade OR permanência OR "força de trabalho" OR trabalhadores) AND saúde'),
 ("pt", '("organização social" OR "organizações sociais") AND (troca OR substituição OR transição) AND (gestão OR gestora)'),
 ("pt", '"contrato de gestão" AND (rotatividade OR "força de trabalho" OR trabalhadores OR profissionais)'),
 ("pt", '"saúde da família" AND rotatividade AND (vínculo OR "organização social" OR terceirização)'),
 ("en", '("contracting out" OR outsourcing OR "competitive tendering" OR retendering) AND ("change of provider" OR "provider change" OR "new contractor" OR "contractor change" OR "provider switching") AND (employees OR workforce OR staff OR workers)'),
 ("en", '("transfer of undertakings" OR TUPE) AND (turnover OR retention)'),
 ("en", '("contracting out" OR outsourcing) AND ("primary care" OR "primary health care") AND (turnover OR retention) AND (staff OR physicians OR nurses OR workforce)'),
]
rows = []
for lang, q in Q:
    url = ("https://api.openalex.org/works?per-page=200&filter=from_publication_date:2000-01-01,to_publication_date:2026-12-31,"
           "title_and_abstract.search:" + urllib.parse.quote(q) + "&mailto=tcc@example.org")
    for k in range(6):
        try: j = json.load(urllib.request.urlopen(url, timeout=60)); break
        except Exception as e: time.sleep(15 * (k + 1))
    n = j["meta"]["count"]
    print(f"{n:5d}  [{lang}] {q}")
    for w in j["results"]:
        rows.append(dict(idioma=lang, consulta=q, total=n, ano=w.get("publication_year"), titulo=w.get("title"), doi=w.get("doi"),
                         fonte=((w.get("primary_location") or {}).get("source") or {}).get("display_name")))
    time.sleep(8)
with open("busca_openalex_titulo_resumo_2026-12-16.csv", "w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
print(len(rows), "registros;", len({r['doi'] or r['titulo'] for r in rows}), "únicos")
