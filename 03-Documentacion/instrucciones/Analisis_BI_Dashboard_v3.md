# Análisis BI · Dashboard Arte y Cultura v3

> 12/11/2026. Revisión de la página 1 (captura `p1_f`), del modelo y del plan de las páginas siguientes, con un criterio: **el tablero debe seguir funcionando sin tocar código cuando entre un semestre o un año nuevo** (2026-1, 2026-2…), una disciplina o una modalidad nueva. Complementa a `Plan_Dashboard_v2.md`, que sigue siendo la bitácora de avance.

## 1. Para quién es y qué decide

| Usuario | Decisión que apoya | Página |
|---|---|---|
| Coordinación de Arte y Cultura | Cuánta gente atendemos y si crece o cae | Resumen |
| Coordinación y directores de grupo | Qué disciplinas y grupos abrir, reforzar o revisar | Disciplinas y grupos |
| Bienestar Universitario | A quién llega la oferta y a quién no | Perfil |
| Bienestar y comunicaciones | Dónde convocar (Florencia, resto del Caquetá, fuera) | Procedencia |
| Coordinación | A quién contactar para que vuelva; si la formación alimenta lo representativo | Permanencia |
| Profesor / auditoría | Cuánto confiar en las cifras | Calidad y método |

**Hilo de la historia:** qué pasó → en qué oferta → a quiénes → de dónde → quiénes se quedan → cuánto confiar. Cada página tiene una sola pregunta. El encabezado responde esa pregunta en una línea dinámica, sin párrafos.

## 2. Diagnóstico de lo existente

### 2.1 Dinamismo (lo que pasa al agregar un año)

| # | Elemento | Estado | Riesgo con 2026+ | Ajuste |
|---|---|---|---|---|
| D1 | `Dim_Calendario` se genera desde la hoja `periodos` del catálogo | ✔ | — | Ninguno |
| D2 | `Eje_Periodo` (eje de las series) se calcula desde los hechos | ✔ | — | Ninguno |
| D3 | "Último semestre" (`periodo_selector`) se mueve solo al semestre más reciente con datos | ✔ | Si el catálogo trae un periodo **sin datos todavía** (p. ej. 2026-2 cargado por adelantado), aparece como botón vacío | Ese periodo se marca "Sin periodo" y el filtro del segmentador ya lo excluye |
| D4 | Semestre anterior con `DATEADD(-6, MONTH)` | ✔ | Cruza de año sin problema (2026-1 → 2025-2) | Ninguno |
| D5 | Mismo semestre del año anterior (`SAMEPERIODLASTYEAR`) | ✔ (hoy "—") | Se activa solo con 2026-1 | Ninguno; el panel ya muestra "vs 2024-2 —" de forma explícita |
| D6 | Acumulado del año (`DATESYTD` / `TOTALYTD`) | ✔ | Vuelve a cero cada enero. La línea del panel de tiempo se corta entre años, y es correcto | Ninguno |
| D7 | Textos ("Acumulado 2025", "vs 2024-2", "2025-1 → 2025-2") | ✔ | Todos se calculan; ningún año va escrito a mano | Ninguno |
| D8 | Segmentador de semestre (botones) | ⚠ | Con 13 semestres los botones no caben | 2 botones visibles, "Último semestre" primero (orden descendente) y paginación horizontal con flechas |
| D9 | Panel "Inscripciones en el tiempo" (HTML) | ⚠ | Con más de 6 semestres las etiquetas se enciman; además hoy se desborda (barra de desplazamiento en `p1_f`) | Alto ajustado. Con N grande, las etiquetas de semestre se ralean y la cifra solo va en la columna elegida |
| D10 | Mini barras de las tarjetas KPI | ⚠ | Solo comparan 2 semestres | Mini serie de los **últimos 6 semestres** hasta el elegido |
| D11 | Modalidad en barras horizontales al 100 % | ⚠ | Una fila por semestre; con 13 semestres queda ilegible | Columnas al 100 % por semestre (crecen a lo ancho) |
| D12 | Color de disciplina | ⚠ | Fijo por nombre; una disciplina nueva (p. ej. "Coro") sale gris, y en los visuales nativos con selectores por nombre toma un color al azar | Paleta por `disciplina_orden` del catálogo y, en los nativos, color por medida (fx) en lugar de selectores por nombre |
| D13 | Modalidad: Formación / Representativo / Extensión | ✔ | El Power Query ya mapea "Semillero" a Formación y "Planta" a Representativo | Una modalidad nueva toma el color del tema |
| D14 | Disciplina sin datos en un semestre (Danza Urbana 2025-2) | ✔ | La lógica es genérica: aplica a cualquier disciplina que falte | Ninguno |
| D15 | Constantes del ETL (18 archivos, 14 crudos, 540 registros) | ⚠ | No se actualizan solas | En Calidad y método solo se muestran cifras del modelo; las constantes van como "dato del corte" con fecha |

### 2.2 Rigor analítico

| # | Hallazgo | Ajuste |
|---|---|---|
| R1 | El encabezado dice "91 personas menos", pero 51 de esas personas eran de Danza Urbana, que **no tiene archivo** en 2025-2. La caída cruda exagera la caída real. La v3 quitó la tarjeta "Variación comparable". | Se recupera de forma compacta: la tarjeta Personas muestra "comparable −17,4 %" en su línea de base. Así el dato esencial no exige un párrafo. |
| R2 | Personas frente a inscripciones: una persona puede tener varias inscripciones (1,11 por persona). | Se mantienen separadas en todas las páginas; el acumulado del año cuenta personas distintas (399, no 491). |
| R3 | Bases pequeñas: con un semestre nuevo de pocos registros (el archivo de prueba de 2026-1 trae 3), los % son inestables. | "n = …" como etiqueta en cada panel, supresión de menos de 5 en Perfil y mensajes de estado ("sin semestre previo", "sin datos en …", "nueva"). |
| R4 | Continuidad = la misma persona inscrita en el semestre anterior, en cualquier disciplina. | Se mantiene. En Permanencia se agrega la continuidad por semestre como serie: es la métrica de tiempo más útil cuando haya más semestres. |
| R5 | En Perfil y Procedencia los cambios son de composición, no son buenos ni malos. | Píldoras neutras en pp (ya definido en el plan). |

### 2.3 Diseño (captura `p1_f`)

| Problema | Causa | Ajuste |
|---|---|---|
| Botones de semestre aplastados y "Último" cortado | El contenedor heredaba un relleno de 12 + 10 px del tema | Relleno 0 en ese visual |
| Navegador como bloque blanco gigante | Las filas fijas solo aplican con la orientación "Cuadrícula" | Orientación Cuadrícula, 7 filas y 1 columna |
| Etiquetas de las barras por disciplina superpuestas | Dos etiquetas por disciplina | Solo se etiqueta el semestre elegido; la barra gris queda como referencia (su valor va en el tooltip). Las barras del semestre elegido toman el color de su disciplina, por medida |
| Barra de desplazamiento en el panel de tiempo | El contenido medía más que la tarjeta | SVG más bajo |

## 3. Reglas de dinamismo para todas las páginas

1. **Nada escrito a mano:** ningún año, semestre ni nombre de categoría en textos, títulos o medidas; todo sale del modelo.
2. **Series en `Eje_Periodo`, comparaciones en `Dim_Calendario`.** La evolución nunca se recorta con el segmentador. Las comparaciones usan `DATEADD(-6, MONTH)`, `SAMEPERIODLASTYEAR` y `DATESYTD`.
3. **Crecer a lo ancho:** los semestres van en columnas, nunca en filas. Las etiquetas se ralean con N grande y las mini series muestran los últimos 6 semestres.
4. **Color por medida:** en lo que puede crecer (disciplinas), el color sale de `Color Disciplina` por fx. Los selectores por nombre se reservan para dominios cerrados (modalidad, procedencia).
5. **Estados vacíos explícitos:** "sin semestre previo", "sin datos en 2025-2", "nueva" y "sin registros para esta selección".
6. **Prueba de año nuevo** antes de dar por cerrada cada página (sección 5).

## 4. Páginas siguientes (diseño v3)

Estructura común en todas: barra lateral, encabezado HTML con hallazgo dinámico, banda de filtros, fila de KPI HTML y 4 paneles. Sin párrafos de lectura; cada panel lleva un título y una etiqueta con n.

### P2 · Disciplinas y grupos — "¿Qué oferta crece, cuál cae y dónde actuar?"

- **Hallazgo:** "Música lidera con 89 inscripciones · 1 disciplina sin datos en 2025-2".
- **KPI:**
  - Inscripciones: píldora frente al semestre anterior y mini serie.
  - Grupos activos frente al semestre anterior.
  - Personas en 2 o más disciplinas.
  - Disciplinas con datos: k de K, con las faltantes nombradas.
- **Cambio por disciplina** (HTML, mancuerna):
  - Por disciplina: punto gris del semestre anterior y punto con el color de la disciplina para el actual.
  - Variación en %.
  - Estado: crece, cae, "sin datos" o "nueva".
  - Crece hacia abajo con N disciplinas.
- **Matriz de oferta** (nativa):
  - Filas: Disciplina → Modalidad → Grupo.
  - Columnas fijas (no crecen con los semestres): Anterior · Actual · Var % (con color) · Continuidad.
  - Abre la ficha del grupo.
- **Árbol de descomposición:** inscripciones por disciplina → modalidad → grupo → estamento.
- **Disciplinas según la métrica:** botones Inscripciones / Personas / % Continuidad, barras con el color de la disciplina por medida y línea de promedio.

### P3 · Perfil — "¿A quiénes atendemos y cómo cambia ese perfil?"

- **KPI:** % mujeres · % estudiantes · % con programa social · % víctimas · edad promedio, con píldoras neutras en pp.
- **Gráficos:**
  - Pirámide de edad y sexo, con supresión de menos de 5.
  - "Ver por" con botones: Facultad, Sexo, Rango de edad, Estamento, Programa social y Pertenencia étnica. Absorbe el antiguo panel de estamentos y así hay un elemento menos.
  - Cambio de participación por facultad en pp, con barras divergentes coloreadas por signo.
  - Programas sociales: mancuerna HTML.

### P4 · Procedencia — "¿De dónde vienen?"

- **KPI:** % fuera de Florencia · % fuera del Caquetá · municipios · departamentos.
- **Gráficos:**
  - Mapa de burbujas, que se recalcula solo.
  - Procedencia por semestre: columnas al 100 % sobre `Eje_Periodo`.
  - Municipios fuera de Florencia: los 8 primeros, semestre anterior frente al actual.

### P5 · Permanencia — "¿Quiénes se quedan, quiénes llegan y quiénes avanzan?"

- **KPI:** personas del semestre anterior · volvieron (%) · no volvieron · nuevas.
- **Gráficos:**
  - Flujo de personas en HTML grande.
  - **Continuidad por semestre:** serie de % continuidad sobre `Eje_Periodo` (inteligencia de tiempo; crece con los años).
  - Continuidad por disciplina, con n.
  - Progresión de formación a representativo.

### P6 · Calidad y método — "¿Cuánto podemos confiar en estas cifras?"

- **Embudo del modelo:** inscripciones → personas → con facultad → con ubicación. Todo sale del modelo.
- Correcciones aplicadas (barras).
- Cobertura de catálogos (medidores).
- Cuatro tarjetas de método con 2 o 3 viñetas cada una.

### P0 · Inicio, tooltip y ficha

- **Inicio:** mosaicos con la cifra principal del último semestre; cada mosaico navega a su página.
- **Tooltip de disciplina:** mini serie y variación.
- **Ficha del grupo:** obtención de detalles desde la matriz o el árbol, con botón Volver.

## 5. Prueba de año nuevo (procedimiento)

Usa el archivo de prueba de la raíz, `2026-01_musica_estudiantes.xlsx` (3 registros de Música), **en una copia aislada** del proyecto. Así los datos reales no se tocan.

1. Copiar `01-Datos` y `02-PowerBI\pbip` a una carpeta de prueba y apuntar los parámetros de ruta (`RutaExternos`, `RutaMapeo`, `RutaCatalogos` y la carpeta de crudos) a esa copia.
2. Poner el archivo en `01-Crudos\2026\2026-01\`.
3. Agregar su fila al mapeo y el periodo 2026-01 (1 de enero al 30 de junio de 2026) a la hoja `periodos`.
4. Abrir la copia, actualizar y comprobar:
   - El calendario llega a 2026-12-31.
   - "Último semestre" pasa a ser 2026-1.
   - El semestre anterior es 2025-2.
   - SAMEPERIODLASTYEAR compara con 2025-1.
   - El acumulado se reinicia en 2026.
   - Las series muestran 3 semestres.
   - Las disciplinas sin datos en 2026-1 aparecen como "sin datos".
   - No hay errores ni textos con 2025 escritos a mano.
5. Hacer una captura de Resumen y de cada página terminada, y anotar el resultado en el plan.
