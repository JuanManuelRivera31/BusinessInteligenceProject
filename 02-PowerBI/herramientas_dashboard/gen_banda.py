# -*- coding: utf-8 -*-
"""Genera la medida 'HTML Banda Filtros' (opción C): fondo de la banda con íconos y etiquetas.
Las posiciones son píxeles de la página relativos a la banda (188, 72, 1080 x 52) y coinciden con estructura() en build3.py."""
import json

ICONOS = {
    "Disciplina": "<path d='M8 1.8a6.2 6.2 0 1 0 0 12.4c.9 0 1.3-.6 1.3-1.2 0-.8-.6-1-.6-1.7 0-.6.5-1 1.1-1H11a3.2 3.2 0 0 0 3.2-3.2C14.2 4.2 11.4 1.8 8 1.8z'/><circle cx='5' cy='7' r='.6'/><circle cx='7.6' cy='4.6' r='.6'/><circle cx='10.6' cy='5.6' r='.6'/>",
    "Modalidad": "<path d='M8 2l6 3-6 3-6-3z'/><path d='M2 8l6 3 6-3'/><path d='M2 11l6 3 6-3'/>",
    "Estamento": "<circle cx='6' cy='5.5' r='2.4'/><path d='M1.8 13.5c.5-2.3 2.2-3.6 4.2-3.6s3.7 1.3 4.2 3.6'/><path d='M10.5 3.4a2.3 2.3 0 0 1 0 4.4M12.2 9.9c1 .6 1.7 1.9 2 3.6'/>",
    "Facultad": "<path d='M1.5 6.2L8 3l6.5 3.2L8 9.4z'/><path d='M4.2 7.8v3c0 1.1 1.7 2 3.8 2s3.8-.9 3.8-2v-3'/>",
}
LIMPIAR = "<path d='M2.8 3.5v3.3h3.3'/><path d='M3.3 9.8a5 5 0 1 0 1-5.2L2.8 6.8'/>"
SVG = "<svg width='16' height='16' viewBox='0 0 16 16' fill='none' stroke='#1E7B45' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>{}</svg>"

# geometría (debe coincidir con build3.py)
X0, ANCHO = 284, 185          # primer filtro y ancho de cada filtro
SEG = (8, 8, 268, 36)         # contenedor del segmentador de semestre
LIM = (1032, 8, 36, 36)       # botón Limpiar


def ab(l, t, w, h, extra=""):
    return f"position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;box-sizing:border-box;{extra}"


partes = [f"<div style='{ab(0, 0, 1080, 52, 'background:#FFFFFF;border:1px solid #E1E8E4;border-radius:12px')}'></div>",
          f"<div style='{ab(*SEG, 'background:#EEF2EF;border-radius:10px')}'></div>"]
for i, (nombre, ico) in enumerate(ICONOS.items()):
    L = X0 + ANCHO * i
    partes.append(f"<div style='{ab(L, 10, 1, 32, 'background:#E1E8E4')}'></div>")
    partes.append(f"<div style='{ab(L + 12, 13, 26, 26, 'border-radius:8px;background:#E5F2EA;display:flex;align-items:center;justify-content:center')}'>{SVG.format(ico)}</div>")
    partes.append(f"<div style='{ab(L + 46, 10, ANCHO - 54, 16, 'font-size:10.5px;line-height:16px;color:#8A9A90;white-space:nowrap')}'>{nombre}</div>")
partes.append(f"<div style='{ab(*LIM, 'border:1px solid #E1E8E4;border-radius:10px;display:flex;align-items:center;justify-content:center')}'>{SVG.format(LIMPIAR)}</div>")
html = "<div style='position:relative;width:1080px;height:52px;font-family:Segoe UI,sans-serif'>" + "".join(partes) + "</div>"
assert '"' not in html
expr = '"' + html + '"'
json.dump([{"name": "HTML Banda Filtros", "tableName": "Fact_Inscripciones", "expression": expr,
            "displayFolder": "Dashboard\\HTML", "isHidden": True,
            "description": "Fondo de la banda de filtros (opción C): tarjeta blanca, contenedor del semestre, íconos y etiquetas de cada filtro y el botón Limpiar. Encima van los segmentadores nativos transparentes."}],
          open("banda_def.json", "w", encoding="utf-8"), ensure_ascii=False)
open("banda.dax", "w", encoding="utf-8").write("MEASURE Fact_Inscripciones[HTML Banda Filtros] = " + expr + "\n")
print(len(expr))
