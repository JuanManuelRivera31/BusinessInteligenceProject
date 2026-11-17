# -*- coding: utf-8 -*-
"""Ajustes de las capturas p3_d, p4_b y p5_a (13/11)."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P3 · Ver por: título dinámico (Personas por facultad, por sexo...), botones alineados con el título y etiquetas más anchas
rep('''            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_verpor",''',
    '''            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25), "maxMarginFactor": D(45)}}]}
    v.append(container("p3_verpor",''')
rep('''    v[-1]["visual"]["visualContainerObjects"]["padding"] = [{"properties": {"top": D(4), "bottom": D(6), "left": D(120), "right": D(8)}}]''',
    '''    v[-1]["visual"]["visualContainerObjects"]["padding"] = [{"properties": {"top": D(4), "bottom": D(6), "left": D(120), "right": D(8)}}]
    v[-1]["visual"]["visualContainerObjects"]["title"] = [{"properties": {"show": B(True), "text": M("Título Ver Por")}}]''')
rep('''    v.append(container("p3_verpor_sel", 562, 296, 112, 174, 40, 22, sel))''',
    '''    v.append(container("p3_verpor_sel", 562, 270, 112, 200, 40, 22, sel))''')

# P3 · Cambio por facultad: etiquetas con fondo blanco (se leen sobre el verde y el rojo)
rep('''                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_facultad",''',
    '''                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK),
                                       "enableBackground": B(True), "backgroundColor": C("#FFFFFF"),
                                       "backgroundTransparency": D(15)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(25)}}]}
    v.append(container("p3_facultad",''')

# P4 · De dónde vienen: barras horizontales al 100 % (cada tramo tiene espacio para su etiqueta)
rep('''            "legend": [{"properties": {"show": B(True), "position": S("Top")}}]}
    v.append(container("p4_semestre", 732, 260, 536, 180, 30, 22, chart(
        "hundredPercentStackedColumnChart", q, objs,
        vco(title="De dónde vienen, por semestre",
            alt="Columnas al 100 %: inscripciones''',
    '''            "legend": [{"properties": {"show": B(True), "position": S("Top")}}],
            "categoryAxis": [{"properties": {"fontSize": D(9), "innerPadding": D(35)}}],
            "valueAxis": [{"properties": {"show": B(False), "gridlineShow": B(False)}}]}
    v.append(container("p4_semestre", 732, 260, 536, 180, 30, 22, chart(
        "hundredPercentStackedBarChart", q, objs,
        vco(title="De dónde vienen, por semestre",
            alt="Barras al 100 %: inscripciones''')

# P5 · Volvieron y nuevas: tarjeta HTML (columnas por semestre con el % que volvió arriba)
i = s.index('''    # Volvieron y nuevas por semestre (Eje_Periodo: crece con los semestres) con la línea de % de continuidad''')
j = s.index('''    v.append(container("p5_disciplinas"''')
s = s[:i] + '''    # Volvieron y nuevas por semestre (Eje_Periodo: crece con los semestres), con el % que volvió sobre cada columna
    v.append(container("p5_semestre", 188, 260, 532, 220, 30, 21, html_tarjeta(
        "HTML Semestres Permanencia",
        "Columnas por semestre: personas que volvieron del semestre anterior y nuevas, con el % que volvió")))

''' + s[j:]

# P5 · Continuidad por grupo: tarjeta HTML (base visible y grupos sin inscripciones aparte)
i = s.index('''    # Continuidad por grupo artístico (una medida: el color por disciplina con fx sí aplica)''')
j = s.index('''    v.append(container("p5_modalidades"''')
s = s[:i] + '''    # Continuidad por grupo artístico: base de cada grupo y los que no tuvieron inscripciones en el semestre aparte
    v.append(container("p5_grupos", 188, 492, 532, 216, 30, 23, html_tarjeta(
        "HTML Continuidad Grupos",
        "Continuidad por grupo artístico con base de 5 o más, frente al promedio; grupos sin inscripciones en el semestre al final")))

''' + s[j:]

open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
