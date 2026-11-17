# -*- coding: utf-8 -*-
"""Página 6 · Calidad y método (medidas en v3h.dax)."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


P6 = '''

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
'''
rep('''

if __name__ == "__main__":''', P6 + '''

if __name__ == "__main__":''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
