"""Checagem: reproduz o M-J do pre-registro (J = +4,87; P3 = +0,46) com o modulo da Fase 1."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f1_comum import *
d = marca(painel(), eventos())
m = Modelo(d, "y1", ["J", "P3", "Bpre", "Bpost"])
for v in ["J", "P3"]:
    b, se = m.coef(v); print(v, round(b, 3), round(se, 3), "p WCR (B=999):", m.wcr([v], B=999)[1])
print("n", len(m.s), "eventos", len(eventos()))
