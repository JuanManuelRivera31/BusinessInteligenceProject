# Plan · Dashboard Arte y Cultura v2.0

> Plan aprobado por Juan el 11/11/2026, con dos ajustes:
> 1. Este archivo es la copia de trabajo del plan. Al terminar cada página se marca el avance en la sección **Estado de avance**.
> 2. El título de la portada ("Arte y Cultura en cifras") es **provisional**. Vive en una sola medida, `Título Proyecto` (carpeta `Dashboard\Textos`), para cambiarlo en un solo lugar cuando se elija el nombre del proyecto.

## Estado de avance

Leyenda: ✅ hecho · 🔄 en curso · ⏳ pendiente · ⛔ bloqueado

| Paso | Estado | Fecha | Notas |
|---|---|---|---|
| Plan aprobado y copiado aquí | ✅ | 11/11/2026 | |
| Copia de seguridad | ✅ | 11/11/2026 | `02-PowerBI\pbip_backup_20261111_1019\` (94 archivos) |
| Requisitos de Juan (logos, HTML Content, Azure Maps, idioma, `_plantillas`) | 🔄 | 11/11/2026 | ✅ **Logos:** llegaron como JPEG de WhatsApp. Se convirtieron (sin redibujar: solo fondo transparente y recorte) a `recursos\logo_uniamazonia_blanco.png` (311 × 239) y `recursos\logo_uniamazonia_color.png` (900 × 752); los originales siguen en la carpeta. **Verde muestreado:** fondo del logo blanco `#18763A` y letras "UA" del logo a color `#0B760E`. Se usa `#18763A` como verde institucional (barra lateral), `#0E4D2C` para títulos y `#1E7B45` como serie principal. ✅ **HTML Content:** registrado como `htmlContent443BE3AD55E043BF878BED274D3A6855`. ✅ **`_plantillas`:** completa, con roles reales: HTML Content usa `content`; Azure Maps (`azureMap`) usa `Category` y `Size`; el árbol (`decompositionTreeVisual`) usa `Analyze` y `ExplainBy`; la segmentación de botones (`advancedSlicerVisual`) usa `Values`; además `pageNavigator` e `image` (con recurso registrado). ✅ **Idioma de la aplicación:** Español (confirmado por Juan). |
| Modelo: columnas, tablas y medidas por MCP | ✅ | 11/11/2026 | **9 columnas calculadas:** `periodo_selector`, `rango_edad` + `rango_edad_orden`, `facultad_etiqueta`, `facultad_corta`, `beneficio_etiqueta`, `procedencia_grupo` + `procedencia_orden`, `es_municipio` y `ubicacion_mapa` (Lugar); además, `municipio` → Ciudad y `departamento` → Estado o provincia. **4 tablas:** `Eje_Periodo`, `Aux_Correcciones`, `Param_VerPor` y `Param_Metrica`. **≈ 94 medidas nuevas** en `Dashboard\KPI`, `\Series`, `\Formato`, `\Textos`, `\HTML`, `\HTML\Estilos` (CSS compartido, oculto) y `\Mapa`, todas con descripción. Las 159 medidas del modelo validan sin errores. Hallazgo: `html` e `iD` son palabras reservadas en DAX y no sirven como nombre de variable. Las medidas HTML se revisaron con una vista previa local (ADOMD + Edge headless) antes de armar las páginas. |
| Validación DAX (sección 9) | ✅ | 11/11/2026 | 2025-1 / 2025-2: personas 291 / 200; inscripciones 308 / 221; continúan 92, nuevas 108 y no continúan 199; fuera de Florencia 29,2 / 24,9 %; fuera del Caquetá 15,3 / 16,3 % (estricta); municipios 37 / 28 (42 en total, estricta); departamentos 13 / 13 (estricta); mujeres 46,6 / 54,0 %; víctimas 44,7 / 39,4 % (total 44,3 %); varias disciplinas 9 / 8; formación → representativo 7. Total: 399 personas y 529 inscripciones. Cobertura: facultad 99,8 % y departamento 99,4 %. |
| Tema `ArteCultura_tema.json` y estructura común | 🔄 | 11/11/2026 | ✅ Tema reescrito: 0 errores contra `reportThemeSchema-2.159.json` y 0 propiedades desconocidas (revisión estricta); los nombres de propiedad salen del tema base Fluent2. ✅ Logo blanco registrado como `logo_uniamazonia_blanco8402917365510243.png`. ✅ Páginas antiguas y `_plantillas` ocultas (`HiddenInViewMode`). ⏳ La estructura común se arma con la página 1. Hallazgo: el anillo nativo trae `centerValue`, así que el total al centro no necesita una tarjeta encima. |
| Página 1 · Resumen | 🔄 | 11/11/2026 | Construida (`p1_resumen`, 21 visuales: estructura común + KPI HTML + columnas apiladas con total + líneas actual/anterior + anillo con valor central + barras 100 % + lectura). JSON validado: 0 errores. Ajustes frente al boceto: fecha de corte en (1048, 14, 220, 44) y título de 848 px de ancho, para que la fecha quepa completa; el total al centro del anillo usa `centerValue` nativo, sin tarjeta encima. Al guardar, Desktop había eliminado el logo blanco porque ningún visual lo usaba; ahora ya lo usa la barra lateral. **Captura 1 (`p1_a.jpeg`):** KPI, lectura, colores, "Todas" en español y títulos completos ✔. Se corrigió:
- El relleno de las formas, que necesita el estado `default`.
- La segmentación de semestre, que vuelve a la cuadrícula por defecto.
- La altura de la banda, que pasa a 58 px, y de los segmentadores, a 54 px; los KPI pasan a y = 132, h = 102.
- El texto del botón Limpiar.
- El navegador, que mostraba páginas ocultas (`showHiddenPages = false`).
- Los visuales nativos usan el formato numérico de Windows ("16.29%"): sus etiquetas van sin decimales y lo decimal va como texto DAX.
- El anillo, que pasa a etiquetas "categoría y %" sin leyenda.

**Captura 2 (`p1_c`, `p1_d`):** la banda clara, los botones de semestre y la interacción con 2025-1 funcionan (KPI "sin semestre previo", lectura de línea base, series completas) ✔. Se corrigió:
- "Último semest…" se cortaba: el segmentador pasa a 268 px, los desplegables a 108 px y el texto de los botones se ajusta en dos líneas (tema).
- El botón Limpiar no mostraba texto: el `show` va en una entrada sin estado.
- La barra de desplazamiento del título: la altura pasa a 62 px.
- El anillo pasa a leyenda abajo y solo %.

**Captura 3 (`p1_e`, 12/11/2026):** siguen fallando el texto de los botones de semestre (se corta al partirse en dos líneas), el botón Limpiar vacío, el navegador como bloque blanco gigante y el total del anillo ("2…"). Juan pidió un **rediseño visual (v3)**:
- Tarjetas propias.
- Fuente que no sea la de siempre.
- Mucho menos texto.
- Inteligencia de tiempo visible.

Propuesta en `02-PowerBI\pbip\img\propuesta\p1_propuesta.png` (y `.html`), con datos reales del modelo. ✅ Juan la aprobó ("Procede"); las etiquetas DAX quedan visibles por defecto.

**Modelo v3 (12/11/2026, MCP):**
- Se actualizaron 13 medidas CSS compartidas:
  - Bahnschrift en cifras y títulos.
  - Tarjetas con radio 12 y sombra suave.
  - `CSS Tarjeta` queda transparente: el contenedor del visual pone el fondo.
- Se crearon 7 medidas CSS y 4 íconos SVG.
- Se crearon 3 medidas de tiempo: `Inscripciones Mismo Semestre Año Anterior` (SAMEPERIODLASTYEAR), `% Var Inscripciones Interanual` e `Inscripciones Acumuladas Año (serie)`.
- Se crearon `HTML Encabezado Resumen`, `HTML Tiempo Resumen` y `HTML Procedencia Resumen`.
- Se reescribieron `HTML KPI Resumen` (con DATESYTD), `HTML Flujo Personas`, `HTML Fecha Corte` y `HTML Elige Semestre`.
- `Color Disciplina` usa la nueva paleta, validada para daltonismo: Música `#14663A`, Danza Folclórica `#C98A1B`, Salsa y Bachata `#E8806A`, Danza Urbana `#3A78C2` y Teatro `#7A3E9E`.

Vista previa revisada en 4 casos (Último semestre, 2025-1, todos los semestres y Danza Urbana) y 0 medidas con error. Juan guardó el modelo.

**Tema e informe v3 (12/11/2026, Desktop cerrado):**
- Respaldo del informe v2 en el scratchpad de la sesión (`backup_report_v2`).
- Tema "Arte y Cultura v3":
  - Fondo `#F2F5F3`.
  - Tarjetas con borde `#E1E8E4`, radio 12 y sombra suave.
  - Títulos en `Bahnschrift SemiBold` de 11 pt; etiquetas en Bahnschrift.
  - Navegador fijo de 7 filas, sin contorno; activo en blanco.
  - Botones de semestre sin título y sin texto partido.
  - Paleta nueva.
- Página 1 rehecha (21 visuales):
  - Encabezado HTML.
  - Filtros sobre una banda blanca.
  - Limpiar: cuadro de texto con borde + botón transparente encima; el marcador queda pendiente.
  - KPI HTML.
  - Barras por disciplina: anterior frente a elegido.
  - Panel de tiempo, procedencia y flujo como tarjetas HTML.
  - Modalidad al 100 %.
- Se quitaron la línea, el anillo, la lectura y el contexto.
- Validación: tema con 0 errores y 0 propiedades desconocidas; 87 JSON con 0 errores.

**Captura 4 (`p1_f`):** Juan ve la mejora. Bahnschrift funciona también en los títulos nativos ✔. Pidió:
- Seguir con las demás páginas.
- **Dinamismo:** que el tablero funcione al agregar un año.
- Un análisis BI riguroso.

Ese análisis está en `Analisis_BI_Dashboard_v3.md`.

Ajustes en el informe:
- Relleno 0 en el segmentador de semestre.
- Navegador en orientación Cuadrícula (0) con 7 filas.
- Semestre con 2 botones, orden descendente y paginación horizontal.
- Barras del semestre elegido con color por medida (`Color Disciplina`) y etiqueta solo en esa serie.
- Modalidad pasa a columnas al 100 %.

Ajustes del modelo preparados en `v3b.dax` (scratchpad), pendientes de MCP con Desktop abierto:
- Paleta dinámica.
- Mini serie de 6 semestres.
- Variación comparable en Personas.
- Panel de tiempo sin desborde y con etiquetas adaptativas.
- Medidas de la página 2.
- Columna `periodo_con_datos`.

**Captura 5 (`p1_g`):** ✔ el navegador queda compacto, los botones de semestre se leen y Modalidad sale en columnas.
- Falla: "Último" sale sin tilde, porque Bahnschrift recorta la tilde de la mayúscula dentro del botón. Se pasa a Segoe UI Semibold.
- Falla: las barras del semestre elegido no tomaron el color por medida, porque el selector de serie fijo tenía prioridad. Se quita.

**Modelo (MCP, 12/11/2026):**
- Columnas: `periodo_con_datos` (Dim_Calendario, oculta, recalculada).
- Medidas actualizadas:
  - `Color Disciplina`: conocidas por nombre y nuevas con paleta ampliada por `disciplina_orden`.
  - `HTML KPI Resumen`: mini serie de 6 semestres y "comparable −17,4 %".
  - `HTML Tiempo Resumen`: SVG de 146 px y etiquetas adaptativas.
  - `HTML KPI Disciplinas` y `HTML Mancuerna Disciplinas` en v3.
- Medidas creadas: `Color Var Inscripciones`, `Personas Acumuladas Año (serie)`, `Grupos Activos (serie)`, 3 íconos SVG y `HTML Encabezado Disciplinas`.
- Vista previa revisada en 4 escenarios por página y 0 medidas con error. |
| Análisis BI y dinamismo | ✅ | 12/11/2026 | `03-Documentacion\instrucciones\Analisis_BI_Dashboard_v3.md`: diagnóstico D1–D15 y R1–R5, reglas de dinamismo, diseño v3 de P2–P6 y procedimiento de la prueba de año nuevo (en una copia aislada, con `2026-01_musica_estudiantes.xlsx`). ✅ Prueba de año nuevo superada el 12/11/2026 (ver `Continuar_Dashboard_v3.md`, sección 0b). |
| Página 2 · Disciplinas y grupos | 🔄 | 12/11/2026 | Construida en v3 (21 visuales): KPI HTML, mancuerna HTML, matriz con columnas fijas (anterior · actual · var. · continuidad) y color fx en Var., árbol de descomposición, barras con `Param_Metrica` y color por medida. **`p2_a`:** todo funciona, salvo el árbol (no se expandía) y la tilde de "Último". Corregido: árbol con `isPinned`, letra de 10 pt en la matriz y Segoe UI en los botones de semestre. ⏳ Validar en la prueba de 2026. |
| Página 3 · Perfil | 🔄 | 12/11/2026 | PBIR construido (22 visuales); medidas en `herramientas_dashboard3c.dax`, probadas en la copia de 2026 (vista previa con 2025-2 y con 2026-1 suprimido por base menor que 5). ⏳ Crear las medidas por MCP en el modelo real y tomar la captura `p3_a`. |
| Página 4 · Procedencia | ⏳ | | |
| Página 5 · Permanencia | ⏳ | | |
| Página 6 · Calidad y método | ⏳ | | |
| Página 0 · Portada | ⏳ | | |
| Tooltip disciplina | ⏳ | | |
| Ficha del grupo artístico (drillthrough) | ⏳ | | |
| Marcadores, sincronización, interacciones y accesibilidad | ⏳ | | |
| Aprobación de Juan y borrado de páginas antiguas y `_plantillas` | ⏳ | | |
| Documentación (`06_dashboard.md`, `03_modelo_estrella.md`, bitácora) | ⏳ | | |
| Informe final | ⏳ | | |

## Contexto

El informe actual (5 páginas: panorama, permanencia, oferta, participantes, metodo) no alcanza el nivel esperado. Tiene títulos cortados, un KPI truncado, el tema azul genérico, solo barras planas, "All" en inglés, cuadros grises y una página de método hecha solo de texto. La meta es un dashboard profesional para el libro del curso, basado en el **estilo B** de los ejemplos: barra lateral verde con logo y navegación, título con pregunta guía, banda de filtros, KPI con píldoras y "n = …", y visuales comparativos. Debe contar la historia *qué pasó → dónde → quiénes → de dónde → quiénes se quedan → cuánto confiar* y escalar solo cuando entren 2026-1, 2026-2, etc.

Decisión tomada con Juan: **definición estricta de procedencia.** "Por confirmar" queda en una categoría gris aparte, y los registros de solo departamento ("Caquetá (departamento)", etc.) no cuentan como municipio ni se dibujan en el mapa.

---

## 0. Estado de los requisitos previos (revisado hoy)

| # | Requisito | Estado | Acción |
|---|---|---|---|
| 1 | Logos en `02-PowerBI\pbip\recursos\` | ❌ **No existe la carpeta** | Juan los copia (`logo_uniamazonia_blanco.png` y `logo_uniamazonia_color.png`). **Sin ellos no empiezo.** |
| 2 | Visual HTML Content registrado en `report.json` | ❌ **No aparece** (no hay `publicCustomVisuals`) | Juan lo agrega desde AppSource y guarda. Leo el identificador exacto de `report.json`. |
| 3 | Azure Maps y mapas habilitados (Opciones → Global → Seguridad) | ? No se puede ver en archivos | Juan lo confirma. |
| 4 | Copia de seguridad `pbip_backup_AAAAMMDD_HHMM` | Pendiente | La hago yo como primer paso. |
| 5 | **(nuevo)** Idioma de la aplicación de Desktop en **Español** (Opciones → Configuración regional) | ? | Con el idioma en español, los segmentadores muestran "Todas" en vez de "All" y los visuales nativos usan la coma decimal. Hoy se mezclan "48.2 %" (visual nativo) y "31,6 %" (DAX). |
| 6 | **(nuevo)** Página temporal `_plantillas` hecha en Desktop | Pendiente | Un visual de cada tipo nuevo: HTML Content, mapa de Azure, árbol de descomposición, navegador de páginas, segmentación de botones y una imagen con el logo blanco. Copio su `visual.json` real en vez de inventarlo (regla de la sección 3) y la página se borra al final. Toma unos 5 minutos. |

## 1. Validación previa de datos (consultas DAX ya ejecutadas, solo lectura)

| Control | Esperado | Modelo | ✔ |
|---|---|---|---|
| Personas / inscripciones 2025-2 | 200 / 221 | 200 / 221 | ✔ |
| Personas / inscripciones 2025-1 | 291 / 308 | 291 / 308 | ✔ |
| Personas en el año / inscripciones | 399 / 529 | 399 / 529 | ✔ |
| Continúan / nuevas / no continúan | 92 / 108 / 199 | 92 / 108 / 199 | ✔ |
| Var. personas / inscripciones / comparable | −31,3 / −28,2 / −17,4 % | idem | ✔ |
| % Víctimas (total) | 44,3 % | 44,3 % (por semestre: 44,7 % · 39,4 %) | ✔ * |
| % fuera de Florencia | 29,2 · 24,9 % | 29,2 · 24,9 % | ✔ |
| % fuera del Caquetá | 16,2 · 16,3 % | **15,3 · 16,3 %** (estricta) | decidido |
| Municipios distintos | 40 · 32 (47) | **37 · 28 (42)** (estricta) | decidido |
| Departamentos distintos | 14 · 13 | **13 · 13** (estricta) | decidido |
| % mujeres (sobre personas con sexo registrado: Mujer / (Mujer + Hombre)) | ≈ 46,6 · 54,0 % | 46,6 · 54,0 % | ✔ |
| Personas en más de una disciplina | 9 · 8 | 9 · 8 | ✔ |
| Formación (2025-1) → representativo (2025-2) | 7 | 7 | ✔ |
| Cobertura: estudiantes con facultad / con departamento | 100 % · 100 % | **99,8 % · 99,4 %** (estricta) | decidido |

\* El KPI de Perfil es por semestre: en 2025-2 muestra **39,4 %** (▼ −5,3 pp). El 44,3 % del total va en su línea de base ("44,3 % en todo 2025 · n = …").

Otros datos útiles: los grupos activos son 11 por semestre (13 en total). El campo `beneficio` tiene un solo valor por persona, así que la mancuerna no necesita separar textos. `publico` solo vale Estudiantes / No estudiantes, por eso el segmentador "Estamento" usa `Dim_Persona[comunidad]`. Las banderas del ETL son: bloque desplazado 60, escala de promedio 46, peso y estatura 87, fecha inválida 4, edad inválida 1, documento faltante 1 y nombre partido 1. Hay 18 archivos originales y 14 crudos.

---

## 2. Estructura del informe

| Orden | Carpeta PBIR | Nombre visible | Notas |
|---|---|---|---|
| 0 | `p0_portada` | Inicio | Sin barra lateral |
| 1 | `p1_resumen` | Resumen | |
| 2 | `p2_disciplinas` | Disciplinas y grupos | |
| 3 | `p3_perfil` | Perfil | |
| 4 | `p4_procedencia` | Procedencia | |
| 5 | `p5_permanencia` | Permanencia | |
| 6 | `p6_calidad` | Calidad y método | |
| — | `tt_disciplina` | Tooltip disciplina | Oculta, 320 × 240, tipo información sobre herramientas |
| — | `dt_grupo` | Ficha del grupo artístico | Oculta, obtención de detalles por `Dim_Oferta[grupo_artistico]` |

Las páginas antiguas se **ocultan** (no se borran) mientras construyo, para que no salgan en el navegador. Las borro cuando Juan apruebe las nuevas.

## 3. Sistema de diseño (resumen; el detalle va al tema)

- **Tema** `ArteCultura_tema.json`, reescrito con:
  - `dataColors` que empiezan por Música `#1E7B45`, Danza Folclórica `#C98A1B`, Salsa y Bachata `#C0504D`, Danza Urbana `#2F6DB5` y Teatro `#7B4FA0`, seguidos de `#0E4D2C`, `#4FA374`, `#A8D5BA`, `#B7C4BC` y `#D98E04`.
  - Fondo `#F4F7F5`, texto `#1F2A24` / `#5B6B62`, y colores good/bad/neutral.
  - Estilos `*`: título en Segoe UI Semibold de 12 pt, subtítulo de 9 pt gris, borde de 1 px `#DDE5E0`, radio 8, sin sombra pesada y etiquetas de 9 pt.
  - Segmentadores sin bordes, navegador, botones y tarjetas.
- **Color fijo por disciplina.** Power BI asigna los colores por orden de aparición, y el modelo ordena primero Danza Folclórica. Por eso, además del tema, fijo el color de cada disciplina con selectores `dataPoint` en cada visual con leyenda, y con la medida `Color Disciplina` en los visuales sin leyenda.
- **Verde del logo:** muestreo el píxel dominante de `logo_uniamazonia_color.png` con Python (PIL). Si queda lejos de `#0E4D2C`, uso el del logo y ajusto la escala.
- **Píldoras:**
  - ▲ con fondo `#E3F1E8` y texto `#1E7B45`; ▼ con fondo `#F8E1DE` y texto `#C0392B`; "sin semestre previo" en gris.
  - En **Perfil y Procedencia** las píldoras en pp son **neutras** (gris verdoso): un cambio de composición no es bueno ni malo. Verde y rojo solo donde el sentido es claro: personas, inscripciones, continuidad y grupos.
- **Conteo de elementos:** el máximo de 12–14 lo aplico a los elementos analíticos (KPI, gráficos y lectura). La barra lateral, el encabezado y la banda de filtros son estructura repetida. Cada página queda con 5–8 elementos analíticos.

---

## 4. Bocetos con coordenadas (lienzo de 1280 × 720, retícula de 8 px, separación de 12 px)

### 4.1 Estructura común (páginas 1–6 y Ficha)

| Elemento | x, y, ancho, alto | Tipo · contenido |
|---|---|---|
| Fondo de la barra lateral | 0, 0, 176, 720 | Forma `#0E4D2C` |
| Logo blanco | 24, 20, 128, 96 | Imagen (recurso registrado) |
| Separador | 24, 128, 128, 1 | Forma (línea blanca al 30 %) |
| Navegador de páginas | 12, 144, 152, 308 | Nativo, vertical, 7 botones de 36 px: activo blanco con texto verde; los demás con contorno blanco |
| Pie | 12, 660, 152, 44 | Texto blanco de 9 pt: "Bienestar Universitario · Área de Arte y Cultura" |
| Título + pregunta | 188, 4, 848, 62 | Cuadro de texto (20 pt negrita + 11 pt gris); el alto alcanza para ambas líneas |
| Fecha de corte | 1048, 12, 220, 44 | HTML `HTML Fecha Corte`: píldora verde oscura "Con datos de 2025-1 a 2025-2" |
| Banda de filtros | 188, 66, 1080, 58 | Forma `#E6F2EA` con radio 8 |
| Semestre | 196, 68, 268, 54 | Segmentación de botones horizontal sobre `periodo_selector`, selección única, "Último semestre" por defecto y flechas si hay más periodos |
| Disciplina · Modalidad · Estamento · Facultad | 472 / 588 / 704 / 820, 68, 108, 54 | Desplegables con búsqueda y selección múltiple (Facultad usa `facultad_etiqueta`) |
| Limpiar filtros | 936, 81, 88, 28 | Botón que dispara el marcador "Limpiar filtros" |
| Contexto | 1032, 73, 228, 44 | HTML `HTML Contexto`, en dos líneas: "Leyendo 2025-2 frente a 2025-1" / "221 inscripciones · 200 personas" + filtros activos |
| Fila de KPI | 188, 132, 1080, 102 | **Un** visual HTML con 4 o 5 tarjetas del mismo alto (contenedor transparente) |
| Cuerpo, fila 1 | y = 242, alto 229 | — |
| Cuerpo, fila 2 | y = 483, alto 229 | Termina en 712 |

Los 5 segmentadores se sincronizan entre páginas con el mismo `syncGroup`.

### 4.2 Página 1 · Resumen — "¿Cuánta gente atiende Arte y Cultura y cómo cambió este semestre?"

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| KPI | 188, 130, 1080, 104 | `HTML KPI Resumen`: Personas (200 ▼ −31,3 %) · Inscripciones (221 ▼ −28,2 %) · Variación comparable (−17,4 %, con la nota de disciplinas excluidas) · Continuidad (31,6 %; 92 de 291) |
| Inscripciones por semestre y disciplina | 188, 242, 534, 229 | Columnas apiladas combinadas con línea: eje `Eje_Periodo`, leyenda `disciplina` (colores fijos), `Inscripciones (serie)` y "Total" como línea sin trazo con etiqueta encima |
| Personas: actual frente al semestre anterior | 734, 242, 534, 229 | Líneas: eje `Eje_Periodo`, `Personas (serie)` verde continua y `Personas Semestre Anterior (serie)` gris punteada; marcador del semestre seleccionado con `Color Periodo (serie)` |
| ¿De dónde vienen? | 188, 483, 352, 229 | Anillo `procedencia_grupo` × `Total Inscripciones` (Florencia / Resto del Caquetá / Fuera del Caquetá / Por confirmar en gris) |
| Total al centro del anillo | ≈ 304, 595, 120, 40 | Tarjeta nativa transparente; se ajusta con la captura |
| Modalidad por semestre | 552, 483, 352, 229 | Barras apiladas al 100 %: eje `Eje_Periodo`, leyenda `modalidad` (Formación `#1E7B45`, Representativo `#0E4D2C`, Extensión `#A8D5BA`) |
| Lectura clave | 916, 483, 352, 229 | `HTML Lectura Resumen` (mejora `Lectura Panorama`) + "Qué hacer:" |

### 4.3 Página 2 · Disciplinas y grupos — "¿Qué oferta crece, cuál pierde y dónde conviene actuar?"

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| KPI | 188, 130, 1080, 104 | `HTML KPI Disciplinas`: Inscripciones con píldora · Personas que continúan (%) · Personas en varias disciplinas (8 · antes 9) · Grupos activos (11) |
| Cambio por disciplina | 188, 242, 440, 229 | `HTML Mancuerna Disciplinas`: punto gris del semestre anterior y verde del actual, % de cambio y estado (Crece / Cae / Revisar / **Sin datos en 2025-2** con borde punteado para Danza Urbana) |
| Matriz de oferta | 640, 242, 628, 229 | Matriz: filas Disciplina → Modalidad → Grupo artístico; columnas `Eje_Periodo`; valores `Inscripciones (serie)` con barras de datos y `% Var Inscripciones (serie)` con formato condicional verde o rojo; se expande y se contrae |
| Árbol de descomposición | 188, 483, 440, 229 | Analiza `Total Inscripciones`; explica por disciplina → modalidad → grupo_artistico → comunidad |
| Fondo de la tarjeta de métrica | 640, 483, 352, 229 | Forma blanca con borde |
| Selector de métrica | 648, 487, 336, 52 | Parámetro de campo `Param_Metrica` en botones: Inscripciones / Personas / % Continuidad |
| Disciplinas según la métrica | 640, 539, 352, 173 | Barras por disciplina con `Color Disciplina` y **línea de promedio** (panel de análisis) |
| Lectura clave | 1004, 483, 264, 229 | `HTML Lectura Disciplinas`: dónde crecer y dónde revisar |

### 4.4 Página 3 · Perfil — "¿A quiénes atendemos y cómo cambia ese perfil?"

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| KPI (5 tarjetas) | 188, 130, 1080, 104 | `HTML KPI Perfil`: % mujeres · % estudiantes · % con programa social · % víctima (+ total 2025 en la base) · edad promedio; cada una con píldora en pp (la edad, en años) |
| Pirámide de edad y sexo | 188, 242, 300, 229 | Barras divergentes: eje `rango_edad`, `Pirámide Hombres` (negativa, formato sin signo) y `Pirámide Mujeres`; supresión de menos de 5 |
| Fondo de "Ver por" | 500, 242, 384, 229 | Forma |
| Ver por | 508, 246, 368, 64 | Parámetro de campo `Param_VerPor` en botones (2 filas de 3): Facultad, Sexo, Rango de edad, Estamento, Programa social, Pertenencia étnica |
| Barras de "Ver por" | 500, 310, 384, 161 | `Personas (protegido)` por el campo elegido |
| Cambio de participación por facultad (pp) | 896, 242, 372, 229 | Barras divergentes de `Cambio Participación Facultad (pp)` por `facultad_corta`, con color por signo y la etiqueta "+2,8 pp · 69→15" |
| Programas sociales | 188, 483, 352, 229 | `HTML Mancuerna Programas`: % del semestre anterior frente al actual por beneficio, con la base |
| Estamentos de no estudiantes | 552, 483, 352, 229 | Barras de `Personas (protegido)` por `comunidad` ≠ Estudiante; el subtítulo dice cuántos estamentos se ocultan por tener menos de 5 personas |
| Lectura clave | 916, 483, 352, 229 | `HTML Lectura Perfil` |

### 4.5 Página 4 · Procedencia — "¿De dónde vienen los participantes?"

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| KPI | 188, 130, 1080, 104 | `HTML KPI Procedencia`: % fuera de Florencia (24,9 %) · % fuera del Caquetá (16,3 %) · municipios distintos (28) · departamentos (13), cada uno con la nota de lo excluido |
| Mapa | 188, 242, 534, 470 | Azure Maps de burbujas: `ubicacion_mapa` (Lugar), tamaño `Inscripciones Mapa` y color verde; el subtítulo dice "N inscripciones sin municipio preciso no se dibujan" |
| De dónde vienen, por periodo | 734, 242, 261, 229 | Columnas apiladas: eje `Eje_Periodo` × `procedencia_grupo` |
| Lectura clave | 1007, 242, 261, 229 | `HTML Lectura Procedencia` |
| Municipios fuera de Florencia | 734, 483, 534, 229 | Barras agrupadas: `% de Fuera por Municipio Anterior` (gris) frente a `% de Fuera por Municipio` (verde), los 8 primeros, y la diferencia en pp en la etiqueta del semestre actual |

### 4.6 Página 5 · Permanencia — "¿Quiénes se quedan, quiénes llegan y quiénes avanzan?"

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| KPI | 188, 130, 1080, 104 | `HTML KPI Permanencia`: Personas del semestre anterior 291 · Continúan 92 (31,6 %) · No continúan 199 (68,4 %) · Nuevas 108 (54 %) |
| Flujo de personas | 188, 242, 640, 229 | `HTML Flujo Personas`: dos barras proporcionales alineadas, semestre anterior = continúan + no continúan y semestre actual = continúan + nuevas, con las cifras visibles |
| Progresión de formación a representativo | 840, 242, 428, 229 | `HTML Progresión`: "7" grande + base (de N personas en formación en 2025-1) + explicación |
| Continuidad por disciplina | 188, 483, 352, 229 | `HTML Continuidad Disciplinas`: barras ordenadas con "n = base" y caja punteada "Sin datos en 2025-2" |
| Continúan y nuevas por disciplina | 552, 483, 352, 229 | Barras apiladas nativas (`Personas que Continúan` y `Personas Nuevas`), con el tooltip de disciplina |
| Lectura clave | 916, 483, 352, 229 | `HTML Lectura Permanencia` |

### 4.7 Página 6 · Calidad y método — "¿Cuánto podemos confiar en estas cifras?"

La banda de filtros no tiene segmentadores. Solo dice: "Esta página resume todo el proceso de datos; no depende de los filtros".

| Elemento | x, y, ancho, alto | Tipo · campos |
|---|---|---|
| Embudo del ETL | 188, 130, 1080, 140 | `HTML Embudo ETL`: 18 archivos originales → 14 crudos → 540 registros → 529 inscripciones → 399 personas. Lo que viene del modelo es medida; 18, 14 y 540 son constantes con su fuente (`05_limpieza_power_query.md`) |
| Correcciones aplicadas | 188, 282, 534, 206 | Barras nativas: `Aux_Correcciones[corrección]` × `Inscripciones Corregidas` (las 6 banderas pedidas + edad inválida) |
| Cobertura de catálogos | 734, 282, 534, 206 | `HTML Cobertura`: medidores de % de estudiantes con facultad (99,8 %), % con departamento (99,4 %), % con sexo y % con edad válida |
| Tarjetas de método | 188, 500, 1080, 212 | `HTML Método`: 4 columnas, Fuentes · Privacidad (supresión de menos de 5, sin datos personales) · Limitaciones · Cómo actualizar |

### 4.8 Página 0 · Portada (fondo `#0E4D2C`, sin barra lateral)

| Elemento | x, y, ancho, alto | Contenido |
|---|---|---|
| Logo blanco | 64, 56, 192, 144 | Imagen |
| Título + subtítulo + fecha de corte | 64, 232, 592, 168 | HTML `HTML Portada Encabezado`. Lee el título de la medida **`Título Proyecto`** (provisional: "Arte y Cultura en cifras", 36 pt, blanco). Debajo, el subtítulo "Inscripciones a los grupos de Arte y Cultura · Bienestar Universitario · Universidad de la Amazonia" y la píldora "Con datos de 2025-1 a 2025-2" |
| Autores | 64, 628, 592, 48 | "Juan Manuel y Nicolás · Curso de Inteligencia de Negocios" |
| Mosaicos | 704, 56, 544, 608 | `HTML Portada`: cuadrícula de 2 × 3 con la cifra principal del último semestre en cada mosaico |
| 6 botones de navegación transparentes | columnas en x = 704 y 984; filas en y = 56, 264 y 472; cada uno de 264 × 192 | Encima de cada mosaico, con efecto al pasar el mouse. Son **6** y no 5, porque también hay mosaico para Calidad y método |

### 4.9 Páginas ocultas

**Tooltip disciplina** (320 × 240)

- `HTML Tooltip Disciplina`: nombre de la disciplina, personas, inscripciones, píldora de variación y mini barras por semestre.
- Si el HTML no se ve dentro del tooltip, lo cambio por una tarjeta nativa + una mini columna.
- Se asigna a: matriz, barras de métrica, continúan y nuevas, y columnas apiladas.

**Ficha del grupo artístico** (obtención de detalles, con la estructura común)

- Banda de filtros:
  - Botón **← Volver** (196, 82, 92, 28).
  - Semestre sincronizado (296, 74, 232, 44).
  - HTML del grupo: nombre · disciplina · modalidades.
- KPI `HTML KPI Grupo`: personas, inscripciones, variación y continuidad del grupo.
- Fila 1:
  - Perfil del grupo (188, 242, 534, 229): `Param_VerPor` limitado a Sexo, Rango de edad, Facultad y Programa social, con barras protegidas. Si el grupo tiene menos de 5 personas, aparece el mensaje "perfil no disponible".
  - Procedencia (734, 242, 534, 229): anillo con `procedencia_grupo`.
- Fila 2:
  - Continuidad del grupo (188, 483, 640, 229): reutiliza `HTML Flujo Personas`, que ya responde al filtro del grupo.
  - Lectura (840, 483, 428, 229): `HTML Lectura Grupo`.
- Sin datos personales.

---

## 5. Objetos nuevos del modelo (solo se agregan; con Desktop abierto, por MCP)

### Columnas calculadas

| Tabla | Columna | Regla |
|---|---|---|
| Dim_Calendario | `periodo_selector` | "Último semestre" si `inicio_periodo` = `MAXX(ALL(Fact_Inscripciones), fecha_periodo)`; si no, `periodo_nombre`. Se ordena por `periodo_orden` |
| Fact_Inscripciones | `rango_edad` + `rango_edad_orden` (oculta) | Menos de 18 · 18–20 · 21–24 · 25–29 · 30 y más · Sin dato (edad vacía o `edad_invalida`) |
| Dim_Programa | `facultad_etiqueta` | Vacío → "No aplica (no estudiante)" |
| Dim_Programa | `facultad_corta` | Nombre corto para gráficos estrechos (p. ej., "Contables y Económicas"); si no hay corto, el nombre completo |
| Dim_Persona | `beneficio_etiqueta` | Vacío → "Sin dato" |
| Dim_Ubicacion | `procedencia_grupo` + `procedencia_orden` | Florencia / Resto del Caquetá / Fuera del Caquetá / Por confirmar |
| Dim_Ubicacion | `es_municipio` | Falso para "(departamento)" y "(por confirmar)" |
| Dim_Ubicacion | `ubicacion_mapa` | `municipio & ", " & departamento & ", Colombia"` solo si `es_municipio`. Categoría **Lugar**; `municipio` → **Ciudad**, `departamento` → **Estado o provincia** |

### Tablas auxiliares

- **`Eje_Periodo`** (calculada y desconectada): periodos con datos, con `periodo_orden`. Es el eje de las series históricas. Sus medidas `(serie)` quitan el filtro de `Dim_Calendario`, así que **el segmentador de semestre no las recorta**, mientras que Disciplina, Modalidad, etc. sí las filtran. El semestre elegido se resalta con `Color Periodo (serie)`.
- **`Param_VerPor`**: parámetro de campo con `NAMEOF` y sus metadatos, con 6 campos.
- **`Param_Metrica`**: parámetro de campo con 3 medidas (Inscripciones, Personas y % Continuidad).
- **`Aux_Correcciones`**: `DATATABLE` con orden, corrección y bandera.

### Medidas nuevas (≈ 60, todas con descripción)

| Carpeta | Medidas |
|---|---|
| `Dashboard\KPI` | Grupos Activos · Personas en Varias Disciplinas · % Mujeres · % Fuera de Florencia · % Fuera del Caquetá · Municipios Distintos · Departamentos Distintos · Personas Formación a Representativo · Personas en Formación Semestre Anterior · Inscripciones Corregidas · % Estudiantes con Facultad · % Inscripciones con Departamento · Pirámide Hombres · Pirámide Mujeres · % Participación Facultad · Cambio Participación Facultad (pp) · % de Fuera por Municipio · % de Fuera por Municipio Anterior |
| `Dashboard\Series` *(carpeta adicional)* | Inscripciones (serie) · Personas (serie) · Personas Semestre Anterior (serie) · % Var Inscripciones (serie) |
| `Dashboard\Formato` | Color Periodo (serie) · Color Disciplina · Color Variación · Color Cambio pp |
| `Dashboard\Textos` | **Título Proyecto** (provisional; para cambiar el nombre: Vista de modelo → medida `Título Proyecto` → editar el texto entre comillas → Ctrl+S) · Texto Fecha Corte · Texto Contexto · Subtítulo … (≈ 10 subtítulos dinámicos con "n = …") · Etiqueta Cambio Facultad · Etiqueta Municipio · Texto Grupo · Texto Estamentos Ocultos |
| `Dashboard\HTML` | HTML Portada Encabezado · HTML Fecha Corte · HTML Contexto · HTML KPI {Resumen, Disciplinas, Perfil, Procedencia, Permanencia, Grupo} · HTML Lectura {Resumen, Disciplinas, Perfil, Procedencia, Permanencia, Grupo} · HTML Mancuerna Disciplinas · HTML Mancuerna Programas · HTML Flujo Personas · HTML Continuidad Disciplinas · HTML Progresión · HTML Embudo ETL · HTML Cobertura · HTML Método · HTML Portada · HTML Tooltip Disciplina · (opcional) HTML Cómo Leer |
| `Dashboard\Mapa` | Inscripciones Mapa · Personas Mapa · Texto Mapa Excluidos |

**Reglas de las medidas HTML:**

- Solo HTML y CSS en línea, y SVG para mancuernas y barras. Sin JavaScript ni recursos externos.
- Los textos de datos se escapan con `SUBSTITUTE` (`&`, `<`, `>`).
- Las listas se arman con `CONCATENATEX` ordenado por `disciplina_orden` o `grupo_orden`.
- Cada una funciona con 1 o N periodos y cualquier filtro. Si no hay datos, muestra "Sin registros para esta selección", y sin periodo anterior, "sin semestre previo".
- Los valores del semestre anterior se calculan dentro de cada medida con `DATEADD(-6, MONTH)`, como las medidas de Tiempo existentes.
- Las medidas antiguas (`Lectura …`, `KPI …`, `Texto …`) **no se tocan**.

---

## 6. Interactividad

- **Navegador** nativo en la barra lateral, con Inicio y las 6 páginas.
- **Segmentadores** sincronizados (`syncGroup`) en las páginas 1–5 y la Ficha.
- **Limpiar filtros:** un marcador "Limpiar filtros" que guarda solo los datos (sin página actual ni pantalla) y deja Último semestre y las demás en Todas. Si no funciona entre páginas, hago un marcador por página.
- **Parámetros de campo** en botones (Perfil, Disciplinas y Ficha).
- **Tooltip disciplina** asignado a los visuales nativos por disciplina.
- **Obtención de detalles:** la Ficha se abre desde la matriz y el árbol (grupo_artistico) y tiene botón Volver.
- **Interacciones:** los KPI, textos y lecturas responden a todos los filtros. Las series usan `Eje_Periodo`, así que nunca se recortan.
- **Accesibilidad:** `altText` en cada visual, `tabOrder` de arriba abajo y de izquierda a derecha, y contraste AA (texto blanco sobre `#0E4D2C`, gris `#5B6B62` sobre blanco).
- **Opcional:** panel "Cómo leer este tablero" con un botón (i) y marcadores de mostrar y ocultar.

## 7. Orden de trabajo

1. **Requisitos** (Juan): logos, HTML Content, Azure Maps, idioma en español y página `_plantillas` → guarda y me avisa.
   - Verifico: los archivos en `recursos\`, el identificador del visual en `report.json` y los `visual.json` de las plantillas.
   - Muestreo el verde del logo.
2. **Copia de seguridad:** `02-PowerBI\pbip\` → `02-PowerBI\pbip_backup_20261111_HHMM\`.
3. **Modelo** (Desktop abierto, MCP), en este orden:
   - Columnas.
   - Tablas.
   - Medidas por carpeta.
   - Consultas DAX de la sección 9 y pruebas de cada medida HTML: sin filtro, 2025-1, 2025-2, Danza Urbana en 2025-2 y un grupo con menos de 5 personas.

   Después, Juan guarda con **Ctrl+S** y **cierra** Desktop.
4. **Informe** (Desktop cerrado):
   - Tema, estructura común y ocultar las páginas antiguas.
   - Construyo **Página 1 · Resumen** → valido el JSON contra cada `$schema` (Python + jsonschema, esquemas descargados al scratchpad).
   - Juan abre, guarda la captura en `img\revision\` y cierra **sin guardar**.
   - Leo la captura → reviso la lista de la sección 8 → corrijo.
5. El mismo ciclo, **página por página**: 2 → 3 → 4 (revisar que los puntos del mapa caigan en Colombia; si alguno cae mal, `latitud` y `longitud` de DIVIPOLA/DANE en la hoja `municipios` de `catalogos.xlsx`, con la fuente citada) → 5 → 6 → Portada → Tooltip → Ficha.
6. Marcadores, sincronización, interacciones, texto alternativo y orden de tabulación; captura de prueba de "Limpiar filtros" y del drillthrough.
7. Juan aprueba → borro las páginas `panorama`, `oferta`, `participantes`, `permanencia`, `metodo` y `_plantillas`.
8. **Documentación:**
   - `03-Documentacion\06_dashboard.md`: por página (pregunta, visuales, interacciones y decisiones), sistema de diseño y capturas sugeridas con el paso a paso de cada componente.
   - Actualizo `03_modelo_estrella.md`.
   - Fila v2.0 en la bitácora de `00_estructura_proyecto.md` (responsable: Juan Manuel).
9. **Informe final** (5 puntos de la instrucción). El `.pbix` solo si Juan lo pide.

Si una página necesita una medida nueva más adelante, se vuelve al paso 3: Desktop abierto, MCP, Ctrl+S y cerrar.

## 8. Verificación

- **Datos:** las consultas DAX de la sección 9 dan los valores de la tabla 1 (con la definición estricta). Si algo no coincide, me detengo y lo informo; no ajusto cifras.
- **JSON:** cada `.json` se valida contra su `$schema` antes de pedir la captura. Los `visual.json` de tipos nuevos copian la estructura de `_plantillas`.
- **Visual:** cada captura se revisa contra la lista de la sección 8:
  - Ningún texto cortado y tarjetas del mismo alto.
  - Verde institucional y colores de disciplina.
  - "n = …" en cada visual.
  - Píldoras correctas, con "sin semestre previo" en 2025-1.
  - Danza Urbana como "Sin datos".
  - Nada en inglés ni "(En blanco)".
  - Sin datos personales.
- **Interacción** (con capturas):
  - Semestre en 2025-1: las series siguen completas y los KPI muestran "sin semestre previo".
  - Disciplina = Teatro: todo se filtra.
  - Limpiar filtros vuelve a Último semestre.
  - Drillthrough de "Quynza" y vuelta con Volver.
  - Tooltip sobre Música.

## 9. Riesgos y cómo se manejan

| Riesgo | Manejo |
|---|---|
| "All" y la coma decimal dependen del idioma de Desktop | Requisito 5. Si el idioma no lo resuelve, títulos claros y evitar que se vea "All". |
| Power BI no colorea por medida columnas apiladas que tienen leyenda | En el gráfico apilado, el semestre elegido se marca con la etiqueta del total y el subtítulo. En los gráficos de una serie, con `Color Periodo (serie)`. |
| Etiquetas personalizadas ("+2,8 pp · 69→15") según la versión de Desktop | Si no se pueden, la etiqueta va al tooltip y el subtítulo, o paso ese visual a HTML. |
| HTML Content dentro de la página de tooltip | Alternativa nativa (sección 4.9). |
| Geocodificación ambigua ("Córdoba, Córdoba", "El Bordo") | Revisión en la captura y, si hace falta, coordenadas de DIVIPOLA. |
| El marcador "Limpiar filtros" entre páginas | Alternativa: un marcador por página. |
