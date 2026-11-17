# -*- coding: utf-8 -*-
"""Agrega la página 3 (Perfil) a build3.py y cambia el árbol de P2 por una serie por disciplina."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P2: el árbol de descomposición no cabe en 216 px; se reemplaza por la serie por disciplina (crece con los semestres)
ini = s.index('    # Árbol de descomposición')
fin = s.index('    # Disciplinas según la métrica elegida')
s = s[:ini] + '''    # Inscripciones por disciplina en el tiempo (Eje_Periodo: no lo recorta el segmentador y crece con los semestres)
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

''' + s[fin:]

rep('''COLORES_MODALIDAD = {''', '''COLORES_DISCIPLINA = {"Música": "#14663A", "Danza Folclórica": "#C98A1B", "Salsa y Bachata": "#E8806A",
                      "Danza Urbana": "#3A78C2", "Teatro": "#7A3E9E"}
COLORES_MODALIDAD = {''')

P3 = '''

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
            "layout": [{"properties": {"clusteredGapOverlaps": D(100)}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(8), "fontFamily": S(NUM), "color": C(INK2)}}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(18)}}]}
    v.append(container("p3_piramide", 188, 260, 352, 220, 30, 21, chart(
        "clusteredBarChart", q, objs,
        vco(title="Edad y sexo",
            alt="Pirámide: porcentaje de personas por rango de edad, hombres a la izquierda y mujeres a la derecha; grupos de menos de 5 ocultos"),
        sort=[sort_col("Fact_Inscripciones", "rango_edad", "Descending")]),
        filters=filter_config(fc_categorica("f_sin_dato_edad", "Fact_Inscripciones", "rango_edad",
                                            filtro_not_in("Fact_Inscripciones", "rango_edad", ["Sin dato"])))))

    # Ver por (parámetro de campo) con barras protegidas (menos de 5 personas no se muestran)
    param = {"parameterExpr": {"Column": {"Expression": {"SourceRef": {"Entity": "Param_VerPor"}}, "Property": "Param_VerPor"}},
             "index": 0, "length": 1}
    q = {"Category": role(pc("Dim_Programa", "facultad_etiqueta", active=True), field_parameters=[param]),
         "Y": role(pm("Personas (protegido)", display="Personas"))}
    objs = {"dataPoint": [{"properties": {"fill": C(G700)}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_verpor", 552, 260, 352, 220, 30, 23, chart(
        "clusteredBarChart", q, objs,
        vco(title="Ver por", alt="Barras: personas según el campo elegido en Ver por; grupos de menos de 5 ocultos"),
        sort=[sort_meas("Personas (protegido)")])))
    sel = slicer_dropdown("Param_VerPor", "Param_VerPor", "Ver por", "verpor_p3", "Selector de Ver por")
    sel["objects"]["header"] = [{"properties": {"show": B(False)}}]
    sel["objects"]["selection"] = [{"properties": {"singleSelect": B(True), "strictSingleSelect": B(True)}}]
    sel["objects"]["general"] = [{"properties": {"filter": {"filter": filtro_in("Param_VerPor", "Param_VerPor", ["Facultad"])}}}]
    del sel["syncGroup"]
    v.append(container("p3_verpor_sel", 680, 266, 214, 30, 40, 22, sel))

    # Cambio de participación por facultad (pp), color por signo (una sola medida: el color por medida sí aplica)
    q = {"Category": role(pc("Dim_Programa", "facultad_corta", active=True, display="Facultad")),
         "Y": role(pm("Cambio Participación Facultad (pp)", display="Cambio (pp)"))}
    objs = {"dataPoint": [{"properties": {"fill": {"solid": {"color": M("Color Cambio pp")}}},
                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_facultad", 916, 260, 352, 220, 30, 24, chart(
        "clusteredBarChart", q, objs,
        vco(title="Cambio por facultad (pp)",
            alt="Barras divergentes: cambio en puntos porcentuales de la participación de cada facultad frente al semestre anterior"),
        sort=[sort_meas("Cambio Participación Facultad (pp)")])))

    v.append(container("p3_programas", 188, 492, 532, 216, 30, 25, html_tarjeta(
        "HTML Mancuerna Programas", "Programas sociales: porcentaje de personas por programa, semestre anterior frente al actual")))
    v.append(container("p3_tiempo", 732, 492, 536, 216, 30, 26, html_tarjeta(
        "HTML Perfil Tiempo", "Perfil en el tiempo: evolución por semestre de mujeres, estudiantes, programa social, víctimas y edad")))

    return write_page(PAGES, "p3_perfil", page_json("p3_perfil", "Perfil"), v)
'''
rep('''

if __name__ == "__main__":''', P3 + '''

if __name__ == "__main__":''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
