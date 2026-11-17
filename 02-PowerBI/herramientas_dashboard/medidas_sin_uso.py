# -*- coding: utf-8 -*-
"""Lista las medidas que no usa ningún visual (de las páginas que se conservan) ni ninguna medida usada, de forma transitiva.
Uso: python medidas_sin_uso.py <proyecto.Report/definition> <SemanticModel/definition> [pagina_a_excluir ...]"""
import glob
import json
import os
import re
import sys

rep_def, sm_def = sys.argv[1], sys.argv[2]
excluir = set(sys.argv[3:])

# medidas del modelo: nombre -> (tabla, expresión, carpeta)
medidas = {}
for f in glob.glob(os.path.join(sm_def, "tables", "*.tmdl")):
    tabla = None
    lines = open(f, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^table (.+)$", ln)
        if m:
            tabla = m.group(1).strip().strip("'")
        m = re.match(r"^\tmeasure ('([^']|'')+'|[^ =]+)\s*=(.*)$", ln)
        if m:
            nombre = m.group(1).strip("'").replace("''", "'")
            cuerpo = [m.group(3)]
            carpeta = ""
            j = i + 1
            while j < len(lines) and (lines[j].startswith("\t\t") or lines[j].strip() == "" or lines[j].startswith("```")):
                if lines[j].strip().startswith("displayFolder:"):
                    carpeta = lines[j].split(":", 1)[1].strip()
                cuerpo.append(lines[j])
                j += 1
            medidas[nombre] = (tabla, "\n".join(cuerpo), carpeta)
            i = j
            continue
        i += 1

# referencias desde columnas calculadas, tablas calculadas y expresiones de formato
otros = ""
for f in glob.glob(os.path.join(sm_def, "tables", "*.tmdl")):
    t = open(f, encoding="utf-8").read()
    otros += re.sub(r"(?ms)^\tmeasure .*?(?=^\t(measure|column|partition|hierarchy)|\Z)", "", t)

# referencias desde el informe
usadas = set()
for f in glob.glob(os.path.join(rep_def, "**", "*.json"), recursive=True):
    pagina = os.path.relpath(f, rep_def).split(os.sep)
    if len(pagina) > 1 and pagina[0] == "pages" and pagina[1] in excluir:
        continue
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r'"Measure"\s*:\s*\{[^{}]*?"Property"\s*:\s*"((?:[^"\\]|\\.)*)"', t, re.S):
        usadas.add(json.loads('"' + m.group(1) + '"'))
    for m in re.finditer(r'"Property"\s*:\s*"((?:[^"\\]|\\.)*)"', t):
        p = json.loads('"' + m.group(1) + '"')
        if p in medidas:
            usadas.add(p)

ref = re.compile(r"\[([^\[\]]+)\]")
pend = list(usadas)
for m in ref.finditer(otros):
    if m.group(1) in medidas:
        pend.append(m.group(1))
vistas = set()
while pend:
    n = pend.pop()
    if n in vistas or n not in medidas:
        continue
    vistas.add(n)
    for m in ref.finditer(medidas[n][1]):
        if m.group(1) in medidas and m.group(1) not in vistas:
            pend.append(m.group(1))

sin_uso = sorted((medidas[n][2], n) for n in medidas if n not in vistas)
print(f"medidas: {len(medidas)} · usadas (con dependencias): {len(vistas)} · sin uso: {len(sin_uso)}")
for carpeta, n in sin_uso:
    print(f"{carpeta or '(sin carpeta)'}\t{n}")
