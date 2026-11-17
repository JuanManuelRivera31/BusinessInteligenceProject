# -*- coding: utf-8 -*-
"""Prepara una copia aislada del proyecto para la "prueba de año nuevo" (2026-1).
No toca los datos reales: copia 01-Datos (crudos y externos) y el PBIP a <destino>.

Uso:
  python prep_prueba.py datos <proyecto> <destino>   -> copia datos, agrega el archivo 2026-01, el mapeo y el periodo
  python prep_prueba.py pbip  <proyecto> <destino>   -> copia el PBIP y apunta RutaDatos a la copia
"""
import datetime
import os
import re
import shutil
import sys

import openpyxl

modo, proyecto, destino = sys.argv[1], sys.argv[2], sys.argv[3]

if modo == "datos":
    src = os.path.join(proyecto, "01-Datos")
    dst = os.path.join(destino, "01-Datos")
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    for sub in ("01-Crudos", "02-Externos"):
        shutil.copytree(os.path.join(src, sub), os.path.join(dst, sub))
    carpeta = os.path.join(dst, "01-Crudos", "2026", "2026-01")
    os.makedirs(carpeta)
    shutil.copyfile(os.path.join(proyecto, "2026-01_musica_estudiantes.xlsx"),
                    os.path.join(carpeta, "2026-01_musica_estudiantes.xlsx"))

    mapeo = os.path.join(dst, "02-Externos", "mapeo_fuentes.xlsx")
    wb = openpyxl.load_workbook(mapeo)
    wb["mapeo"].append(["2026-01_musica_estudiantes.xlsx", "formacion", "2026-01", "Música", "Estudiantes",
                        "Formación", "Varios (Guitarra/Canto)", "04-06", "Sí", "Prueba de año nuevo (copia aislada)"])
    wb.save(mapeo)

    cat = os.path.join(dst, "02-Externos", "catalogos.xlsx")
    wb = openpyxl.load_workbook(cat)
    ws = wb["periodos"]
    ws.append(["2026-01", 2026, 1, "2026-1", 3, datetime.datetime(2026, 1, 1), datetime.datetime(2026, 6, 30)])
    wb.save(cat)
    print("datos listos en", dst)

elif modo == "pbip":
    src = os.path.join(proyecto, "02-PowerBI", "pbip")
    dst = os.path.join(destino, "02-PowerBI", "pbip")
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)
    shutil.copyfile(os.path.join(src, "proyecto.pbip"), os.path.join(dst, "proyecto.pbip"))
    for d in ("proyecto.Report", "proyecto.SemanticModel"):
        shutil.copytree(os.path.join(src, d), os.path.join(dst, d))
    shutil.copytree(os.path.join(src, "recursos"), os.path.join(dst, "recursos"))
    expr = os.path.join(dst, "proyecto.SemanticModel", "definition", "expressions.tmdl")
    t = open(expr, encoding="utf-8").read()
    nueva = os.path.join(destino, "01-Datos", "01-Crudos").replace("/", "\\")
    t2, n = re.subn(r'(expression RutaDatos = ")[^"]*(")', lambda m: m.group(1) + nueva + m.group(2), t)
    assert n == 1
    open(expr, "w", encoding="utf-8").write(t2)
    print("pbip listo en", dst, "| RutaDatos ->", nueva)
