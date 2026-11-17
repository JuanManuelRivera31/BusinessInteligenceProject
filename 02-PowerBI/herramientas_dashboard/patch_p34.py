# -*- coding: utf-8 -*-
"""Ajustes de las capturas de Perfil y Procedencia (13/11)."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P3 · pirámide: etiquetas blancas (las oscuras no se leían sobre las barras)
rep('''            "labels": [{"properties": {"show": B(True), "fontSize": D(8), "fontFamily": S(NUM), "color": C(INK2)}}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(18)}}]}
    v.append(container("p3_piramide",''',
    '''            "labels": [{"properties": {"show": B(True), "fontSize": D(8), "fontFamily": S(TIT), "color": C("#FFFFFF")}}],
            "legend": [{"properties": {"show": B(True), "position": S("TopRight")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(18)}}]}
    v.append(container("p3_piramide",''')

# P3 · Ver por: botones en columna a la izquierda y barras a la derecha con toda la altura (sin barra de desplazamiento)
rep('''    q = {"Category": role(pc("Dim_Programa", "facultad_etiqueta", active=True), field_parameters=[param]),''',
    '''    q = {"Category": role(pc("Dim_Programa", "facultad_corta", active=True), field_parameters=[param]),''')
rep('''    v[-1]["visual"]["visualContainerObjects"]["spacing"] = [{"properties": {"customizeSpacing": B(True), "spaceAbovePlotArea": D(56)}}]''',
    '''    v[-1]["visual"]["visualContainerObjects"]["padding"] = [{"properties": {"top": D(4), "bottom": D(6), "left": D(120), "right": D(8)}}]''')
rep('''    sel["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(2), "columnCount": D(3), "cellPadding": D(3)}}]''',
    '''    sel["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(6), "columnCount": D(1), "cellPadding": D(3)}}]''')
rep('''    v.append(container("p3_verpor_sel", 562, 290, 332, 46, 40, 22, sel))''',
    '''    v.append(container("p3_verpor_sel", 562, 296, 112, 174, 40, 22, sel))''')

# P4 · columnas al 100 %: etiquetas oscuras sobre fondo blanco (se leen en todos los tonos) y panel más bajo
rep('''    etiquetas = [{"properties": {"show": B(True), "color": C("#FFFFFF"), "fontSize": D(9), "fontFamily": S(TIT),
                                 "labelPrecision": I(0)}}]
    for claro in ("Fuera del Caquetá", "Por confirmar"):
        etiquetas.append({"properties": {"color": C(INK)}, "selector": sel_val("Dim_Ubicacion", "procedencia_grupo", claro)})''',
    '''    etiquetas = [{"properties": {"show": B(True), "color": C(INK), "fontSize": D(9), "fontFamily": S(TIT),
                                 "labelPrecision": I(0), "enableBackground": B(True), "backgroundColor": C("#FFFFFF"),
                                 "backgroundTransparency": D(15)}}]''')
rep('''    v.append(container("p4_semestre", 732, 260, 536, 220, 30, 22, chart(''',
    '''    v.append(container("p4_semestre", 732, 260, 536, 180, 30, 22, chart(''')

# P4 · municipios: panel más alto y 6 municipios (con 8 aparecía barra de desplazamiento)
rep('''    v.append(container("p4_municipios", 732, 492, 536, 216, 30, 23, chart(''',
    '''    v.append(container("p4_municipios", 732, 452, 536, 256, 30, 23, chart(''')
rep('''        filters=filter_config(fc_topn("f_top8", "Dim_Ubicacion", "municipio", 8, "% de Fuera por Municipio"),''',
    '''        filters=filter_config(fc_topn("f_top6", "Dim_Ubicacion", "municipio", 6, "% de Fuera por Municipio"),''')
rep('''            alt="Barras: los 8 municipios con más inscripciones fuera de Florencia''',
    '''            alt="Barras: los 6 municipios con más inscripciones fuera de Florencia''')

open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
