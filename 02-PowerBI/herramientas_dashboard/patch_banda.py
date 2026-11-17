# -*- coding: utf-8 -*-
"""Banda de filtros opción C: fondo HTML (íconos y etiquetas) y segmentadores nativos transparentes encima."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


rep('''        v.append(container(f"{p}_fil_banda", 188, 72, 1080, 52, 1, 904, shape_tarjeta("Banda de filtros")))''',
    '''        # Fondo (HTML Banda Filtros): tarjeta, contenedor del semestre, íconos, etiquetas y botón Limpiar dibujados
        v.append(container(f"{p}_fil_banda", 188, 72, 1080, 52, 1, 904, html(
            "HTML Banda Filtros", "Banda de filtros: íconos y etiquetas de semestre, disciplina, modalidad, estamento y facultad")))''')

# Semestre: control segmentado (botones sin fondo ni borde; el elegido en verde oscuro)
rep('''        sem["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(1), "columnCount": D(2), "cellPadding": D(4)}}]''',
    '''        sem["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(1), "columnCount": D(2), "cellPadding": D(3)}}]
        sem["objects"]["fillCustom"] = [
            {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(100)}, "selector": {"id": "default"}},
            {"properties": {"fillColor": C("#FFFFFF"), "transparency": D(20)}, "selector": {"id": "interaction:hover"}},
            {"properties": {"fillColor": C(G900), "transparency": D(0)}, "selector": {"id": "selection:selected"}}]
        sem["objects"]["outline"] = [{"properties": {"show": B(False)}, "selector": {"id": "default"}},
                                     {"properties": {"show": B(False)}, "selector": {"id": "interaction:hover"}}]''')
rep('''        v.append(container(f"{p}_fil_semestre", 196, 80, 268, 36, 20, 4, sem,''',
    '''        v.append(container(f"{p}_fil_semestre", 199, 83, 262, 30, 20, 4, sem,''')

# Desplegables: sin encabezado ni borde, valor en semibold; la etiqueta y el ícono los pone el fondo
rep('''            v.append(container(f"{p}_fil_{sync}", 476 + 178 * i, 74, 170, 48, 20, 5 + i,
                               slicer_dropdown(ent, prop, head, sync, f"Segmentador de {head.lower()}")))''',
    '''            dd = slicer_dropdown(ent, prop, head, sync, f"Segmentador de {head.lower()}")
            dd["objects"]["header"] = [{"properties": {"show": B(False)}}]
            dd["objects"]["items"] = [{"properties": {"fontColor": C(INK), "fontFamily": S(TXT_B), "textSize": D(10),
                                                      "background": C("#FFFFFF"), "outlineStyle": D(0), "padding": D(4)}}]
            dd["objects"]["dropdown"] = [{"properties": {"borderColor": C("#FFFFFF"), "iconColor": C(MUTED), "borderRadius": D(8)}}]
            dd["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
            v.append(container(f"{p}_fil_{sync}", 514 + 185 * i, 93, 135, 28, 20, 5 + i, dd))''')

# Limpiar: el botón redondo lo dibuja el fondo; encima solo el botón transparente
i = s.index('''        # Botón Limpiar: etiqueta (cuadro de texto con borde) + botón transparente encima''')
j = s.index('''    return v''', i)
s = s[:i] + '''        # Botón Limpiar: el fondo dibuja el botón redondo con el ícono; encima va el botón transparente
        lim = boton_transparente("Botón para limpiar los filtros")
        lim["objects"]["shape"] = [{"properties": {"roundEdge": D(10)}, "selector": {"id": "default"}}]
        v.append(container(f"{p}_fil_limpiar", 1220, 80, 36, 36, 25, 9, lim))
''' + s[j:]

open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
