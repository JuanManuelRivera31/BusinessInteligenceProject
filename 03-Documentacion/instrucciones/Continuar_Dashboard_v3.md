# Continuar · Dashboard Arte y Cultura v3

> Punto de guardado del 12/11/2026, 14:25. Lee este archivo primero al retomar. Después lee `Plan_Dashboard_v2.md` (bitácora de avance) y `Analisis_BI_Dashboard_v3.md` (diagnóstico y reglas de dinamismo).

## 0e. 14/11/2026 (ESTADO VIGENTE)

- Hecho: Limpiar (acción ClearAllSlicers), portada `p0_portada` (`HTML Inicio`), tooltip `tt_disciplina` (v3), prueba de año nuevo P0–P6 (corrigió % en blanco cuando el numerador es 0 y plurales; `v3i.dax`, `v3j.dax`, `patch_cierre.py`).
- Limpieza: borradas las 6 páginas antiguas y 76 medidas de presentación sin uso (`medidas_sin_uso.py`); respaldo en `02-PowerBI/pbip_backup_20261114_limpieza`. Modelo 146 medidas; informe 137 archivos, 0 errores. Documentación: `03-Documentacion/06_dashboard.md`.
- Juan confirmó (`p0_a`): portada, tarjetas, menú y Limpiar funcionan; tooltip probado. Punto 6 (ficha del grupo, nombres cortos de facultad) en espera; se conservaron `HTML Contexto/KPI/Lectura Grupo` y `% Personas Nuevas` para la ficha.

## 0d. 13/11/2026, 16:20

- Revisadas `p3_d`, `p4_b`, `p5_a`. Ajustes en `v3f.dax` (modelo 204 medidas) y `patch_rev2.py`; informe 0 errores. Luego p3_e/p4_c/p5_b: Ver por revertido a p3_d (título dinámico con parámetro de campo = error de clave compuesta; medida borrada), procedencia por semestre y grupos en HTML (`v3g.dax`, `patch_rev3.py`), verificado con capturas propias. Capturas `p3_f`, `p4_d`, `p5_c`: P3, P4 y P5 aprobadas. Decimal con punto en visuales nativos = Windows en en-US (no es del informe).
- P6 Calidad y método escrita (`v3h.dax`, `patch_p6.py`; modelo 220 medidas; informe 194 archivos, 0 errores) y verificada con captura propia. Falta captura de Juan `p6_a`.
- P6 aprobada (`p6_a`). Banda de filtros opción C en las 6 páginas: fondo `HTML Banda Filtros` (`gen_banda.py`) + segmentadores nativos sin borde (`patch_banda.py`); verificada con captura propia.
- Luego: P0 Inicio, tooltip, ficha, botón Limpiar; prueba de año nuevo de P3–P6.

## 0c. 13/11/2026, 13:10

- P4 Procedencia y P5 Permanencia escritas (modelo 201 medidas; informe 173 archivos, 0 errores). Medidas P5 en `herramientas_dashboard3e.dax`, página en `patch_p5.py`.
- Falta revisar capturas `p3_c`, `p4_a` y `p5_a`. Luego: P6 Calidad, P0 Inicio, tooltip, ficha, botón Limpiar.

## 0b. Actualización 12/11/2026, 23:15 (ESTADO VIGENTE)

- **Prueba de año nuevo: ✅ superada** (capturas `prueba2026_p1` y `prueba2026_p2`, más consultas DAX con `herramientas_dashboard\prueba_2026.dax`).
  - Calendario de 2025-01-01 a 2026-12-31.
  - "Último semestre" = 2026-1, anterior = 2025-2.
  - Mismo semestre del año anterior (2025-1) = 308; variación interanual −99 %.
  - Acumulado reiniciado (3).
  - `Eje_Periodo` con 3 semestres.
  - La fila "Sin periodo" (jul–dic 2026, sin datos) queda filtrada por `periodo_con_datos`.
  - Disciplinas sin datos en 2026-1 → "sin datos".
  - Tilde de "Último" ✔ con Segoe UI.
  - 0 medidas con error.
  - **Hallazgo de calidad:** el archivo de prueba trae el grupo "Formaci?n en Guitarra" (con "?" literal en la fuente), que crea un grupo nuevo. Se arregla con una variante en la hoja `grupos_artisticos` del catálogo. Mostrarlo en P6 como "grupos no catalogados".
- **Informe (escrito con el proyecto real cerrado; 132 JSON, 0 errores de esquema):**
  - P2: el árbol de descomposición no cabía en 216 px y se reemplazó por "Inscripciones por disciplina en el tiempo" (líneas sobre `Eje_Periodo`).
  - Tema: `dataColors` 6–8 con la paleta ampliada.
  - **P3 · Perfil construida** (22 visuales): KPI ×5, pirámide, "Ver por" con menú desplegable, cambio por facultad en pp con color fx, programas (HTML) y "Perfil en el tiempo" (HTML).
- **Pendiente en el modelo real (MCP, con Desktop abierto):** crear o actualizar las medidas de `herramientas_dashboard3c.dax`.
  - Crear: `SVG Ícono Estudiantes`, `SVG Ícono Apoyo`, `SVG Ícono Escudo`, `HTML Encabezado Perfil` y `HTML Perfil Tiempo`.
  - Actualizar: `HTML KPI Perfil` y `HTML Mancuerna Programas`.
  - Hasta entonces, P3 muestra 2 visuales rotos (es lo esperado).
- **Siguiente paso de Juan:**
  1. Cerrar la copia aislada sin guardar.
  2. Abrir `02-PowerBI\pbip\proyecto.pbip` y dejarlo abierto.
- **Siguiente paso de Claude:**
  1. Crear las medidas.
  2. Pedir las capturas `p2_b` y `p3_a`.
  3. Pedir que Juan guarde con Ctrl+S y cierre.
- **Navegador:** en Power BI Desktop (modo edición) los botones se usan con **Ctrl + clic**; con un clic normal funcionan en la vista de lectura o en el servicio.

## 0. Actualización 12/11/2026, 22:40

- **Capturas `p1_h` y `p2_a` revisadas.** ✔ Página 2: KPI, mancuerna, matriz (Var. en verde y rojo) y barras con el parámetro de campo y color por disciplina.
- **Corregido** (informe y tema, con Desktop cerrado; 109 JSON con 0 errores):
  - Las barras del semestre elegido en P1 vuelven a verde fijo, porque Power BI no aplica fx de color con dos medidas en el visual.
  - El árbol de P2 arranca expandido por disciplina (`isCollapsed: false`, `isPinned: true`).
  - La matriz usa letra de 10 pt.
  - Los botones de semestre van en Segoe UI Semibold también en el estado seleccionado, por la tilde de "Último".
- **Copia aislada regenerada** con estos cambios, en la misma ruta.
- **Siguiente paso de Juan:**
  1. Abrir la copia aislada y pulsar Inicio → Actualizar.
  2. Capturar `prueba2026_p1` y `prueba2026_p2` en `02-PowerBI\pbip\img\revision\`.
  3. Dejar Power BI abierto.
- **Siguiente paso de Claude:**
  1. Conectar por MCP a esa instancia y verificar los controles de la sección 2.
  2. Revisar las capturas.
  3. Seguir con P3 · Perfil.
- Si la tilde de "Último" sigue fallando con Segoe UI, el recurso es renombrar el valor (por ejemplo "Más reciente") en `periodo_selector` y en el filtro por defecto del segmentador.

## 1. Estado exacto

| Pieza | Estado |
|---|---|
| Modelo (TMDL) | ✅ Guardado por Juan a las 14:20. Contiene todo lo de v3 y v3b: CSS v3, íconos, medidas de tiempo, `Color Disciplina` dinámico, KPI Resumen y Disciplinas, mancuerna, encabezados y la columna `Dim_Calendario[periodo_con_datos]`. 0 medidas con error. |
| Tema `ArteCultura_tema.json` | ✅ v3: Bahnschrift, tarjetas con radio 12 y sombra, navegador en cuadrícula de 7 filas. Valida con 0 errores. |
| Página 1 · Resumen (`p1_resumen`) | 🔄 Reconstruida con los ajustes de la captura `p1_g`: botones de semestre en Segoe UI por la tilde de "Último", color por medida en las barras y filtro `periodo_con_datos`. **Falta la captura `p1_h`.** |
| Página 2 · Disciplinas y grupos (`p2_disciplinas`) | 🔄 **Recién escrita, nunca abierta en Power BI.** 21 visuales: KPI HTML, mancuerna HTML, matriz nativa, árbol de descomposición, barras con parámetro de campo y selector de métrica. **Falta la captura `p2_a`.** |
| Validación del informe | ✅ 109 JSON, 0 errores (esquemas y modelo). |
| Prueba de año nuevo | 🔄 Copia aislada **lista**, aún sin abrir: `C:\Users\juanm\AppData\Local\Temp\claude\9b77eea996ffeed2\4e68a153-dcc7-44d5-810d-f0af35946421\scratchpad\prueba_2026\02-PowerBI\pbip\proyecto.pbip`. `RutaDatos` apunta a la copia de `01-Datos`, que trae `2026-01_musica_estudiantes.xlsx` (3 registros), su fila en el mapeo y el periodo 2026-01 en el catálogo. Si la carpeta temporal se borró, se recrea con `prep_prueba.py` (ver la sección 4). |
| Páginas 3–6, Inicio, tooltip, ficha y marcadores | ⏳ Pendientes. Diseño v3 en `Analisis_BI_Dashboard_v3.md`, sección 4. |

## 2. Próximo paso (lo que Juan debe hacer)

1. Abrir `02-PowerBI\pbip\proyecto.pbip` y hacer dos capturas en `02-PowerBI\pbip\img\revision\`: **`p1_h`** (Resumen) y **`p2_a`** (Disciplinas y grupos). Cerrar **sin guardar**.
2. Prueba de año nuevo: abrir el `.pbip` de la copia aislada, pulsar **Inicio → Actualizar**, capturar Resumen y Disciplinas (`prueba2026_p1`, `prueba2026_p2`) y dejarlo abierto para que Claude consulte el modelo.

**Qué revisar en `p2_a`** (es la primera vez que se abre):
- La matriz: los encabezados, el color de "Var." y los +/−.
- El árbol: si arranca expandido en disciplina.
- Las barras con el parámetro de campo: si cambian al pulsar Inscripciones / Personas / % Continuidad y si el color sale por disciplina.
- El selector de métrica: no debe tapar el título.

**Qué debe pasar en la prueba de 2026:**
- "Último semestre" pasa a 2026-1 y el anterior es 2025-2.
- "vs 2025-1" (SAMEPERIODLASTYEAR) deja de mostrar "—".
- El acumulado se reinicia en 2026.
- Las series muestran 3 semestres.
- Las disciplinas sin datos en 2026-1 salen como "sin datos".

## 3. Reglas de trabajo (de Juan)

- **Modelo:** con Power BI abierto, solo por MCP (`powerbi-modeling-mcp`). Después Juan guarda con Ctrl+S.
- **Informe (PBIR):** solo con Power BI cerrado; si se guarda desde Desktop, se pierden las ediciones hechas en los archivos.
- **Revisión:** página por página, con una captura de Juan en `img\revision\`. Antes de pedir la captura, vista previa local de las medidas HTML.
- **Diseño:**
  - Tarjetas propias.
  - Bahnschrift en cifras y títulos (Segoe UI en botones con mayúsculas acentuadas).
  - Poco texto: sin párrafos; un hallazgo dinámico en el encabezado y "n =" como etiqueta.
- **Dinamismo:**
  - Nada escrito a mano (años ni categorías).
  - Series en `Eje_Periodo`; comparaciones con DATEADD, SAMEPERIODLASTYEAR y DATESYTD.
  - Semestres en columnas.
  - Colores por medida.
- **DAX:**
  - Los nombres de variable no distinguen mayúsculas (`k` y `K` chocan).
  - `html` e `iD` están reservados.
  - En SVG, solo coordenadas enteras.

## 4. Herramientas (copiadas a `02-PowerBI\herramientas_dashboard\`)

| Archivo | Uso |
|---|---|
| `build3.py` + `pbir.py` | Construyen las páginas en PBIR: `python build3.py "<ruta>\proyecto.Report" p1 p2`. Estructura común en `estructura()`; cada página es una función `pN()` |
| `tema_v3.py` | Aplica el tema v3 (ya aplicado) |
| `validate_report.py` / `validate_theme.py` / `strict_theme.py` | Validan contra `pbir_schemas\` y `theme_schema\`: `python validate_report.py "<Report>\definition" pbir_schemas "<SemanticModel>\definition"` |
| `preview.ps1` + `spec_*.json` | Vista previa de las medidas HTML con el modelo abierto: `-Port <puerto> -Spec spec.json -Out salida.png [-DefineFile medidas.dax]`. El puerto sale de `ListLocalInstances` del MCP |
| `dax.ps1` | Ejecuta consultas DAX por ADOMD contra el modelo abierto |
| `v3.dax`, `v3b.dax` | DAX de las medidas v3 (ya aplicadas; sirven de referencia y plantilla) |
| `prep_prueba.py` | Recrea la copia aislada: `python prep_prueba.py datos <proyecto> <destino>`, luego `python prep_prueba.py pbip <proyecto> <destino>` |

## 5. Después de la página 2

En orden, una página a la vez, con captura:

1. **P3 · Perfil**
   - 5 KPI en pp neutras.
   - Pirámide de edad y sexo.
   - "Ver por" (`Param_VerPor`).
   - Cambio de participación por facultad.
   - Mancuerna de programas sociales.
2. **P4 · Procedencia**
   - 4 KPI.
   - Mapa de Azure.
   - Columnas al 100 % por semestre.
   - Los 8 municipios principales, anterior frente al actual.
3. **P5 · Permanencia**
   - KPI.
   - Flujo grande.
   - Serie de % de continuidad por semestre.
   - Continuidad por disciplina.
   - Progresión de formación a representativo.
4. **P6 · Calidad y método**
   - Solo cifras del modelo.
   - Las constantes del ETL van como "dato del corte".
5. **Cierre**
   - Inicio (mosaicos).
   - Tooltip de disciplina.
   - Ficha del grupo (obtención de detalles desde la matriz de P2).
   - Marcador "Limpiar filtros": hoy el botón no tiene acción.
   - Texto alternativo y orden de tabulación.
6. **Final**
   - Aprobación.
   - Borrar las páginas antiguas y `_plantillas`.
   - Documentación (`06_dashboard.md`) e informe final.

Cada página nueva necesita en el modelo:
- `HTML Encabezado <Página>`.
- `HTML KPI <Página>` reescrito en v3, con mini series de 6 semestres donde aplique.
- Sus paneles HTML.

Se redactan primero en un `.dax`, se prueban con `preview.ps1 -DefineFile` y se crean por MCP.
