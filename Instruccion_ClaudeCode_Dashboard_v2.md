# Tarea: rediseñar el dashboard de Arte y Cultura con calidad profesional (v2.0)

Trabaja en español. Lee toda la instrucción y **mira todas las imágenes de referencia** antes de proponer nada. Empieza en **modo plan**: entrégame el plan (estructura de páginas, boceto de cada página con coordenadas y lista de medidas nuevas) y espera mi aprobación antes de escribir archivos.

---

## 1. Contexto

- Proyecto: `C:\Users\juanm\Downloads\Proyecto\Proyecto`
- Proyecto de Power BI en formato PBIP: `02-PowerBI\pbip\proyecto.pbip`
  - Informe (PBIR): `02-PowerBI\pbip\proyecto.Report\`
  - Modelo (TMDL): `02-PowerBI\pbip\proyecto.SemanticModel\`
- El modelo está validado y **no se rediseña**: `Fact_Inscripciones` (529 filas), `Dim_Calendario`, `Dim_Oferta`, `Dim_Persona`, `Dim_Programa`, `Dim_Ubicacion` y las medidas de las carpetas "Indicadores", "Tiempo" y "Dashboard". Solo se **agregan** medidas, columnas calculadas y tablas auxiliares para el informe.
- Datos: 2 semestres (2025-1 y 2025-2), 5 disciplinas y 13 grupos artísticos. Danza Urbana no tiene registros en 2025-2. El diseño debe verse bien con 2 periodos y **escalar solo** cuando entren 2026-1, 2026-2, etc.
- Producto: es el dashboard del libro del curso de Inteligencia de Negocios (Universidad de la Amazonia). Debe tener nivel profesional y contar una historia.

### Imágenes que debes revisar

- `02-PowerBI\pbip\img\`: estado **actual** de nuestro dashboard. Es el punto de partida y **no cumple** el nivel esperado.
- `02-PowerBI\pbip\ejemplos\`: dashboards de compañeros. Son el **nivel de referencia**. Hay dos estilos:
  - **Estilo A** (imágenes `9.31.17`): banda superior verde oscuro con "UNIAMAZONIA - BIENESTAR" e indicador de página; segmentadores de botones arriba; tarjetas KPI con borde superior de color y etiqueta ("KPI 01", "ALERTA").
  - **Estilo B** (imágenes `9.34.20`), **el preferido**:
    - Barra lateral verde con el logo de la universidad y navegación entre páginas.
    - Título de página + pregunta guía.
    - Banda de filtros con desplegables, "Comparar con" y la etiqueta "Fecha de corte".
    - Texto de contexto ("Leyendo 2026-1 frente a 2025-2 · 41 inscripciones · 40 personas").
    - KPI con píldoras de variación (▲/▼ en verde y rojo) y la base "n = …".
    - Mapa de procedencia con burbujas, gráficos de mancuerna (dumbbell), barras divergentes en puntos porcentuales, pirámide de edad y sexo, 100 % apilado, tarjetas de estado ("Sin datos", "Revisar") y línea actual frente al semestre anterior punteada.

**Toma lo mejor de ambos, con base en el estilo B. No copies textos ni datos de ellos**: tienen más periodos que nosotros y otro modelo.

### Problemas del dashboard actual (no repetirlos)

1. Títulos de página cortados: cuadros de texto más bajos que la fuente.
2. Valor de un KPI truncado ("Inscripciones en el semestre").
3. Tema genérico azul (Fluent); sin verde institucional ni logos.
4. Solo barras planas: sin mapa, sin comparaciones visuales, sin jerarquía visual.
5. Un solo segmentador por página; sin navegación, sin "limpiar filtros", sin sincronización.
6. Segmentadores que muestran "All" en inglés.
7. Cuadro "Lectura clave" con fondo gris resaltado; mucho espacio vacío; tarjetas de alturas desiguales.
8. Página "Datos y método" hecha solo de texto.

**Lo que sí se conserva:**
- El enfoque narrativo: medidas `Lectura …`, `Nota Comparabilidad` y `Texto Var …`.
- La variación comparable, que excluye disciplinas sin datos en ambos semestres.
- La supresión de grupos de menos de 5 personas en los gráficos de perfil.
- Explicar siempre la base ("n = …").

---

## 2. Requisitos previos (los hace Juan a mano; verifícalos antes de empezar)

1. **Logos** en `02-PowerBI\pbip\recursos\`:
   - `logo_uniamazonia_blanco.png`: versión blanca o clara, para el fondo verde.
   - `logo_uniamazonia_color.png`: versión a color, para la portada.

   Si no están, **detente y pídemelos**. No dibujes un logo ni uses uno inventado.
2. **Visual HTML Content** (de Daniel Marsh-Patrick, AppSource) agregado al informe desde Power BI Desktop (Insertar → Más objetos visuales → De AppSource → "HTML Content") y guardado. Comprueba en `proyecto.Report\definition\report.json` que aparece registrado y **lee de ahí el identificador exacto del visual**; no lo adivines. Si no está, detente y pídemelo.
3. **Mapa:** en Power BI Desktop, Archivo → Opciones → Global → Seguridad, deben estar habilitados el objeto visual de Azure Maps y los mapas.
4. **Copia de seguridad** de toda la carpeta `02-PowerBI\pbip\` como `02-PowerBI\pbip_backup_AAAAMMDD_HHMM\` antes de cualquier cambio.

---

## 3. Forma de trabajo (obligatoria)

- **Cambios de modelo** (medidas, columnas, tablas): con Power BI Desktop **abierto** sobre `proyecto.pbip` y el MCP `powerbi-modeling-mcp` conectado. Después, pídeme guardar con Ctrl+S.
- **Cambios de informe** (páginas, visuales, tema, marcadores): editando los archivos PBIR **con Power BI Desktop cerrado**. Si Desktop está abierto, guardar en Desktop sobreescribe tus cambios. Antes de editar archivos del informe, pídeme que cierre Desktop y espera mi confirmación.
- Cada `.json` debe cumplir el `$schema` que declara. Copia la estructura de los `visual.json` existentes en lugar de inventarla. Valida el JSON antes de pedirme que abra el informe.
- **Ciclo de revisión visual:** no puedes ver Power BI renderizado. Después de terminar **cada página**:
  1. Pídeme que abra el `.pbip` y guarde una captura en `02-PowerBI\pbip\img\revision\`.
  2. Lee la captura.
  3. Compárala con la lista de control de la sección 8.
  4. Corrige antes de pasar a la siguiente página.

  No hagas todas las páginas de una vez.
- Construye las páginas nuevas sin borrar las actuales. Cuando yo apruebe las nuevas, elimina las antiguas (`panorama`, `oferta`, `participantes`, `permanencia`, `metodo`).
- No muestres nombres, documentos, correos ni teléfonos en ningún visual. Nada de tablas de personas.

---

## 4. Sistema de diseño

### 4.1 Lienzo y retícula

- Páginas de **1280 × 720** (16:9). Retícula de 8 px, márgenes de 12 px entre tarjetas y esquinas redondeadas de 8 px. Sombra sutil, o borde de 1 px `#DDE5E0`, en las tarjetas.
- Plantilla para todas las páginas de análisis:

| Zona | Posición (x, y, ancho, alto) | Contenido |
|---|---|---|
| Barra lateral | 0, 0, 176, 720 | Fondo verde oscuro; logo blanco arriba (≈128 × 96); navegador de páginas; pie "Bienestar Universitario · Área de Arte y Cultura" |
| Encabezado | 188, 8, 1080, 56 | Título de la página (20 pt, negrita) + pregunta guía (11 pt, gris); a la derecha, la etiqueta "Fecha de corte" |
| Banda de filtros | 188, 70, 1080, 52 | Contenedor verde muy claro con segmentadores desplegables, botón "Limpiar filtros" y texto de contexto dinámico |
| Fila de KPI | 188, 130, 1080, ~104 | 3 o 4 tarjetas de igual alto |
| Cuerpo | 188, 242, 1080, ~470 | 2 filas de visuales; una tarjeta "Lectura clave" por página |

### 4.2 Color

**Toma el verde exacto del logo** (muestrea el píxel dominante de `logo_uniamazonia_color.png`). Si no se puede, usa estos valores:

| Rol | Color |
|---|---|
| Verde institucional oscuro (barra lateral, títulos) | `#0E4D2C` |
| Verde principal (serie principal, seleccionado) | `#1E7B45` |
| Verde medio | `#4FA374` |
| Verde claro (banda de filtros, rellenos) | `#E6F2EA` |
| Fondo de página | `#F4F7F5` |
| Tarjetas | `#FFFFFF` |
| Texto principal / secundario | `#1F2A24` / `#5B6B62` |
| Positivo / negativo / neutro | `#1E7B45` / `#C0392B` / `#8A9A90` |
| Acento (alertas, "Revisar") | `#D98E04` |

- **Colores fijos por disciplina, iguales en todo el informe:** Música `#1E7B45`, Danza Folclórica `#C98A1B`, Salsa y Bachata `#C0504D`, Danza Urbana `#2F6DB5`, Teatro `#7B4FA0`.
- Modalidad: Formación `#1E7B45`, Representativo `#0E4D2C`, Extensión `#A8D5BA`.
- Periodo actual en verde principal; periodo anterior en gris `#B7C4BC`, o con línea punteada.

### 4.3 Tipografía

- Segoe UI (o Segoe UI Semibold).
- Tamaños: título de página 20 pt; título de tarjeta 11–12 pt seminegrita; subtítulo de tarjeta 9 pt gris (qué mide y la base "n = …"); número KPI 28–32 pt; etiquetas de datos y ejes, mínimo 9 pt.
- Ningún texto puede quedar cortado: el alto de cada contenedor tiene que alcanzar para su contenido.

### 4.4 Tema

Reescribe `StaticResources\RegisteredResources\ArteCultura_tema.json` con:
- `dataColors`, que empiece por las 5 disciplinas en el orden de arriba.
- Fondos y textos.
- Estilos de visual por defecto: títulos, subtítulos, bordes, sombra, radio, fuente y etiquetas de datos.
- Segmentadores sin bordes pesados.

El tema debe hacer la mayor parte del trabajo de estilo, para que los `visual.json` queden limpios.

### 4.5 Componentes reutilizables

- **Tarjeta KPI (HTML):**
  - Título.
  - Valor grande.
  - Píldora de variación frente al semestre anterior: ▲ con fondo verde claro y texto verde si mejora; ▼ con fondo rojo claro y texto rojo si empeora; "sin semestre previo" en gris.
  - Línea de base: "n = 200 personas · 2025-2".
- **Lectura clave (HTML):** 2–4 frases dinámicas con las cifras en negrita y en color, más una línea final "Qué hacer:" con una acción sugerida. Sin fondos grises.
- **Etiqueta de estado (HTML):** "Sin datos" (gris, punteado), "Revisar" (ámbar), "Crece" o "Cae" (verde o rojo).
- **Texto de contexto (HTML o tarjeta):** "Leyendo 2025-2 frente a 2025-1 · 221 inscripciones · 200 personas".
- **Fecha de corte (HTML):** "Con datos de 2025-1 a 2025-2", calculado del primer al último periodo con datos.

---

## 5. Uso del visual HTML Content

Puedes y debes usarlo donde aporte lo que los visuales nativos no logran: KPI con píldoras, narrativa, mancuernas, listas de estado, embudo de calidad y encabezados.

- El HTML se genera con **medidas DAX** en la carpeta `Dashboard\HTML`, con un nombre que empiece por `HTML …`.
- Solo HTML y CSS en línea, y SVG en línea para mancuernas y barras pequeñas. **Nada de JavaScript** ni recursos externos (fuentes, imágenes o URL).
- Escapa los textos que vienen de datos (`&`, `<`, `>`).
- Las listas por categoría (mancuernas, estados) se arman con `CONCATENATEX` ordenado por la columna de orden del modelo.
- Cada medida HTML tiene que funcionar con cualquier combinación de filtros y con 1 o N periodos, y mostrar un mensaje amable cuando no hay datos ("Sin registros para esta selección").
- **Los gráficos con los que el usuario filtra son visuales nativos**, porque el HTML no filtra a otros visuales. El HTML complementa; no reemplaza la interacción.

---

## 6. Interactividad

1. **Navegación:**
   - Visual "Navegador de páginas" nativo en la barra lateral: botones blancos con texto verde para la página activa y contorno blanco para las demás.
   - Botón "Volver" en la página de obtención de detalles (drillthrough).
2. **Segmentadores**, sincronizados entre páginas (sincronización de segmentaciones):
   - **Semestre:** botones horizontales. Agrega en `Dim_Calendario` la columna calculada `periodo_selector`, que vale `"Último semestre"` para el periodo más reciente con datos y el `periodo_nombre` para los demás. Selección única, con "Último semestre" seleccionado por defecto. Así el informe siempre abre en el semestre más reciente, también cuando entre 2026.
   - **Disciplina, Modalidad, Público/Estamento y Facultad:** desplegables con búsqueda y selección múltiple, con el texto "Todas" en lugar de "All". Si no se puede cambiar ese texto, usa títulos de segmentador claros y evita que se vea "All".
   - Botón **"Limpiar filtros"**, con un marcador que restablece los segmentadores sin tocar la página.
3. **Parámetros de campo:**
   - En Perfil: "Ver por" con Facultad, Sexo, Rango de edad, Estamento, Programa social y Pertenencia étnica.
   - En Disciplinas: una métrica intercambiable entre Inscripciones, Personas y % Continuidad.

   Créalos por MCP como tablas calculadas con `NAMEOF` y los metadatos de parámetro de campo, y muéstralos como botones.
4. **Información sobre herramientas personalizada:** página oculta "Tooltip disciplina" (aprox. 320 × 240) con las personas, las inscripciones, la variación y una mini comparación entre semestres de la disciplina sobre la que se pasa el mouse. Asígnala a los visuales por disciplina.
5. **Obtención de detalles:** página "Ficha del grupo artístico" (con `grupo_artistico` como campo de detalle):
   - KPI del grupo.
   - Perfil (sexo, edad, facultad y programa social, con supresión de menos de 5).
   - Procedencia.
   - Continuidad del grupo.
   - Lectura clave.
   - Sin datos personales.
6. **Marcadores:** "Limpiar filtros" y, si te da el tiempo, un panel "Cómo leer este tablero" que se abre y cierra con un ícono (i).
7. **Interacciones:** revisa las interacciones de edición. Los KPI y textos de contexto **sí** responden a los filtros. Los gráficos de serie histórica **no** se filtran por el segmentador de semestre (se resalta el semestre seleccionado), para que siempre se vea la evolución.
8. **Accesibilidad:** texto alternativo en cada visual, orden de tabulación lógico y contraste suficiente.

---

## 7. Historia y páginas

La historia avanza en este orden: **qué pasó → dónde → quiénes → de dónde → quiénes se quedan → cuánto confiar**. Cada página tiene título, pregunta guía, KPI, gráficos, "Lectura clave" y una acción sugerida.

### Página 0 · Portada (sin barra lateral)
- Fondo verde institucional, logo a color o blanco, título del proyecto, subtítulo "Inscripciones a los grupos de Arte y Cultura · Bienestar Universitario · Universidad de la Amazonia", "Con datos de 2025-1 a 2025-2" (dinámico) y nombres de los autores (Juan Manuel y Nicolás).
- 5 mosaicos (botones) que llevan a cada página, cada uno con su cifra principal (HTML o botón con texto dinámico).

### Página 1 · Resumen — "¿Cuánta gente atiende Arte y Cultura y cómo cambió este semestre?"
- **KPI (HTML):**
  - Personas en el semestre (200; ▼ −31,3 %).
  - Inscripciones (221; ▼ −28,2 %).
  - Variación comparable (−17,4 %), con la nota de qué disciplinas excluye.
  - Continuidad (31,6 %; 92 de 291).
- **Inscripciones por semestre y disciplina:** columnas apiladas con colores por disciplina y total encima; se resalta el semestre seleccionado.
- **Actual frente a semestre anterior:** línea de personas por periodo; el semestre anterior va punteado (`Personas Semestre Anterior`). Escala con N periodos.
- **¿De dónde vienen?:** anillo Florencia / resto del Caquetá / fuera del Caquetá, con el total en el centro.
- **Modalidad:** barras apiladas al 100 % de Formación / Representativo / Extensión por semestre.
- **Lectura clave:** reutiliza y mejora `Lectura Panorama`.

### Página 2 · Disciplinas y grupos — "¿Qué oferta crece, cuál pierde y dónde conviene actuar?"
- **KPI:**
  - Inscripciones del semestre con su píldora.
  - Personas que continúan (%).
  - Personas en varias disciplinas (9 en 2025-1 y 8 en 2025-2).
  - Grupos activos.
- **Cambio por disciplina (HTML mancuerna):** cada disciplina con su punto de 2025-1 (gris) y 2025-2 (verde), el % de cambio y una etiqueta de estado. Danza Urbana sale como "Sin datos en 2025-2", nunca como caída a 0.
- **Matriz oferta:** Disciplina → Modalidad → Grupo artístico × Semestre, con barras de datos y formato condicional en la variación (verde/rojo). Se puede expandir y contraer.
- **Árbol de descomposición:** inscripciones → disciplina → modalidad → grupo → público.
- **Continuidad por disciplina:** barras con la línea del promedio general.
- **Lectura clave:** dónde crecer y dónde revisar.

### Página 3 · Perfil — "¿A quiénes atendemos y cómo cambia ese perfil?"
- **KPI:**
  - % mujeres, sobre personas con sexo registrado (≈ 46,6 % en 2025-1 y ≈ 54,0 % en 2025-2).
  - % estudiantes.
  - % con programa social.
  - % que se declara víctima (44,3 %, con su base).
  - Edad promedio.

  Cada KPI con su píldora en puntos porcentuales (pp) frente al semestre anterior.
- **Pirámide de edad y sexo:** barras divergentes, hombres a la izquierda y mujeres a la derecha, por rango de edad. Agrega la columna calculada `rango_edad` con su orden: Menos de 18, 18–20, 21–24, 25–29, 30 y más, Sin dato.
- **"Ver por" (parámetro de campo):** barras de personas por la dimensión elegida, con supresión de menos de 5.
- **Cambio de participación por facultad (pp):** barras divergentes en puntos porcentuales frente al semestre anterior, con "n anterior → n actual" en la etiqueta.
- **Programas sociales (HTML mancuerna):** % de 2025-1 frente a 2025-2 por beneficio.
- **Estamentos de no estudiantes:** barras (docente, egresado, administrativo, pensionado, extensión social). En `Dim_Programa`, los no estudiantes deben aparecer como "No aplica (no estudiante)" y no como "(En blanco)"; usa una columna calculada para mostrarlo así.
- **Lectura clave.**

### Página 4 · Procedencia — "¿De dónde vienen los participantes?"
- **KPI:**
  - % de inscripciones de fuera de Florencia (29,2 % en 2025-1 y 24,9 % en 2025-2).
  - % de fuera del Caquetá (≈ 16 %).
  - Municipios distintos (40 y 32).
  - Departamentos (14 y 13).
- **Mapa (Azure Maps, burbujas):** tamaño por inscripciones y color verde. En `Dim_Ubicacion`:
  - Agrega la columna `ubicacion_mapa` = `municipio & ", " & departamento & ", Colombia"`, con categoría de datos **Lugar**.
  - Pon la categoría **Ciudad** en `municipio` y **Estado o provincia** en `departamento`.

  Revisa en la captura que ningún punto caiga fuera de Colombia. Si alguno cae mal, agrega `latitud` y `longitud` a la hoja `municipios` del catálogo con coordenadas oficiales (DANE/DIVIPOLA), cítame la fuente y úsalas en el mapa.
- **De dónde vienen, por periodo:** columnas apiladas Florencia / resto del Caquetá / fuera del Caquetá.
- **Municipios fuera de Florencia:** barras agrupadas 2025-1 (gris) frente a 2025-2 (verde) en % de las inscripciones de fuera, con la diferencia en pp a la derecha.
- **Lectura clave.**

### Página 5 · Permanencia — "¿Quiénes se quedan, quiénes llegan y quiénes avanzan?"
- **KPI:** personas del semestre anterior (291), continúan (92 · 31,6 %), no continúan (199) y nuevas (108 · 54 %).
- **Flujo de personas (HTML o barras):** semestre anterior → {continúan, no continúan}; semestre actual = continúan + nuevas. Proporciones correctas y cifras visibles.
- **Continuidad por disciplina:** barras ordenadas con su base, y "Sin datos" donde corresponda.
- **Personas que continúan y nuevas, por disciplina:** barras apiladas.
- **Progresión de formación a representativo:** KPI (7 personas en 2025-2) y su explicación.
- **Lectura clave.**

### Página 6 · Calidad y método — "¿Cuánto podemos confiar en estas cifras?"
- **Embudo del ETL (HTML):** 18 archivos originales → 14 archivos crudos → 540 registros → 529 inscripciones → 399 personas. Usa medidas o constantes documentadas; lo que no esté en el modelo va como texto fijo con su fuente.
- **Correcciones aplicadas (barras), a partir de las banderas del hecho:** bloque desplazado, escala de promedio corregida, peso y estatura corregidos, fecha inválida, documento faltante y nombre partido.
- **Cobertura de catálogos:** % de inscripciones de estudiantes con facultad (100 %) y % con departamento (100 %).
- **Tarjetas** de fuentes, privacidad (supresión de menos de 5, sin datos personales), limitaciones y cómo actualizar.
- Debe verse como una página de dashboard, no como un documento.

### Páginas ocultas
- "Tooltip disciplina".
- "Ficha del grupo artístico" (obtención de detalles).

---

## 8. Lista de control de calidad (por cada captura)

- [ ] Ningún texto cortado: títulos, KPI, etiquetas, ejes y leyendas se leen completos.
- [ ] Alineación a la retícula; tarjetas de la misma fila con el mismo alto; márgenes iguales.
- [ ] Verde institucional y logos presentes; colores de disciplina iguales en todas las páginas.
- [ ] Cada visual con título y subtítulo que dice qué mide y su base ("n = …").
- [ ] KPI con su píldora de variación correcta (signo, color y "sin semestre previo" en 2025-1).
- [ ] Danza Urbana en 2025-2 aparece como "Sin datos", nunca como 0 o caída.
- [ ] Nada en inglés ("All", "Blank", "Total" sin traducir).
- [ ] Sin "(En blanco)" visibles: los vacíos tienen una etiqueta en español.
- [ ] Interacciones lógicas: los segmentadores filtran lo que deben, y las series históricas no se rompen con el segmentador de semestre.
- [ ] Cifras clave coinciden con el modelo: 200 / 291 / 92 / 108 / 399 / 529 / 44,3 % (2025-2 donde aplique).
- [ ] No más de 12–14 elementos visibles por página, sin contar formas.
- [ ] Sin datos personales.

---

## 9. Validación de datos

Después de crear las medidas nuevas, ejecuta consultas DAX y compara:

| Control | Esperado |
|---|---|
| Personas / inscripciones 2025-2 | 200 / 221 |
| Personas / inscripciones 2025-1 | 291 / 308 |
| Personas en el año | 399 |
| Continúan / nuevas / no continúan (2025-2) | 92 / 108 / 199 |
| % Victimas (total) | 44,3 % |
| % inscripciones fuera de Florencia | 29,2 % (2025-1) · 24,9 % (2025-2) |
| % inscripciones fuera del Caquetá | 16,2 % · 16,3 % |
| Municipios distintos | 40 · 32 (47 en total) |
| Departamentos distintos | 14 · 13 |
| % mujeres (personas con sexo registrado) | ≈ 46,6 % · ≈ 54,0 % (puede variar ± 1 pp según la definición; explica tu cálculo) |
| Personas en más de una disciplina | 9 · 8 |
| Formación (2025-1) → representativo (2025-2) | 7 personas |

Si algo no coincide, detente e infórmalo con el detalle; no ajustes cifras para que cuadren.

---

## 10. Entregables y documentación

1. El informe PBIP con las páginas nuevas aprobadas y las antiguas eliminadas.
2. Medidas nuevas organizadas en carpetas: `Dashboard\KPI`, `Dashboard\HTML`, `Dashboard\Textos`, `Dashboard\Formato` (colores condicionales) y `Dashboard\Mapa`. Cada una con su descripción.
3. **`03-Documentacion\06_dashboard.md`**, para el capítulo del libro. Por cada página:
   - La pregunta que responde.
   - Cada visual: tipo, campos, medidas y por qué se eligió.
   - Las interacciones.
   - Las decisiones de diseño (color, supresión, comparabilidad).

   Agrega una sección con el **sistema de diseño** y otra con la **lista de capturas sugeridas para el libro**, con el paso a paso de cada componente: tema, navegación, segmentadores, parámetros de campo, HTML Content, mapa, tooltip, drillthrough y marcadores.
4. Actualiza `03_modelo_estrella.md`: columnas calculadas, tablas de parámetros y carpetas de medidas.
5. Agrega una fila a la bitácora de `00_estructura_proyecto.md` (versión 2.0, responsable "Juan Manuel").
6. Copia `proyecto.pbix` actualizado (Archivo → Guardar como, desde el `.pbip`) solo si te lo pido.

## Informe final

1. Páginas creadas y lo que contiene cada una.
2. Medidas, columnas y tablas nuevas.
3. Resultado de la validación de la sección 9.
4. Pasos que tuve que hacer a mano y los que quedan pendientes.
5. Problemas o limitaciones detectados.
