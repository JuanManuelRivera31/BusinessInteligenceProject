# -*- coding: utf-8 -*-
s = open('build3.py', encoding='utf-8').read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# P2: matriz de vuelta a 9 pt (con 10 pt aparecía barra de desplazamiento)
rep('''            "rowHeaders": [{"properties": {"fontSize": D(10)}}],
            "values_fmt": None}
    objs.pop("values_fmt")
    objs["values"].insert(0, {"properties": {"fontSize": D(10)}})''',
    '''            "rowHeaders": [{"properties": {"fontSize": D(9)}}]}''')

# P3: "Ver por" con botones (el menú desplegable de parámetro de campo no tomaba la selección por defecto)
ini = s.index('''    sel = slicer_dropdown("Param_VerPor", "Param_VerPor", "Ver por", "verpor_p3", "Selector de Ver por")''')
fin = s.index('''    # Cambio de participación por facultad (pp)''')
s = s[:ini] + '''    sel = slicer_botones("Param_VerPor", "Param_VerPor", None, "Selector de Ver por", default=["Facultad"])
    sel["objects"]["layout"] = [{"properties": {"orientation": D(0), "rowCount": D(2), "columnCount": D(3), "cellPadding": D(3)}}]
    sel["objects"]["value"] = [{"properties": {"fontFamily": S(TXT_B), "fontSize": D(8)}}]
    sel["visualContainerObjects"]["padding"] = [{"properties": {"top": D(0), "bottom": D(0), "left": D(0), "right": D(0)}}]
    v.append(container("p3_verpor_sel", 562, 290, 332, 46, 40, 22, sel))

''' + s[fin:]
# el gráfico de Ver por deja espacio arriba para los botones
rep('''        vco(title="Ver por", alt="Barras: personas según el campo elegido en Ver por; grupos de menos de 5 ocultos"),
        sort=[sort_meas("Personas (protegido)")])))''',
    '''        vco(title="Ver por", alt="Barras: personas según el campo elegido en Ver por; grupos de menos de 5 ocultos"),
        sort=[sort_meas("Personas (protegido)")])))
    v[-1]["visual"]["visualContainerObjects"]["spacing"] = [{"properties": {"customizeSpacing": B(True), "spaceAbovePlotArea": D(56)}}]''')

# P3: cambio por facultad solo con facultades reales
rep('''        sort=[sort_meas("Cambio Participación Facultad (pp)")])))''',
    '''        sort=[sort_meas("Cambio Participación Facultad (pp)")]),
        filters=filter_config(fc_categorica("f_solo_facultades", "Dim_Programa", "facultad_etiqueta",
                                            filtro_not_in("Dim_Programa", "facultad_etiqueta",
                                                          ["No aplica (no estudiante)", "Por confirmar"])))))''')
open('build3.py', 'w', encoding='utf-8').write(s)
print('ok')
