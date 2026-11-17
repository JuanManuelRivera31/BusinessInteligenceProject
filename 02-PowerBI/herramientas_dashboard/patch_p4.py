# -*- coding: utf-8 -*-
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P3: pirámide como barras apiladas (hombres negativos y mujeres positivos en la misma fila)
rep('''            "layout": [{"properties": {"clusteredGapOverlaps": D(100)}}],
''', '')
rep('''    v.append(container("p3_piramide", 188, 260, 352, 220, 30, 21, chart(
        "clusteredBarChart", q, objs,''', '''    v.append(container("p3_piramide", 188, 260, 352, 220, 30, 21, chart(
        "barChart", q, objs,''')

P4 = '''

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

    # Procedencia por semestre (columnas al 100 % sobre Eje_Periodo: crece con los semestres)
    q = {"Category": role(pc("Eje_Periodo", "periodo_nombre", active=True, display="Semestre")),
         "Series": role(pc("Dim_Ubicacion", "procedencia_grupo", display="Procedencia")),
         "Y": role(pm("Inscripciones (serie)", display="Inscripciones"))}
    etiquetas = [{"properties": {"show": B(True), "color": C("#FFFFFF"), "fontSize": D(9), "fontFamily": S(TIT),
                                 "labelPrecision": I(0)}}]
    for claro in ("Fuera del Caquetá", "Por confirmar"):
        etiquetas.append({"properties": {"color": C(INK)}, "selector": sel_val("Dim_Ubicacion", "procedencia_grupo", claro)})
    objs = {"dataPoint": colores_por_valor("Dim_Ubicacion", "procedencia_grupo", COLORES_PROCEDENCIA),
            "labels": etiquetas,
            "legend": [{"properties": {"show": B(True), "position": S("Top")}}]}
    v.append(container("p4_semestre", 732, 260, 536, 220, 30, 22, chart(
        "hundredPercentStackedColumnChart", q, objs,
        vco(title="De dónde vienen, por semestre",
            alt="Columnas al 100 %: inscripciones de cada semestre por procedencia (Florencia, resto del Caquetá, fuera del Caquetá)"),
        sort=[sort_col("Eje_Periodo", "periodo_nombre")])))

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
    v.append(container("p4_municipios", 732, 492, 536, 216, 30, 23, chart(
        "clusteredBarChart", q, objs,
        vco(title="Principales municipios fuera de Florencia",
            alt="Barras: los 8 municipios con más inscripciones fuera de Florencia, % del semestre elegido frente al anterior"),
        sort=[sort_meas("% de Fuera por Municipio")]),
        filters=filter_config(fc_topn("f_top8", "Dim_Ubicacion", "municipio", 8, "% de Fuera por Municipio"),
                              fc_categorica("f_es_municipio", "Dim_Ubicacion", "es_municipio", solo_municipios))))

    return write_page(PAGES, "p4_procedencia", page_json("p4_procedencia", "Procedencia"), v)
'''
rep('''

if __name__ == "__main__":''', P4 + '''

if __name__ == "__main__":''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
