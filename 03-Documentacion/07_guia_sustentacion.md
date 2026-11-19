# Guía de sustentación · Dashboard Arte y Cultura

Las cifras son de los datos reales (2025-1 y 2025-2). El archivo de 2026-1 es de prueba y no forma parte de la historia.

## 1. La historia en una frase

> En 2025-2 el área atendió a 200 personas, un 31 % menos. La mayor parte de esa caída no es real: Danza Urbana no entregó archivo. El problema de fondo no es atraer gente, porque la mitad del semestre fueron personas nuevas. **El problema es retenerla:** solo 1 de cada 3 volvió, y en los procesos de formación se pierden 3 de cada 4.

## 2. Hilo narrativo (una pregunta por página)

| # | Página | Pregunta | Lo que muestran los datos | Mensaje para el jurado |
|---|---|---|---|---|
| 0 | Inicio | ¿Qué hay aquí? | 6 cifras: 200 personas, 11 grupos activos, 54 % mujeres, 25 % de fuera de Florencia, 32 % volvió, 98 % de inscripciones completas | "Cada tarjeta es una pregunta y abre su página" |
| 1 | Resumen | ¿Cuánta gente participa? | 291 → 200 personas (−31,3 %) y 308 → 221 inscripciones. Sin Danza Urbana, la caída comparable es −17,4 %. En 2025 hubo 399 personas distintas y 529 inscripciones | "La caída cruda exagera. Separé lo real de lo que es falta de reporte" |
| 2 | Disciplinas y grupos | ¿Qué oferta crece y cuál cae? | Música lidera (115 → 89, 40 % del semestre). Danza Folclórica 72 → 58. Salsa y Bachata 51 → 54 (+6 %). Teatro 16 → 20 (+25 %). Danza Urbana sin datos en 2025-2. Los grupos activos se mantienen en 11 | "Crecen las disciplinas pequeñas y caen las grandes" |
| 3 | Perfil | ¿A quiénes atendemos? | 54 % mujeres (+7,4 pp), 86 % estudiantes y edad promedio 21,9. Dos de cada tres tienen un programa social (Gratuidad 31 %, Renta Joven 20 %). 39 % son víctimas del conflicto. Educación es la facultad con más personas (60). Ingeniería pierde 6,9 pp y Agropecuarias gana 7,2 pp | "Es una población joven, de primeros semestres y vulnerable: el arte cumple también un papel de bienestar" |
| 4 | Procedencia | ¿De dónde vienen? | El 75 % es de Florencia, el 16 % de fuera del Caquetá y vienen de 28 municipios. Bogotá es el principal origen externo | "La convocatoria es casi solo local" |
| 5 | Permanencia | ¿Quiénes se quedan? | Volvió el 31,6 % (92 de 291) y 199 no volvieron. 108 nuevas (54 %). Solo 7 pasaron de formación a representativo (3,7 %). Por grupo: Armonía Amazónica 100 %, Quynza 75 %, Formación en Guitarra 32 %, Formación en Danza Folclórica 10 % | "Los grupos representativos retienen; la formación masiva no" |
| 6 | Calidad y método | ¿Cuánto confiar? | Ruta de los datos: 18 archivos → 14 crudos → 540 registros → 529 inscripciones → 399 personas. El 32 % necesitó al menos una corrección automática. El 96 % tiene sus campos clave completos. 2 valores están fuera del catálogo | "Las cifras son confiables y las limitaciones están declaradas" |

**Cierre de la historia:** el área no tiene un problema de convocatoria sino de permanencia y de progresión. Los datos dicen dónde actuar: en formación, en Danza Folclórica, en Salsa y Bachata, en Teatro, y en el paso de formación a representativo.

## 3. Decisiones que tomaría con estos datos

| Hallazgo | Decisión | Indicador para medirla en el tablero |
|---|---|---|
| 199 de 291 personas no volvieron. La formación retiene el 25 % | Contactar a quienes no volvieron al cierre de cada semestre (Bienestar tiene los contactos en la fuente; el tablero no los muestra). Hacer seguimiento a mitad de semestre en los procesos de formación | % de continuidad en Permanencia |
| Formación en Danza Folclórica retiene el 10 %, Salsa y Bachata el 16 % y Teatro el 6 % | Revisar horario, cupos e instructor de esos procesos. Aplicar una encuesta de salida corta | Continuidad por disciplina y por grupo |
| Armonía Amazónica (100 %), Quynza (75 %) y Ensamble de Guitarras (83 %) retienen | Documentar qué hacen distinto (ensayos, presentaciones, sentido de pertenencia) y replicarlo en formación | Continuidad por grupo |
| Solo 7 personas pasaron de formación a representativo | Crear una ruta explícita: audiciones abiertas cada semestre para quienes están en formación | Tarjeta "Progresión" y matriz "¿Hacia dónde se movieron?" |
| Danza Urbana, Baile Deportivo y Artes Escénicas no tienen registros en 2025-2 (67 personas en 2025-1) | Confirmar si no se ofrecieron o si no se reportaron. Si no se ofrecieron, evaluar reabrirlos | "Sin inscripciones" en Disciplinas y Permanencia |
| Ingeniería baja 6,9 pp; Derecho (12) y Básicas (15) son las facultades con menos personas | Hacer convocatoria dirigida en esas facultades | Cambio por facultad (pp) en Perfil |
| El 75 % es de Florencia | Difundir en sedes y municipios, y ofrecer horarios compatibles con quienes viven fuera | % de fuera de Florencia en Procedencia |
| Dos de cada tres tienen Gratuidad o Renta Joven | Articular con esos programas (horas de bienestar, incentivos) | Programas sociales en Perfil |
| El 32 % de las inscripciones necesitó corrección automática y hay 10 documentos con dos nombres | Estandarizar el formulario: listas desplegables con los catálogos, documento obligatorio y validación de peso, estatura y fecha | Página Calidad y método |

## 4. Estructura sugerida (15 minutos)

1. **Contexto y problema (1 min).** Bienestar no tenía una vista consolidada de quién participa en Arte y Cultura ni de quién se queda.
2. **Datos y ETL (2 min).**
   - 18 archivos de Excel con dos formatos de formulario (04-05 y 04-06).
   - Duplicados y columnas desplazadas.
   - Power Query con mapeo de fuentes y catálogos externos.
   - 7 correcciones automáticas.
3. **Modelo (2 min).**
   - Modelo estrella: `Fact_Inscripciones` (una fila por persona × periodo × oferta × programa) y las dimensiones Persona, Oferta, Programa, Ubicación y Calendario.
   - `Eje_Periodo` es una tabla desconectada para las series.
4. **Recorrido con la historia (6 min).** Seguir la tabla de la sección 2, una página por pregunta.
5. **Decisiones (2 min).** Sección 3.
6. **Demostración de dinamismo (2 min).**
   - Mostrar que al agregar 2026-1 (archivo, fila de mapeo y periodo) y actualizar, todo se mueve solo.
   - "Último semestre" pasa a 2026-1.
   - Las series suman un semestre.
   - Aparecen los "sin datos" y el "fuera del catálogo".
   - Conviene hacerlo antes de revertir la prueba o con una copia lista.

## 5. Lo técnico que debes dominar

| Tema | Qué decir |
|---|---|
| **Personas vs. inscripciones** | Una persona puede inscribirse en varios grupos (1,11 inscripciones por persona en 2025-2). El acumulado del año cuenta personas distintas: 399, no 529 |
| **Continuidad** | Personas del semestre anterior que vuelven a estar en el actual. Por disciplina o grupo, que vuelvan a esa misma disciplina o grupo |
| **Nuevas** | Personas del semestre actual que no estaban en el anterior |
| **Variación comparable** | La variación de personas sin contar las disciplinas que no tienen archivo en uno de los dos semestres. Evita confundir "no reportó" con "no vino" |
| **Inteligencia de tiempo** | `DATEADD(-6 MONTH)` para el semestre anterior, `SAMEPERIODLASTYEAR` para el mismo semestre del año anterior y `DATESYTD`/`TOTALYTD` para el acumulado. Las etiquetas con el nombre de la función se ven en el tablero |
| **Series que no recorta el filtro** | `Eje_Periodo` (desconectada) con `TREATAS`. El segmentador de semestre elige qué comparar, pero la evolución siempre se ve completa |
| **Dinamismo** | Calendario, "Último semestre", textos, colores y listas salen del modelo. No hay años escritos a mano. Está probado con 2026-1 |
| **Privacidad** | No hay nombres, documentos ni contactos. En Perfil se ocultan los grupos de menos de 5 personas |
| **Diseño** | Tarjetas HTML generadas con DAX (visual HTML Content), segmentadores sincronizados, información emergente de disciplina, portada con navegación y formato PBIP/TMDL versionable |

## 6. Preguntas probables del jurado

- **¿Por qué cayó la participación?**
  - En parte porque Danza Urbana no reportó; la caída comparable es de −17,4 %.
  - El resto se explica porque solo volvió el 32 % y las 108 personas nuevas no alcanzan a reemplazar a las 199 que se fueron.
- **¿Con dos semestres se puede hablar de tendencia?**
  - No. Son comparaciones, no tendencias.
  - El tablero está listo para acumular semestres, y con 4 o 6 ya se podrá hablar de tendencia.
- **¿Qué pasa si llega un grupo o programa que no está en el catálogo?**
  - Aparece en Calidad y método como "fuera del catálogo", con su nombre, para corregir el catálogo.
  - Pasó con «Formaci?n en Guitarra» en la prueba de 2026.
- **¿Qué tan confiables son los datos?**
  - El 96 % de las inscripciones tiene sus campos clave completos.
  - Las correcciones son automáticas y quedan marcadas.
  - Las limitaciones están en la página Método.
- **¿Cómo se actualiza?**
  1. Copiar el archivo en `01-Crudos`.
  2. Registrar la fila en `mapeo_fuentes.xlsx`.
  3. Agregar el periodo en `catalogos.xlsx`.
  4. Actualizar en Power BI.
- **¿Por qué no se ven nombres?** Por privacidad. El tablero es para decidir, no para identificar personas.
- **¿Las bases pequeñas no distorsionan los porcentajes?**
  - Sí, por eso cada panel muestra su n.
  - En Perfil se ocultan las bases de menos de 5.
  - La continuidad por grupo solo muestra grupos con 5 o más personas.

## 7. Limitaciones que conviene decir antes de que las pregunten

- Solo hay dos semestres de datos.
- Hay disciplinas sin archivo en 2025-2.
- La condición de víctima solo se pregunta a estudiantes.
- 10 documentos aparecen con dos nombres y se cuentan como personas distintas.
- El inventario de archivos del corte (18 archivos, 540 registros) es un dato fijo, documentado en `05_limpieza_power_query.md`.
