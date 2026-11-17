# -*- coding: utf-8 -*-
"""Capturas p3_e, p4_c, p5_b (13/11): Ver por vuelve a la versión que funcionaba; procedencia por semestre en HTML."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P3 · Ver por: igual que en p3_d (el título dinámico con el parámetro de campo daba error de clave compuesta)
rep('''"innerPadding": D(25), "maxMarginFactor": D(45)}}]}
    v.append(container("p3_verpor",''', '''"innerPadding": D(25)}}]}
    v.append(container("p3_verpor",''')
rep('''
    v[-1]["visual"]["visualContainerObjects"]["title"] = [{"properties": {"show": B(True), "text": M("Título Ver Por")}}]''', '')
rep('''    v.append(container("p3_verpor_sel", 562, 270, 112, 200, 40, 22, sel))''',
    '''    v.append(container("p3_verpor_sel", 562, 296, 112, 174, 40, 22, sel))''')

# P4 · De dónde vienen: tarjeta HTML (las barras nativas al 100 % no mostraban etiquetas)
i = s.index('''    # Procedencia por semestre (columnas al 100 % sobre Eje_Periodo: crece con los semestres)''')
j = s.index('''    # Principales municipios fuera de Florencia''')
s = s[:i] + '''    # Procedencia por semestre (barras al 100 % sobre Eje_Periodo: crece con los semestres)
    v.append(container("p4_semestre", 732, 260, 536, 180, 30, 22, html_tarjeta(
        "HTML Procedencia Semestres",
        "Barras al 100 %: inscripciones de cada semestre por procedencia (Florencia, resto del Caquetá, fuera del Caquetá)")))

''' + s[j:]

open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
