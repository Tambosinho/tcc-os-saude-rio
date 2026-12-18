"""00_PROTOCOLO_FASE2_item25.md: filtro da RAIS Vinculos 2023 (layout com virgula e aspas, diferente de 2019-2022).
Mesmo criterio de 14/08/00_filtra_rais.py: municipio 330455 e CBO da ESF e correlatos. Sem identificadores pessoais na fonte."""
import sys, gzip, time, csv, io, libarchive
CBOS = {"225142", "223565", "322245", "515105", "225170", "225125", "223505"}
PRE = [c.encode() for c in CBOS]
t = time.time(); out = gzip.open(sys.argv[2], "wt", newline="", encoding="utf-8"); w = csv.writer(out, delimiter=";")
carry = b""; header = None; k = 0; icbo = imun = imunt = None
with libarchive.file_reader(sys.argv[1]) as a:
    for e in a:
        for b in e.get_blocks(1 << 22):
            buf = carry + b; cut = buf.rfind(b"\n"); carry = buf[cut + 1:]; buf = buf[:cut + 1]
            if header is None:
                h = buf.find(b"\n"); header = next(csv.reader([buf[:h].decode("latin1")])); buf = buf[h + 1:]
                header = [x.strip() for x in header]; w.writerow(header)
                icbo = next(i for i, x in enumerate(header) if x.startswith("CBO 2002"))
                imunt = next(i for i, x in enumerate(header) if x.startswith("Munic") and "Trab" in x)
                imun = next(i for i, x in enumerate(header) if x.startswith("Munic") and "Trab" not in x)
            for line in buf.split(b"\n"):
                if b"330455" not in line or not any(c in line for c in PRE): continue
                r = next(csv.reader([line.decode("latin1")]))
                if len(r) <= max(icbo, imun, imunt): continue
                if r[icbo].strip() in CBOS and ("330455" in (r[imun].strip(), r[imunt].strip())):
                    w.writerow([x.strip() for x in r]); k += 1
        break
out.close(); print("linhas", k, "tempo", round(time.time() - t), "s")
