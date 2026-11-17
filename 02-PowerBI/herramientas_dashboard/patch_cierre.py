# -*- coding: utf-8 -*-
"""Cierre: botón Limpiar (borrar todas las segmentaciones), portada (p0) y página de tooltip de disciplina."""
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# Limpiar: acción nativa "Borrar todas las segmentaciones" (los filtros están sincronizados entre páginas)
rep('''        lim = boton_transparente("Botón para limpiar los filtros")''',
    '''        lim = boton_transparente("Botón para limpiar los filtros", accion="ClearAllSlicers")''')

# Tooltip de disciplina en las barras por disciplina
rep('''        vco(title="Inscripciones por disciplina",
            alt="Barras: inscripciones de cada disciplina en el semestre elegido (verde) frente al semestre anterior (gris)"),''',
    '''        vco(title="Inscripciones por disciplina", tooltip_page="tt_disciplina",
            alt="Barras: inscripciones de cada disciplina en el semestre elegido (verde) frente al semestre anterior (gris)"),''')
rep('''        vco(title="Disciplinas según",''', '''        vco(title="Disciplinas según", tooltip_page="tt_disciplina",''')

P0 = '''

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
'''
rep('''

if __name__ == "__main__":''', P0 + '''

if __name__ == "__main__":''')
rep('''    actualizar_pages_json("p1_resumen")''', '''    actualizar_pages_json("p0_portada" if os.path.isdir(os.path.join(PAGES, "p0_portada")) else "p1_resumen")''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
