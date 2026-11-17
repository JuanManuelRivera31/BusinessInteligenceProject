# -*- coding: utf-8 -*-
"""Aplica el sistema de diseño v3 al tema ArteCultura_tema.json.
Uso: python -I tema_v3.py <ruta del tema>
"""
import json
import sys

ruta = sys.argv[1]
t = json.load(open(ruta, encoding="utf-8"))

TIT = "Bahnschrift SemiBold"
NUM = "Bahnschrift"
TXT = "Segoe UI"
TXT_B = "Segoe UI Semibold"
INK, INK2, MUTED = "#17231C", "#56665D", "#8A9A90"
LINE = "#E1E8E4"
G900, G700, G100, G50 = "#0E4D2C", "#1E7B45", "#E5F2EA", "#F3F9F5"


def sol(c):
    return {"solid": {"color": c}}


t["name"] = "Arte y Cultura v3"
t["dataColors"] = ["#14663A", "#C98A1B", "#E8806A", "#3A78C2", "#7A3E9E", "#1597A6", "#7D6A12", "#D45A8E", G900, "#4FA374"]
t["foreground"] = INK
t["foregroundNeutralSecondary"] = INK2
t["foregroundNeutralTertiary"] = MUTED
t["foregroundNeutralLight"] = MUTED
t["backgroundLight"] = G100
t["backgroundNeutral"] = LINE
t["shapeStroke"] = LINE
t["textClasses"] = {
    "callout": {"fontSize": 30, "fontFace": NUM, "color": G900},
    "title": {"fontSize": 11, "fontFace": TIT, "color": INK},
    "header": {"fontSize": 11, "fontFace": TIT, "color": INK},
    "label": {"fontSize": 9, "fontFace": TXT, "color": INK2},
}

vs = t["visualStyles"]
sombra = {"show": True, "color": sol(G900), "position": "Outer", "preset": "Custom", "shadowSpread": 0,
          "shadowBlur": 8, "shadowDistance": 2, "angle": 90, "transparency": 90}
sin_sombra = [{"show": False}]

star = vs["*"]["*"]
star["background"] = [{"show": True, "color": sol("#FFFFFF"), "transparency": 0}]
star["border"] = [{"show": True, "color": sol(LINE), "radius": 12, "width": 1}]
star["dropShadow"] = [sombra]
star["padding"] = [{"top": 12, "bottom": 10, "left": 16, "right": 16}]
star["title"] = [{"show": True, "fontColor": sol(INK), "fontSize": 11, "fontFamily": TIT, "bold": False,
                  "alignment": "left", "titleWrap": False}]
star["subTitle"] = [{"show": False, "fontColor": sol(MUTED), "fontSize": 8, "fontFamily": TXT, "titleWrap": True}]
star["visualHeader"] = [{"show": True, "background": sol("#FFFFFF"), "foreground": sol(MUTED), "border": sol("#FFFFFF")}]
star["categoryAxis"] = [{"showAxisTitle": False, "fontSize": 9, "fontFamily": TXT, "labelColor": sol(INK2),
                         "gridlineShow": False, "concatenateLabels": False}]
star["valueAxis"] = [{"show": False, "showAxisTitle": False, "fontSize": 8, "fontFamily": TXT, "labelColor": sol(MUTED),
                      "gridlineShow": False, "gridlineColor": sol("#EEF2EF")}]
star["legend"] = [{"show": True, "position": "Top", "showTitle": False, "fontSize": 8, "fontFamily": TXT,
                   "labelColor": sol(INK2)}]
star["labels"] = [{"show": True, "color": sol(INK), "fontSize": 9, "fontFamily": NUM}]

vs["page"]["*"]["background"] = [{"color": sol("#F2F5F3"), "transparency": 0}]
vs["page"]["*"]["outspace"] = [{"color": sol("#F2F5F3"), "transparency": 0}]

# Visuales de estructura: sin tarjeta ni sombra
for vt in ("textbox", "shape", "basicShape", "image", "htmlContent443BE3AD55E043BF878BED274D3A6855",
           "pageNavigator", "slicer", "advancedSlicerVisual"):
    vs[vt]["*"]["dropShadow"] = sin_sombra

# Navegador lateral: 7 filas fijas, texto Bahnschrift, activo blanco con texto verde
nav = vs["pageNavigator"]["*"]
nav["layout"] = [{"orientation": 0, "rowCount": 7, "columnCount": 1, "cellPadding": 6}]
nav["text"] = [
    {"$id": "default", "fontSize": 10, "fontFamily": NUM, "fontColor": sol("#FFFFFF"),
     "leftMargin": 14, "rightMargin": 8, "topMargin": 2, "bottomMargin": 2, "horizontalAlignment": "left"},
    {"$id": "hover", "fontColor": sol("#FFFFFF")},
    {"$id": "press", "fontColor": sol("#FFFFFF")},
    {"$id": "selected", "fontSize": 10, "fontFamily": TIT, "fontColor": sol(G900),
     "leftMargin": 14, "rightMargin": 8, "topMargin": 2, "bottomMargin": 2, "horizontalAlignment": "left"},
]
nav["shape"] = [{"$id": "default", "tileShape": "rectangleRounded", "roundEdge": 9}]
nav["outline"] = [{"show": False}]
nav["fill"] = [{"show": True},
               {"$id": "default", "fillColor": sol("#FFFFFF"), "transparency": 100},
               {"$id": "hover", "fillColor": sol("#FFFFFF"), "transparency": 88},
               {"$id": "press", "fillColor": sol("#FFFFFF"), "transparency": 80},
               {"$id": "selected", "fillColor": sol("#FFFFFF"), "transparency": 0}]

# Segmentadores desplegables
sl = vs["slicer"]["*"]
sl["header"] = [{"show": True, "fontColor": sol(MUTED), "textSize": 8, "fontFamily": TXT_B}]
sl["items"] = [{"fontColor": sol(INK), "background": sol("#FFFFFF"), "textSize": 10, "fontFamily": TXT, "padding": 4}]
sl["dropdown"] = [{"borderColor": sol(LINE), "accentBarShow": False, "borderRadius": 8}]

# Segmentación de botones (semestre): sin título, botones que llenan el alto, sin partir el texto
adv = vs["advancedSlicerVisual"]["*"]
adv["title"] = [{"show": False}]
adv["padding"] = [{"$id": "default", "paddingSelection": "Custom", "leftMargin": 4, "rightMargin": 4,
                   "topMargin": 0, "bottomMargin": 0}]
adv["fillCustom"] = [{"$id": "default", "fillColor": sol(G50), "transparency": 0},
                     {"$id": "interaction:hover", "fillColor": sol(G100)},
                     {"$id": "interaction:press", "fillColor": sol(LINE)},
                     {"$id": "selection:selected", "fillColor": sol(G900)}]
adv["outline"] = [{"$id": "default", "show": True, "lineColor": sol(LINE)},
                  {"$id": "interaction:hover", "lineColor": sol("#4FA374")},
                  {"$id": "selection:selected", "show": False}]
adv["value"] = [{"$id": "default", "fontSize": 10, "fontFamily": TXT_B, "horizontalAlignment": "center",
                 "fontColor": sol(INK2), "textWrap": False},
                {"$id": "selection:selected", "fontColor": sol("#FFFFFF"), "fontFamily": TXT_B}]
adv["layout"] = [{"cellPadding": 4}]
adv["shapeCustomRectangle"] = [{"$id": "default", "tileShape": "rectangleRoundedByPixel", "rectangleRoundedCurve": 8}]

# Botones
ab = vs["actionButton"]["*"]
ab["dropShadow"] = sin_sombra
ab["background"] = [{"show": False}]
ab["border"] = [{"show": False}]

# Barras y columnas: etiquetas en Bahnschrift
vs["donutChart"]["*"]["labels"] = [{"fontFamily": NUM, "fontSize": 9}]

json.dump(t, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("tema v3 aplicado:", t["name"])
