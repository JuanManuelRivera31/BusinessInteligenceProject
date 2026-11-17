# -*- coding: utf-8 -*-
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


P5 = '''

# ---------------------------------------------------------------- página 5
def p5():
    v = estructura("p5", "HTML Encabezado Permanencia")
    v.append(container("p5_kpi", 188, 136, 1080, 117, 30, 20, html(
        "HTML KPI Permanencia", "Indicadores de permanencia: volvieron, no volvieron, nuevas y progresión de formación a representativo")))

    # Volvieron y nuevas por semestre (Eje_Periodo: crece con los semestres) con la línea de % de continuidad
    rV = "Fact_Inscripciones.Personas que Continúan (serie)"
    rN = "Fact_Inscripciones.Personas Nuevas (serie)"
    rS = "Fact_Inscripciones.Personas sin Semestre Previo (serie)"
    rP = "Fact_Inscripciones.% Continuidad (serie)"
    q = {"Category": role(pc("Eje_Periodo", "periodo_nombre", active=True, display="Semestre")),
         "Y": role(pm("Personas que Continúan (serie)", display="Volvieron"),
                   pm("Personas Nuevas (serie)", display="Nuevas"),
                   pm("Personas sin Semestre Previo (serie)", display="Sin semestre previo")),
         "Y2": role(pm("% Continuidad (serie)", display="% que volvió"))}
    objs = {"dataPoint": [{"properties": {"fill": C(G700)}, "selector": sel_meta(rV)},
                          {"properties": {"fill": C("#C98A1B")}, "selector": sel_meta(rN)},
                          {"properties": {"fill": C("#C5D0CA")}, "selector": sel_meta(rS)},
                          {"properties": {"fill": C(INK)}, "selector": sel_meta(rP)}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C("#FFFFFF")}},
                       {"properties": {"color": C(INK)}, "selector": sel_meta(rS)},
                       {"properties": {"color": C(INK), "fontSize": D(10)}, "selector": sel_meta(rP)}],
            "lineStyles": [{"properties": {"strokeWidth": D(2.5), "showMarker": B(True), "markerSize": D(6)}}],
            "valueAxis": [{"properties": {"show": B(False), "secShow": B(False), "gridlineShow": B(False)}}],
            "legend": [{"properties": {"show": B(True), "position": S("Top")}}]}
    v.append(container("p5_semestre", 188, 260, 532, 220, 30, 21, chart(
        "lineStackedColumnComboChart", q, objs,
        vco(title="Volvieron y nuevas, por semestre",
            alt="Columnas apiladas por semestre: personas que volvieron del semestre anterior y nuevas; línea con el % que volvió"),
        sort=[sort_col("Eje_Periodo", "periodo_nombre")])))

    v.append(container("p5_disciplinas", 732, 260, 536, 220, 30, 22, html_tarjeta(
        "HTML Continuidad Disciplinas", "Continuidad por disciplina frente al promedio, con la base de cada disciplina")))

    # Continuidad por grupo artístico (una medida: el color por disciplina con fx sí aplica)
    q = {"Category": role(pc("Dim_Oferta", "grupo_artistico", active=True, display="Grupo")),
         "Y": role(pm("% Continuidad Grupo", display="% que volvió"))}
    objs = {"dataPoint": [{"properties": {"fill": {"solid": {"color": M("Color Disciplina")}}},
                           "selector": {"data": [{"dataViewWildcard": {"matchingOption": 1}}]}}],
            "labels": [{"properties": {"show": B(True), "fontSize": D(9), "fontFamily": S(TIT), "color": C(INK)}}],
            "legend": [{"properties": {"show": B(False)}}],
            "valueAxis": [{"properties": {"show": B(False), "gridlineShow": B(False)}}],
            "categoryAxis": [{"properties": {"fontSize": D(8), "innerPadding": D(22)}}]}
    v.append(container("p5_grupos", 188, 492, 532, 216, 30, 23, chart(
        "clusteredBarChart", q, objs,
        vco(title="Continuidad por grupo", subtitle_text="grupos con 5 o más personas en el semestre anterior",
            alt="Barras: % de personas de cada grupo artístico que volvieron, con el color de su disciplina; solo grupos con base de 5 o más"),
        sort=[sort_meas("% Continuidad Grupo")])))

    v.append(container("p5_modalidades", 732, 492, 536, 216, 30, 24, html_tarjeta(
        "HTML Movimiento Modalidades",
        "Matriz: personas de cada modalidad del semestre anterior según su modalidad en el semestre actual, y las que no volvieron")))

    return write_page(PAGES, "p5_permanencia", page_json("p5_permanencia", "Permanencia"), v)
'''
rep('''

if __name__ == "__main__":''', P5 + '''

if __name__ == "__main__":''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
