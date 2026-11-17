# -*- coding: utf-8 -*-
"""Construye las páginas del dashboard Arte y Cultura con el sistema de diseño v3 (PBIR).
Uso: python -I build3.py <carpeta proyecto.Report> <pagina> [<pagina> ...]   (paginas: p1 ...)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pbir import *  # noqa: E402,F403

REPORT = sys.argv[1]
DEF = os.path.join(REPORT, "definition")
PAGES = os.path.join(DEF, "pages")

LOGO_BLANCO = "logo_uniamazonia_blanco8402917365510243.png"
G900, G700, LINE, INK, INK2, MUTED = "#0E4D2C", "#1E7B45", "#E1E8E4", "#17231C", "#56665D", "#8A9A90"
TIT, NUM, TXT, TXT_B = "Bahnschrift SemiBold", "Bahnschrift", "Segoe UI", "Segoe UI Semibold"

COLORES_DISCIPLINA = {"Música": "#14663A", "Danza Folclórica": "#C98A1B", "Salsa y Bachata": "#E8806A",
                      "Danza Urbana": "#3A78C2", "Teatro": "#7A3E9E"}
COLORES_MODALIDAD = {"Formación": "#1E7B45", "Representativo": "#0E4D2C", "Extensión": "#A8D5BA"}
ORDEN = ["p0_portada", "p1_resumen", "p2_disciplinas", "p3_perfil", "p4_procedencia", "p5_permanencia",
         "p6_calidad", "tt_disciplina", "dt_grupo"]


def actualizar_pages_json(activa):
    pj = os.path.join(PAGES, "pages.json")
    d = json.load(open(pj, encoding="utf-8"))
    existentes = [p for p in ORDEN if os.path.isdir(os.path.join(PAGES, p))]
    antiguas = [p for p in d["pageOrder"] if p not in ORDEN]
    d["pageOrder"] = existentes + antiguas
    d["activePageName"] = activa
    json.dump(d, open(pj, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def page_json(name, display, hidden=False, w=1280, h=720):
    p = {"$schema": PG, "name": name, "displayName": display, "displayOption": "FitToPage", "height": h, "width": w}
    if hidden:
        p["visibility"] = "HiddenInViewMode"
    return p


def estilo(size, color=INK, bold=False, family=TXT):
    st = {"fontFamily": family, "fontSize": f"{size}pt", "color": color}
    if bold:
        st["fontWeight"] = "bold"
    return st


def tarjeta(vc):
    """Contenedor tipo tarjeta (fondo blanco, borde, radio 12 y sombra suave) para un visual HTML."""
    vc["background"] = [{"properties": {"show": B(True), "color": C("#FFFFFF"), "transparency": D(0)}}]
    vc["border"] = [{"properties": {"show": B(True), "color": C(LINE), "radius": D(12), "width": D(1)}}]
    vc["dropShadow"] = [{"properties": {"show": B(True), "color": C(G900), "position": S("Outer"), "preset": S("Custom"),
                                        "shadowSpread": D(0), "shadowBlur": D(8), "shadowDistance": D(2),
                                        "angle": D(90), "transparency": D(90)}}]
    return vc


def html_tarjeta(measure, alt):
    v = html(measure, alt)
    tarjeta(v["visualContainerObjects"])
    return v


def shape_tarjeta(alt):
    """Rectángulo blanco con borde y radio 12 (fondo de la banda de filtros)."""
    return {"visualType": "shape",
            "objects": {"shape": [{"properties": {"tileShape": S("rectangleRoundedByPixel"), "rectangleRoundedCurve": I(12)}}],
                        "fill": [{"properties": {"show": B(True), "fillColor": C("#FFFFFF"), "transparency": D(0)}, "selector": {"id": "default"}}],
                        "outline": [{"properties": {"show": B(True), "lineColor": C(LINE), "weight": D(1)}, "selector": {"id": "default"}}]},
            "visualContainerObjects": vco(show_title=False, alt=alt, transparent=True),
            "drillFilterOtherVisuals": True}


def boton_transparente(alt, accion=None, destino=None):
    v = boton("", alt, accion=accion, destino=destino, transparente=True)
    v["objects"]["icon"] = [{"properties": {"show": B(False)}}]
    v["objects"]["fill"][2]["properties"]["fillColor"] = C(G700)
    v["objects"]["fill"][2]["properties"]["transparency"] = D(92)
    v["objects"]["fill"][3]["properties"]["fillColor"] = C(G700)
    v["objects"]["fill"][3]["properties"]["transparency"] = D(85)
    v["objects"]["shape"] = [{"properties": {"roundEdge": D(10)}, "selector": {"id": "default"}}]
    return v


# ---------------------------------------------------------------- estructura común v3
def estructura(p, encabezado, filtros=True):
    v = []
    v.append(container(f"{p}_lat_fondo", 0, 0, 176, 720, 0, 900, shape(G900, alt="Barra lateral")))
    v.append(container(f"{p}_lat_logo", 24, 20, 128, 96, 10, 901,
                       image(LOGO_BLANCO, "logo_uniamazonia_blanco.png", "Logo de la Universidad de la Amazonia")))
    v.append(container(f"{p}_lat_linea", 24, 128, 128, 1, 10, 902, shape("#FFFFFF", transparency=75, alt="Separador")))
    nav = page_navigator("Navegación entre las páginas del tablero")
    nav["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(7), "columnCount": D(1), "cellPadding": D(6)}}]
    v.append(container(f"{p}_lat_nav", 12, 144, 152, 280, 20, 1, nav))
    v.append(container(f"{p}_lat_pie", 16, 664, 152, 40, 10, 903, textbox(
        [[("Bienestar Universitario", estilo(8, "#FFFFFF", family=TXT_B))],
         [("Área de Arte y Cultura", estilo(8, "#B9D7C4"))]],
        alt="Bienestar Universitario, Área de Arte y Cultura")))
    v.append(container(f"{p}_enc", 188, 6, 860, 60, 10, 2, html(encabezado, "Título de la página y hallazgo principal")))
    v.append(container(f"{p}_enc_fecha", 1068, 16, 200, 38, 10, 3, html("HTML Fecha Corte", "Semestres con datos")))
    if filtros:
        # Fondo (HTML Banda Filtros): tarjeta, contenedor del semestre, íconos, etiquetas y botón Limpiar dibujados
        v.append(container(f"{p}_fil_banda", 188, 72, 1080, 52, 1, 904, html(
            "HTML Banda Filtros", "Banda de filtros: íconos y etiquetas de semestre, disciplina, modalidad, estamento y facultad")))
        sem = slicer_botones("Dim_Calendario", "periodo_selector", None, "Segmentador de semestre",
                             default=["Último semestre"], sync="semestre")
        # Dinámico: "Último semestre" primero, 2 botones visibles y flechas para los semestres anteriores
        sem["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(1), "columnCount": D(2), "cellPadding": D(3)}}]
        sem["objects"]["fillCustom"] = [
            {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(100)}, "selector": {"id": "default"}},
            {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(20)}, "selector": {"id": "interaction:hover"}},
            {"properties": {"fillColor": C(G900), "transparency": D(0)}, "selector": {"id": "selection:selected"}}]
        sem["objects"]["outline"] = [{"properties": {"show": B(False)}, "selector": {"id": "default"}},
                                     {"properties": {"show": B(False)}, "selector": {"id": "interaction:hover"}}]
        sem["objects"]["overFlow"] = [{"properties": {"overFlowDirection": D(1), "overFlowStyle": D(0)}}]
        sem["objects"]["value"] = [{"properties": {"fontFamily": S(TXT_B), "fontSize": D(10)}}]
        sem["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
        sem["query"]["sortDefinition"] = {"sort": [sort_col("Dim_Calendario", "periodo_selector", "Descending")]}
        flt_datos = {"Version": 2, "From": [{"Name": "s", "Entity": "Dim_Calendario", "Type": 0}],
                     "Where": [{"Condition": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "s"}}, "Property": "periodo_con_datos"}}],
                                                     "Values": [[{"Literal": {"Value": "true"}}]]}}}]}
        v.append(container(f"{p}_fil_semestre", 199, 83, 262, 30, 20, 4, sem,
                           filters=filter_config(fc_categorica("f_con_datos", "Dim_Calendario", "periodo_con_datos", flt_datos))))
        for i, (ent, prop, head, sync) in enumerate([
                ("Dim_Oferta", "disciplina", "Disciplina", "disciplina"),
                ("Dim_Oferta", "modalidad", "Modalidad", "modalidad"),
                ("Dim_Persona", "comunidad", "Estamento", "estamento"),
                ("Dim_Programa", "facultad_etiqueta", "Facultad", "facultad")]):
            dd = slicer_dropdown(ent, prop, head, sync, f"Segmentador de {head.lower()}")
            dd["objects"]["header"] = [{"properties": {"show": B(False)}}]
            dd["objects"]["items"] = [{"properties": {"fontColor": C(INK), "fontFamily": S(TXT_B), "textSize": D(10),
                                                      "background": C("#FFFFFF"), "outlineStyle": D(0), "padding": D(4)}}]
            dd["objects"]["dropdown"] = [{"properties": {"borderColor": C("#FFFFFF"), "iconColor": C(MUTED), "borderRadius": D(8)}}]
            dd["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
            v.append(container(f"{p}_fil_{sync}", 505 + 185 * i, 90, 144, 28, 20, 5 + i, dd))
        # Botón Limpiar: el fondo dibuja el botón redondo con el ícono; encima va el botón transparente
        lim = boton_transparente("Botón para limpiar los filtros", accion="ClearAllSlicers")
        lim["objects"]["shape"] = [{"properties": {"roundEdge": D(10)}, "selector": {"id": "default"}}]
        v.append(container(f"{p}_fil_limpiar", 1220, 80, 36, 36, 25, 9, lim))
    return v


# ---------------------------------------------------------------- página 1
def p1():
    v = estructura("p1", "HTML Encabezado Resumen")
    v.append(container("p1_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Resumen", "Indicadores: personas, inscripciones, acumulado del año y continuidad")))

    # Inscripciones por disciplina: semestre anterior (gris) frente al elegido (verde)
    rA = "Fact_Inscripciones.Inscripciones Semestre Anterior"
    rB = "Fact_Inscripciones.Total Inscripciones"
    q = {"Category": role(pc("Dim_Oferta", "disciplina", active=True, display="Disciplina")),
         "Y": role(pm("Inscripciones Semestre Anterior", display="Semestre anterior"),
                   pm("Total Inscripciones", display="Semestre elegido"))}
    # Dinámico: el color del semestre elegido sale de la medida Color Disciplina (fx), no de selectores por nombre
    objs = {"dataPoint": [{"properties": {"fill": C("#C5D0CA")}, "selector": sel_meta(rA)},
                          {"properties": {"fill": C(G700)}, "selector": sel_meta(rB)}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}},
                       {"properties": {"showSeries": B(False)}, "selector": sel_meta(rA)}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(22)}}]}
    v.append(container("p1_disciplinas", 188, 260, 532, 220, 30, 21, chart(
        "clusteredBarChart", q, objs,
        vco(title="Inscripciones por disciplina", tooltip_page="tt_disciplina",
            alt="Barras: inscripciones de cada disciplina en el semestre elegido (verde) frente al semestre anterior (gris)"),
        sort=[sort_meas("Total Inscripciones")])))

    v.append(container("p1_tiempo", 732, 260, 536, 220, 30, 22, html_tarjeta(
        "HTML Tiempo Resumen",
        "Inteligencia de tiempo: inscripciones por semestre, acumulado del año, variación frente al semestre anterior y al mismo semestre del año anterior")))
    v.append(container("p1_procedencia", 188, 492, 352, 216, 30, 23, html_tarjeta(
        "HTML Procedencia Resumen", "Procedencia de las inscripciones: Florencia, resto del Caquetá y fuera del Caquetá")))

    q = {"Category": role(pc("Eje_Periodo", "periodo_nombre", active=True, display="Semestre")),
         "Series": role(pc("Dim_Oferta", "modalidad", display="Modalidad")),
         "Y": role(pm("Inscripciones (serie)", display="Inscripciones"))}
    objs = {"dataPoint": colores_por_valor("Dim_Oferta", "modalidad", COLORES_MODALIDAD),
            "labels": [{"properties": {"show": B(True), "color": C("#FFFFFF"), "fontSize": D(9), "fontFamily": S(TIT),
                                       "labelPrecision": I(0)}}],
            "legend": [{"properties": {"show": B(True), "position": S("Top")}}]}
    v.append(container("p1_modalidad", 552, 492, 352, 216, 30, 24, chart(
        "hundredPercentStackedColumnChart", q, objs,
        vco(title="Modalidad",
            alt="Columnas al 100 %: participación de Formación, Representativo y Extensión en cada semestre"),
        sort=[sort_col("Eje_Periodo", "periodo_nombre")])))

    v.append(container("p1_flujo", 916, 492, 352, 216, 30, 25, html_tarjeta(
        "HTML Flujo Personas", "Personas que volvieron, que no volvieron y nuevas frente al semestre anterior")))

    return write_page(PAGES, "p1_resumen", page_json("p1_resumen", "Resumen"), v)


# ---------------------------------------------------------------- página 2
def p2():
    v = estructura("p2", "HTML Encabezado Disciplinas")
    v.append(container("p2_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Disciplinas", "Indicadores: inscripciones, grupos activos, personas en varias disciplinas y disciplinas con datos")))
    v.append(container("p2_mancuerna", 188, 260, 532, 220, 30, 21, html_tarjeta(
        "HTML Mancuerna Disciplinas", "Cambio de inscripciones por disciplina frente al semestre anterior, con estado")))

    # Matriz de oferta: columnas fijas (no crecen con los semestres)
    rV = "Fact_Inscripciones.% Var Inscripciones vs Semestre Anterior"
    q = {"Rows": role(pc("Dim_Oferta", "disciplina", active=True, display="Disciplina"),
                      pc("Dim_Oferta", "modalidad", display="Modalidad"),
                      pc("Dim_Oferta", "grupo_artistico", display="Grupo")),
         "Values": role(pm("Inscripciones Semestre Anterior", display="Anterior"),
                        pm("Total Inscripciones", display="Actual"),
                        pm("% Var Inscripciones vs Semestre Anterior", display="Var."),
                        pm("% Continuidad", display="Continuidad"))}
    objs = {"values": [{"properties": {"fontColor": {"solid": {"color": M("Color Var Inscripciones")}}},
                        "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}], "metadata": rV}}],
            "columnHeaders": [{"properties": {"fontFamily": S(TXT_B), "fontSize": D(9), "fontColor": C(INK2)}}],
            "rowHeaders": [{"properties": {"fontSize": D(9)}}]}
    v.append(container("p2_matriz", 732, 260, 536, 220, 30, 22, chart(
        "pivotTable", q, objs,
        vco(title="Oferta por grupo",
            alt="Matriz: inscripciones del semestre anterior y actual, variación y continuidad por disciplina, modalidad y grupo"),
        sort=[sort_meas("Total Inscripciones")])))

    # Inscripciones por disciplina en el tiempo (Eje_Periodo: no lo recorta el segmentador y crece con los semestres)
    q = {"Category": role(pc("Eje_Periodo", "periodo_nombre", active=True, display="Semestre")),
         "Series": role(pc("Dim_Oferta", "disciplina", display="Disciplina")),
         "Y": role(pm("Inscripciones (serie)", display="Inscripciones"))}
    objs = {"dataPoint": colores_por_valor("Dim_Oferta", "disciplina", COLORES_DISCIPLINA),
            "lineStyles": [{"properties": {"strokeWidth": D(2.5), "showMarker": B(True), "markerSize": D(6)}}],
            "labels": [{"properties": {"show": B(False)}}],
            "legend": [{"properties": {"show": B(True), "position": S("Top")}}],
            "valueAxis": [{"properties": {"show": B(True), "gridlineShow": B(True), "fontSize": D(8)}}]}
    v.append(container("p2_tendencia", 188, 492, 532, 216, 30, 23, chart(
        "lineChart", q, objs,
        vco(title="Inscripciones por disciplina en el tiempo",
            alt="Líneas: inscripciones de cada disciplina en todos los semestres con datos"),
        sort=[sort_col("Eje_Periodo", "periodo_nombre")])))

    # Disciplinas según la métrica elegida (parámetro de campo) con color por disciplina
    param = {"parameterExpr": {"Column": {"Expression": {"SourceRef": {"Entity": "Param_Metrica"}}, "Property": "Param_Metrica"}},
             "index": 0, "length": 1}
    q = {"Category": role(pc("Dim_Oferta", "disciplina", active=True, display="Disciplina")),
         "Y": role(pm("Total Inscripciones"), field_parameters=[param])}
    objs = {"dataPoint": [{"properties": {"fill": {"solid": {"color": M("Color Disciplina")}}},
                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(30)}}]}
    v.append(container("p2_metrica", 732, 492, 536, 216, 30, 25, chart(
        "clusteredBarChart", q, objs,
        vco(title="Disciplinas según", tooltip_page="tt_disciplina",
            alt="Barras por disciplina según la métrica elegida: inscripciones, personas o porcentaje de continuidad"),
        sort=[sort_meas("Total Inscripciones")])))
    sel = slicer_botones("Param_Metrica", "Param_Metrica", None, "Selector de métrica", default=["Inscripciones"])
    sel["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(1), "columnCount": D(3), "cellPadding": D(3)}}]
    sel["objects"]["value"] = [{"properties": {"fontFamily": S(TXT_B), "fontSize": D(9)}}]
    sel["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
    v.append(container("p2_metrica_sel", 900, 500, 356, 28, 40, 24, sel))

    return write_page(PAGES, "p2_disciplinas", page_json("p2_disciplinas", "Disciplinas y grupos"), v)


# ---------------------------------------------------------------- página 3
def p3():
    v = estructura("p3", "HTML Encabezado Perfil")
    v.append(container("p3_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Perfil", "Indicadores de perfil: mujeres, estudiantes, programa social, víctimas y edad promedio, con cambio en pp")))

    # Pirámide de edad y sexo (barras superpuestas: hombres en negativo, mujeres en positivo)
    rH = "Fact_Inscripciones.Pirámide Hombres"
    rM = "Fact_Inscripciones.Pirámide Mujeres"
    q = {"Category": role(pc("Fact_Inscripciones", "rango_edad", active=True, display="Edad")),
         "Y": role(pm("Pirámide Hombres", display="Hombres"), pm("Pirámide Mujeres", display="Mujeres"))}
    objs = {"dataPoint": [{"properties": {"fill": C("#5B7F95")}, "selector": sel_meta(rH)},
                          {"properties": {"fill": C(G700)}, "selector": sel_meta(rM)}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(8), "fontFamily": S(TIT), "color": C("#FFFFFF")}}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(18)}}]}
    v.append(container("p3_piramide", 188, 260, 352, 220, 30, 21, chart(
        "barChart", q, objs,
        vco(title="Edad y sexo",
            alt="Pirámide: porcentaje de personas por rango de edad, hombres a la izquierda y mujeres a la derecha; grupos de menos de 5 ocultos"),
        sort=[sort_col("Fact_Inscripciones", "rango_edad", "Descending")]),
        filters=filter_config(fc_categorica("f_sin_dato_edad", "Fact_Inscripciones", "rango_edad",
                                            filtro_not_in("Fact_Inscripciones", "rango_edad", ["Sin dato"])))))

    # Ver por (parámetro de campo) con barras protegidas (menos de 5 personas no se muestran)
    param = {"parameterExpr": {"Column": {"Expression": {"SourceRef": {"Entity": "Param_VerPor"}}, "Property": "Param_VerPor"}},
             "index": 0, "length": 1}
    q = {"Category": role(pc("Dim_Programa", "facultad_corta", active=True), field_parameters=[param]),
         "Y": role(pm("Personas (protegido)", display="Personas"))}
    objs = {"dataPoint": [{"properties": {"fill": C(G700)}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_verpor", 552, 260, 352, 220, 30, 23, chart(
        "clusteredBarChart", q, objs,
        vco(title="Ver por", alt="Barras: personas según el campo elegido en Ver por; grupos de menos de 5 ocultos"),
        sort=[sort_meas("Personas (protegido)")])))
    v[-1]["visual"]["visualContainerObjects"]["padding"] = [{"properties": {"top": D(4), "bottom": D(6), "left": D(120), "right": D(8)}}]
    sel = slicer_botones("Param_VerPor", "Param_VerPor", None, "Selector de Ver por", default=["Facultad"])
    sel["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(6), "columnCount": D(1), "cellPadding": D(3)}}]
    sel["objects"]["value"] = [{"properties": {"fontFamily": S(TXT_B), "fontSize": D(8)}}]
    sel["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
    v.append(container("p3_verpor_sel", 562, 296, 112, 174, 40, 22, sel))

    # Cambio de participación por facultad (pp), color por signo (una sola medida: el color por medida sí aplica)
    q = {"Category": role(pc("Dim_Programa", "facultad_corta", active=True, display="Facultad")),
         "Y": role(pm("Cambio Participación Facultad (pp)", display="Cambio (pp)"))}
    objs = {"dataPoint": [{"properties": {"fill": {"solid": {"color": M("Color Cambio pp")}}},
                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK),
                                       "enableBackground": B(True), "backgroundColor": C("#FFFFFF"),
                                       "backgroundTransparency": D(15)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_facultad", 916, 260, 352, 220, 30, 24, chart(
        "clusteredBarChart", q, objs,
        vco(title="Cambio por facultad (pp)",
            alt="Barras divergentes: cambio en puntos porcentuales de la participación de cada facultad frente al semestre anterior"),
        sort=[sort_meas("Cambio Participación Facultad (pp)")]),
        filters=filter_config(fc_categorica("f_solo_facultades", "Dim_Programa", "facultad_etiqueta",
                                            filtro_not_in("Dim_Programa", "facultad_etiqueta",
                                                          ["No aplica (no estudiante)", "Por confirmar"])))))

    v.append(container("p3_programas", 188, 492, 532, 216, 30, 25, html_tarjeta(
        "HTML Mancuerna Programas", "Programas sociales: porcentaje de personas por programa, semestre anterior frente al actual")))
    v.append(container("p3_tiempo", 732, 492, 536, 216, 30, 26, html_tarjeta(
        "HTML Perfil Tiempo", "Perfil en el tiempo: evolución por semestre de mujeres, estudiantes, programa social, víctimas y edad")))

    return write_page(PAGES, "p3_perfil", page_json("p3_perfil", "Perfil"), v)


# ---------------------------------------------------------------- página 4
COLORES_PROCEDENCIA = {"Florencia": "#0E4D2C", "Resto del Caquetá": "#4FA374", "Fuera del Caquetá": "#A8D5BA",
                       "Por confirmar": "#C5D0CA"}


def p4():
    v = estructura("p4", "HTML Encabezado Procedencia")
    v.append(container("p4_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Procedencia", "Indicadores de procedencia: fuera de Florencia, fuera del Caquetá, municipios y departamentos")))

    # Mapa de burbujas (solo registros con municipio preciso)
    q = {"Category": role(pc("Dim_Ubicacion", "ubicacion_mapa", active=True, display="Lugar")),
         "Size": role(pm("Inscripciones Mapa", display="Inscripciones"))}
    objs = {"mapControls": [{"properties": {"autoZoom": B(True), "showStylePicker": B(False), "showSelectionControl": B(False),
                                            "showNavigationControls": B(True), "showLabels": B(True)}}],
            "bubbleLayer": [{"properties": {"fillColor": C(G700), "borderShow": B(True), "strokeColor": C("#FFFFFF"),
                                            "bubbleStrokeWidth": D(1.5), "minBubbleRadius": D(5), "maxRadius": D(28)}}],
            "legend": [{"properties": {"show": B(False)}}]}
    v.append(container("p4_mapa", 188, 260, 532, 448, 30, 21, chart(
        "azureMap", q, objs,
        vco(title="Mapa de procedencia", subtitle_measure="Texto Mapa Excluidos",
            alt="Mapa de burbujas: inscripciones por municipio de procedencia; las que no tienen municipio preciso no se dibujan"))))

    # Procedencia por semestre (barras al 100 % sobre Eje_Periodo: crece con los semestres)
    v.append(container("p4_semestre", 732, 260, 536, 180, 30, 22, html_tarjeta(
        "HTML Procedencia Semestres",
        "Barras al 100 %: inscripciones de cada semestre por procedencia (Florencia, resto del Caquetá, fuera del Caquetá)")))

    # Principales municipios fuera de Florencia: semestre anterior (gris) frente al elegido (verde)
    rA = "Fact_Inscripciones.% de Fuera por Municipio Anterior"
    rB = "Fact_Inscripciones.% de Fuera por Municipio"
    q = {"Category": role(pc("Dim_Ubicacion", "municipio", active=True, display="Municipio")),
         "Y": role(pm("% de Fuera por Municipio Anterior", display="Semestre anterior"),
                   pm("% de Fuera por Municipio", display="Semestre elegido"))}
    objs = {"dataPoint": [{"properties": {"fill": C("#C5D0CA")}, "selector": sel_meta(rA)},
                          {"properties": {"fill": C(G700)}, "selector": sel_meta(rB)}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}},
                       {"properties": {"showSeries": B(False)}, "selector": sel_meta(rA)}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(22)}}]}
    solo_municipios = {"Version": 2, "From": [{"Name": "s", "Entity": "Dim_Ubicacion", "Type": 0}],
                       "Where": [{"Condition": {"In": {"Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "s"}}, "Property": "es_municipio"}}],
                                                       "Values": [[{"Literal": {"Value": "true"}}]]}}}]}
    v.append(container("p4_municipios", 732, 452, 536, 256, 30, 23, chart(
        "clusteredBarChart", q, objs,
        vco(title="Principales municipios fuera de Florencia",
            alt="Barras: los 6 municipios con más inscripciones fuera de Florencia, % del semestre elegido frente al anterior"),
        sort=[sort_meas("% de Fuera por Municipio")]),
        filters=filter_config(fc_topn("f_top6", "Dim_Ubicacion", "municipio", 6, "% de Fuera por Municipio"),
                              fc_categorica("f_es_municipio", "Dim_Ubicacion", "es_municipio", solo_municipios))))

    return write_page(PAGES, "p4_procedencia", page_json("p4_procedencia", "Procedencia"), v)


# ---------------------------------------------------------------- página 5
def p5():
    v = estructura("p5", "HTML Encabezado Permanencia")
    v.append(container("p5_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Permanencia", "Indicadores de permanencia: volvieron, no volvieron, nuevas y progresión de formación a representativo")))

    # Volvieron y nuevas por semestre (Eje_Periodo: crece con los semestres), con el % que volvió sobre cada columna
    v.append(container("p5_semestre", 188, 260, 532, 220, 30, 21, html_tarjeta(
        "HTML Semestres Permanencia",
        "Columnas por semestre: personas que volvieron del semestre anterior y nuevas, con el % que volvió")))

    v.append(container("p5_disciplinas", 732, 260, 536, 220, 30, 22, html_tarjeta(
        "HTML Continuidad Disciplinas", "Continuidad por disciplina frente al promedio, con la base de cada disciplina")))

    # Continuidad por grupo artístico: base de cada grupo y los que no tuvieron inscripciones en el semestre aparte
    v.append(container("p5_grupos", 188, 492, 532, 216, 30, 23, html_tarjeta(
        "HTML Continuidad Grupos",
        "Continuidad por grupo artístico con base de 5 o más, frente al promedio; grupos sin inscripciones en el semestre al final")))

    v.append(container("p5_modalidades", 732, 492, 536, 216, 30, 24, html_tarjeta(
        "HTML Movimiento Modalidades",
        "Matriz: personas de cada modalidad del semestre anterior según su modalidad en el semestre actual, y las que no volvieron")))

    return write_page(PAGES, "p5_permanencia", page_json("p5_permanencia", "Permanencia"), v)


# ---------------------------------------------------------------- página 6
def p6():
    v = estructura("p6", "HTML Encabezado Calidad")
    v.append(container("p6_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Calidad", "Indicadores de calidad: inscripciones y archivos, inscripciones completas, con corrección y fuera del catálogo")))
    v.append(container("p6_embudo", 188, 260, 532, 220, 30, 21, html_tarjeta(
        "HTML Embudo Calidad", "Del archivo al dato: archivos, inscripciones, personas e inscripciones completas, con el inventario del corte")))
    v.append(container("p6_correcciones", 732, 260, 536, 220, 30, 22, html_tarjeta(
        "HTML Correcciones", "Barras: inscripciones con cada corrección automática del ETL, con su porcentaje")))
    v.append(container("p6_cobertura", 188, 492, 532, 216, 30, 23, html_tarjeta(
        "HTML Cobertura Catálogos", "Medidores de cobertura de catálogos y campos clave, y los valores que no están en los catálogos")))
    v.append(container("p6_metodo", 732, 492, 536, 216, 30, 24, html(
        "HTML Método Calidad", "Método: fuentes, privacidad, limitaciones y cómo actualizar")))
    return write_page(PAGES, "p6_calidad", page_json("p6_calidad", "Calidad y método"), v)


# ---------------------------------------------------------------- portada e información sobre herramientas
PAGINAS_INICIO = [("p1_resumen", "Resumen", 480, 112), ("p2_disciplinas", "Disciplinas y grupos", 868, 112),
                  ("p3_perfil", "Perfil", 480, 312), ("p4_procedencia", "Procedencia", 868, 312),
                  ("p5_permanencia", "Permanencia", 480, 512), ("p6_calidad", "Calidad y método", 868, 512)]


def p0():
    v = [container("p0_fondo", 0, 0, 1280, 720, 0, 900, html(
        "HTML Inicio", "Portada: título del tablero y seis tarjetas con la cifra principal de cada página")),
         container("p0_logo", 48, 44, 150, 112, 10, 901,
                   image(LOGO_BLANCO, "logo_uniamazonia_blanco.png", "Logo de la Universidad de la Amazonia"))]
    for i, (dest, nombre, x, y) in enumerate(PAGINAS_INICIO):
        b = boton_transparente(f"Ir a la página {nombre}", accion="PageNavigation", destino=dest)
        b["objects"]["shape"] = [{"properties": {"roundEdge": D(14)}, "selector": {"id": "default"}}]
        v.append(container(f"p0_ir_{dest}", x, y, 372, 184, 20, 1 + i, b))
    return write_page(PAGES, "p0_portada", page_json("p0_portada", "Inicio"), v)


def tt_disciplina():
    pg = page_json("tt_disciplina", "Tooltip disciplina", hidden=True, w=320, h=240)
    pg["type"] = "Tooltip"
    pg["pageBinding"] = {"name": "tt_disciplina_binding", "type": "Tooltip"}
    v = [container("tt_contenido", 0, 0, 320, 240, 0, 1, html(
        "HTML Tooltip Disciplina", "Detalle de la disciplina: personas, inscripciones, variación y columnas por semestre"))]
    return write_page(PAGES, "tt_disciplina", pg, v)


if __name__ == "__main__":
    hechas = []
    for pg in sys.argv[2:]:
        hechas.append(f"{pg}: {globals()[pg]()} visuales")
    actualizar_pages_json("p0_portada" if os.path.isdir(os.path.join(PAGES, "p0_portada")) else "p1_resumen")
    print("; ".join(hechas))
