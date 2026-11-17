# Dashboard Arte y Cultura

## Objetivo

El dashboard reúne las inscripciones a los grupos de Arte y Cultura de Bienestar Universitario. Cada página responde una sola pregunta. El orden de las páginas sigue un hilo:

1. Qué pasó.
2. En qué oferta.
3. A quiénes llegó.
4. De dónde vienen.
5. Quiénes se quedan.
6. Cuánto confiar en las cifras.

Archivo: `02-PowerBI/pbip/proyecto.pbip`, en formato PBIP: informe PBIR y modelo TMDL.

## Páginas

| Página | Pregunta | Contenido principal |
|---|---|---|
| Inicio | ¿Qué hay en el tablero? | Título, rango de datos y 6 tarjetas con la cifra principal del último semestre. Cada tarjeta abre su página |
| Resumen | ¿Cuánta gente participa y cómo cambia? | KPI de personas, inscripciones, acumulado del año y continuidad; inscripciones por disciplina; panel de tiempo; procedencia; modalidad; quiénes volvieron |
| Disciplinas y grupos | ¿Qué oferta crece, cuál cae y dónde actuar? | Cambio por disciplina, matriz por grupo, serie por disciplina, barras con selector de métrica |
| Perfil | ¿A quiénes atendemos? | Pirámide de edad y sexo, "Ver por" (facultad, sexo, edad, estamento, programa social, etnia), cambio por facultad en pp, programas sociales, perfil en el tiempo |
| Procedencia | ¿De dónde vienen? | Mapa de burbujas, procedencia por semestre al 100 %, principales municipios fuera de Florencia |
| Permanencia | ¿Quiénes vuelven y quiénes llegan? | Volvieron y nuevas por semestre, continuidad por disciplina y por grupo, matriz de movimiento entre modalidades |
| Calidad y método | ¿Cuánto podemos confiar en las cifras? | Del archivo al dato, correcciones automáticas, cobertura de catálogos y campos, fuentes, privacidad, limitaciones y cómo actualizar |

Hay además una página oculta de información sobre herramientas (`tt_disciplina`). Aparece al pasar el mouse sobre las barras por disciplina de Resumen y de Disciplinas y grupos.

## Navegación y filtros

- **Menú lateral:** navegador de páginas nativo. Incluye las páginas visibles.
- **Barra de filtros:** está en todas las páginas.
  - Semestre: "Último semestre" se mueve solo al semestre más reciente con datos.
  - Disciplina, modalidad, estamento y facultad.
  - Los segmentadores están sincronizados entre páginas.
- **Botón Limpiar:** usa la acción nativa "Borrar todas las segmentaciones".
- **En Power BI Desktop,** mientras se edita, los botones y el menú se activan con **Ctrl + clic**. En la vista de lectura y en el servicio basta un clic.

## Inteligencia de tiempo

| Comparación | Función | Dónde se ve |
|---|---|---|
| Semestre anterior | `DATEADD ( fecha, -6, MONTH )` | Píldoras de variación y "antes …" en los KPI |
| Mismo semestre del año anterior | `SAMEPERIODLASTYEAR` | Panel de tiempo de Resumen |
| Acumulado del año | `DATESYTD` / `TOTALYTD` | KPI "Acumulado" de Resumen y víctimas del año en Perfil |
| Series por semestre | `Eje_Periodo` + `TREATAS` | Paneles en el tiempo. El segmentador de semestre no las recorta |

## Reglas de dinamismo

1. Ningún año, semestre ni nombre de categoría va escrito a mano. Todo sale del modelo.
2. Las series usan `Eje_Periodo` y las comparaciones usan `Dim_Calendario`.
3. Los semestres crecen a lo ancho y las mini series muestran como máximo 6.
4. Los colores de disciplina salen de la medida `Color Disciplina`, así que una disciplina nueva toma color sola.
5. Los estados vacíos son explícitos:
   - "sin semestre previo";
   - "sin inscripciones en …";
   - "base menor que 5";
   - "sin registros para esta selección".

**Prueba de año nuevo:** se hizo en una copia aislada con el archivo `2026-01_musica_estudiantes.xlsx`. La última corrida fue el 14/11/2026.

| Comprobación | Resultado |
|---|---|
| Calendario | Llega a 2026-12-31 |
| Último semestre | 2026-1, con anterior 2025-2 |
| Series | 3 semestres |
| Perfil | Oculta los datos por base menor que 5 |
| Fuera del catálogo | Detecta el grupo «Formaci?n en Guitarra» |
| Inventario del corte | Avisa que ya no coincide con el modelo |

## Diseño

- **Paleta:**
  - verdes institucionales: `#0E4D2C`, `#1E7B45`, `#4FA374` y `#A8D5BA`;
  - fondo `#F2F5F3`;
  - texto `#17231C`;
  - ámbar `#C98A1B` para alertas.
- **Tipografía:** Bahnschrift para títulos y cifras, y Segoe UI para el texto.
- **Tarjetas HTML:** se usa el visual *HTML Content* con medidas DAX que devuelven HTML o SVG.
  - Los estilos comunes son medidas `CSS …`.
  - Los íconos son medidas `SVG Ícono …`.
- **Barra de filtros:** el fondo `HTML Banda Filtros` dibuja íconos y etiquetas. Encima van los segmentadores nativos, transparentes.

## Privacidad y calidad

- El tablero no muestra nombres, documentos ni contactos.
- En Perfil se ocultan los grupos de menos de 5 personas.
- La página Calidad y método calcula del modelo:
  - inscripciones completas: sexo, edad, municipio y, para estudiantes, facultad;
  - correcciones automáticas del ETL (`Aux_Correcciones`);
  - valores fuera de los catálogos.

## Cómo actualizar

1. Copiar los archivos del nuevo semestre en `01-Datos/01-Crudos`.
2. Registrarlos en `mapeo_fuentes.xlsx`.
3. Agregar el periodo, con sus fechas, en la hoja `periodos` de `catalogos.xlsx`.
4. En Power BI Desktop, ir a Inicio → Actualizar.
5. Si aparece un valor en "Fuera del catálogo", agregarlo a la hoja correspondiente de `catalogos.xlsx` y actualizar de nuevo.

## Limitaciones conocidas

- **Separador decimal:** en Power BI Desktop los gráficos nativos usan el formato regional de Windows. En este equipo es inglés, así que muestran punto decimal; las tarjetas HTML usan el idioma del modelo (español).
- **Inventario del corte:** el embudo de Calidad y método muestra el inventario como dato fijo (18 archivos, 540 registros). Se debe actualizar en `05_limpieza_power_query.md` cuando cambien los datos.
- **Nombres de facultad:** los nombres largos se recortan en la lista del filtro Facultad.

## Herramientas de construcción

Están en `02-PowerBI/herramientas_dashboard`:

- `build3.py` + `pbir.py` construyen las páginas en PBIR.
- `validate_report.py` valida contra los esquemas y el modelo.
- `preview.ps1` muestra la vista previa de las medidas HTML con Edge.
- `prep_prueba.py` prepara la copia aislada de la prueba de año nuevo.
- `medidas_sin_uso.py` lista las medidas que no usa ningún visual.
- Las medidas nuevas se escriben primero en archivos `.dax` y se crean en el modelo con el servidor MCP de modelado.
