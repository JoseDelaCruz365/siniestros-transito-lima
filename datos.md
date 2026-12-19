# Documentación de datos (`datos.md`)

## 1. Fuente y método de obtención
- **Entidad fuente:** Observatorio Nacional de Seguridad Vial (ONSV) – Ministerio de Transportes y Comunicaciones (MTC), con registros de las Unidades de Prevención e Investigación de Accidentes de Tránsito PNP (UPIAT-PNP).
- **URL de descarga:** `https://www.onsv.gob.pe/datosabiertos`
- **Archivo local (original):** `data/raw/BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx` (1 519 015 bytes; copiado desde `Downloads\BBDD ONSV - SINIESTROS FATALES 2021-2025 (preliminar).xlsx` respetando el patrón `BBDD_ONSV*.xlsx` requerido por `src/analisis_distritos.py`).
- **Fecha de descarga verificada:** 18/12/2026.
- **Hoja leída:** `SINIESTROS` (`header=4`, es decir, la fila 5 contiene los encabezados reales).
- **Encabezados institucionales del Excel (filas 2–4):**
  - Fila 2: *Datos de Registro de Siniestros de Tránsito Fatales, 2021 - 2025 (preliminar)*
  - Fila 3 (Nota 1): *Información registrada por las Unidades de Prevención e Investigación de Accidentes de Tránsito PNP (UPIAT-PNP)*
  - Fila 4 (Nota 2): *Registros de siniestros fatales, preliminar 2024 y 2025*
- **Método de obtención:** Descarga directa manual (sin web scraping ni APIs privadas).

## 2. Condiciones de uso, licencia y privacidad
- **Política y uso:** Conjunto de datos publicado en el portal de datos abiertos del Estado peruano (ONSV – MTC) para uso libre (académico, estadístico y de políticas públicas), sin pago ni registro.
- **Atribución obligatoria:** Citar siempre a *Observatorio Nacional de Seguridad Vial (ONSV) – Ministerio de Transportes y Comunicaciones (MTC), registro de siniestros fatales (UPIAT-PNP), 2021–2024, preliminar*.
- **Licencia literal:** Pendiente de confirmar la viñeta exacta de licencia en la ficha viva de descarga de `https://www.onsv.gob.pe/datosabiertos` antes de hacer público el repositorio (los datasets del Estado peruano suelen publicarse bajo licencia abierta con atribución, tipo ODC-BY).
- **Datos personales:** **No contiene** nombres, DNI, placas ni teléfonos. Cada fila representa un siniestro fatal agregado a nivel de evento.

## 3. Tamaño y cobertura verificada
- **Archivo bruto (Perú, 2021–2025):** **9 106 registros × 27 columnas**.
- **Cobertura nacional por año** (tras eliminar 2 registros con fecha/hora/fallecidos/distrito faltante o inválido; `results/cobertura_nacional_por_anio.csv`):

| Año | Registros (Perú) | Fallecidos (Perú) | Nota |
| ---: | ---: | ---: | --- |
| 2021 | 2 392 | 2 826 | Incluido |
| 2022 | 2 480 | 2 970 | Incluido |
| 2023 | 2 000 | 2 380 | Incluido |
| 2024 | 1 554 | 1 891 | Incluido (marcado preliminar en Nota 2 del Excel) |
| 2025 | 678 | 789 | **Excluido** (año incompleto / subregistro) |

- **Dataset limpio filtrado (Lima Metropolitana + Callao, 2021–2024):**
  - **1 658 siniestros** (1 520 en `LIMA / LIMA`, 138 en `CALLAO / CALLAO`)
  - **1 724 fallecidos** (401 en 2021; 413 en 2022; 460 en 2023; 450 en 2024)
  - **49 distritos** con al menos un siniestro fatal (43 de Lima Metropolitana y 6 del Callao; La Punta no registra siniestros fatales en este filtro)
  - Rango de fechas: **`2021-01-01` a `2024-12-31`**

## 4. Diccionario real de variables (27 columnas originales + 6 derivadas)

Las 27 columnas exactas de la hoja `SINIESTROS` (fila 5) se leen inicialmente como texto (`dtype=str`) y sus encabezados se normalizan a ASCII mayúsculas sin espacios externos en `src/analisis_distritos.py`.

| # | Nombre original en Excel | Nombre normalizado en CSV limpio | Nulos en bruto (9 106) | Nulos en limpio (1 658) | Tipo / significado |
| ---: | --- | --- | ---: | ---: | --- |
| 1 | `CÓDIGO SINIESTRO` | `CODIGO SINIESTRO` | 0 | 0 | Texto; clave única del siniestro (ej. `A-2021-01-248`) |
| 2 | `FECHA SINIESTRO` | *(reemplazada por `fecha`)* | 0 | — | Fecha en formato `DD/MM/YYYY` |
| 3 | `HORA SINIESTRO` | *(reemplazada por `hora`)* | 0 | — | Hora en formato `HH:MM` (24 h) |
| 4 | `CLASE SINIESTRO` | `CLASE SINIESTRO` | 0 | 0 | Texto categórico (`ATROPELLO`, `CHOQUE`, `DESPISTE`, `ATROPELLO FUGA`, `VOLCADURA`, etc.) |
| 5 | `CANTIDAD DE FALLECIDOS` | *(reemplazada por `fallecidos`)* | 0 | — | Entero; número de personas fallecidas en el evento |
| 6 | `CANTIDAD DE LESIONADOS` | `CANTIDAD DE LESIONADOS` | 0 | 0 | Texto/numérico (sin convertir en el script actual); heridos en el evento |
| 7 | `CANTIDAD DE VEHICULOS DAÑADOS` | `CANTIDAD DE VEHICULOS DANADOS` | 2 813 | 1 222 | Texto/numérico; vehículos dañados reportados |
| 8 | `DEPARTAMENTO` | `DEPARTAMENTO` | 0 | 0 | Texto; departamento (`LIMA`, `CALLAO`, etc.) |
| 9 | `PROVINCIA` | `PROVINCIA` | 0 | 0 | Texto; provincia (`LIMA`, `CALLAO`, etc.) |
| 10 | `DISTRITO` | `DISTRITO` | 0 | 0 | Texto; distrito normalizado (ej. `SAN MARTIN DE PORRES`, `LURIN`) |
| 11 | `ZONA` | `ZONA` | 38 | 3 | Texto categórico (`URBANA`, `RURAL`) |
| 12 | `TIPO DE VÍA` | `TIPO DE VIA` | 0 | 0 | Texto (`AVENIDA`, `CARRETERA`, `JIRÓN`, `CALLE`, `VIA EXPRESA`, etc.) |
| 13 | `RED VIAL` | `RED VIAL` | 0 | 0 | Texto (`URBANO`, `NACIONAL`, `DEPARTAMENTAL`, `PROVINCIAL`, `SIN CLASIFICAR`) |
| 14 | `COD CARRETERA` | `COD CARRETERA` | 1 | 1 | Texto; código de vía (ej. `PE-1N`, `PE-1S`, `NO CORRESPONDE`) |
| 15 | `COORDENADAS LATITUD` | `COORDENADAS LATITUD` | 0 | 0 | Texto/decimal; latitud (grados decimales) |
| 16 | `COORDENADAS  LONGITUD` *(doble espacio)* | `COORDENADAS  LONGITUD` | 0 | 0 | Texto/decimal; longitud (grados decimales) |
| 17 | `CONDICIÓN CLIMÁTICA` | `CONDICION CLIMATICA` | 423 | 85 | Texto (`DESPEJADO`, `NUBLADO`, `SOLEADO`, `LLUVIOSO`, etc.) |
| 18 | `ZONIFICACIÓN` | `ZONIFICACION` | 423 | 85 | Texto (`COMERCIAL`, `RESIDENCIAL`, `INDUSTRIAL`, `ESCOLAR`, `RURAL`) |
| 19 | `CARACTERÍSTICAS DE VÍA` | `CARACTERISTICAS DE VIA` | 423 | 85 | Texto (`TRAMO RECTO`, `INTERSECCIÓN`, `CURVA`, `PUENTE`, etc.) |
| 20 | `PERFIL LONGITUDINAL VÍA` | `PERFIL LONGITUDINAL VIA` | 424 | 85 | Texto (`PLANA`, `INCLINADA`) |
| 21 | `SUPERFICIE DE CALZADA` | `SUPERFICIE DE CALZADA` | 423 | 85 | Texto (`ASFALTADA`, `CONCRETO`, `AFIRMADO`, `TROCHA`, etc.) |
| 22 | `¿EXISTE SEÑAL VERTICAL?` | `EXISTE SENAL VERTICAL?` | 7 090 | 1 394 | Texto (`SI`, `NO`, vacío) |
| 23 | `CLASIFICACIÓN DE LA SEÑAL VERTICAL Nº 1` | `CLASIFICACION DE LA SENAL VERTICAL NO 1` | 7 790 | 1 478 | Texto (`REGULADORA (R)`, `PREVENTIVA (P)`, `INFORMATIVA (I)`) |
| 24 | `CLASIFICACIÓN DE LA SEÑAL VERTICAL Nº 2` | `CLASIFICACION DE LA SENAL VERTICAL NO 2` | 8 572 | 1 631 | Texto (segunda señal vertical) |
| 25 | `¿EXISTE SEÑAL HORIZONTAL?` | `EXISTE SENAL HORIZONTAL?` | 7 090 | 1 394 | Texto (`SI`, `NO`, vacío) |
| 26 | `CAUSA FACTOR PRINCIPAL` | `CAUSA FACTOR PRINCIPAL` | 0 | 0 | Texto; factor causal principal (alto % `EN PROCESO DE INVESTIGACION`) |
| 27 | `CAUSA ESPECÍFICA` | `CAUSA ESPECIFICA` | 82 | 2 | Texto; detalle causal específico |

### Columnas derivadas en `results/siniestros_lima_callao_limpio.csv` (30 columnas totales)
| Columna | Tipo | Regla de cálculo |
| --- | --- | --- |
| `fecha` | Fecha (`YYYY-MM-DD`) | `pd.to_datetime(FECHA SINIESTRO, format="%d/%m/%Y", errors="coerce")` |
| `fallecidos` | Numérico (entero) | `pd.to_numeric(CANTIDAD DE FALLECIDOS, errors="coerce")` |
| `hora` | Numérico (entero 0–23) | Hora extraída de `HORA SINIESTRO` con formato `%H:%M` |
| `anio` | Numérico (entero) | Año de `fecha` (`2021`–`2024`) |
| `dia` | Texto | Día de la semana en español (`Lunes` a `Domingo`) |
| `franja` | Categoría | Intervalos de 4 h: `00-04h`, `04-08h`, `08-12h`, `12-16h`, `16-20h`, `20-24h` |

## 5. Registro de limpieza (`results/registro_limpieza_distritos.csv`)
| Paso | Valor |
| --- | ---: |
| Registros originales (todo el país, 2021–2025) | 9 106 |
| Duplicados eliminados (por `CODIGO SINIESTRO`) | 0 |
| Eliminados por fecha/hora/fallecidos/distrito faltante o inválido | 2 |
| Excluidos por estar fuera de Lima Metropolitana y Callao | 7 348 |
| Excluidos 2025 (año incompleto) | 98 |
| **REGISTROS FINALES (Lima Metropolitana + Callao, 2021–2024)** | **1 658** |
| Fallecidos en el análisis | 1 724 |
| Distritos con al menos un siniestro | 49 |

## 6. Problemas de calidad detectados
1. **Encabezados desplazados y caracteres especiales:** La tabla empieza en la fila 5 (`header=4`), con tildes, `¿?`, `Nº` y un **doble espacio** en `COORDENADAS  LONGITUD` (se conserva tal cual en el CSV limpio porque el script normaliza solo extremos).
2. **Subregistro en años preliminares:** 2025 está claramente incompleto (678 registros nacionales frente a ~2 000–2 480 en 2021–2023) y fue excluido; 2024 también figura como preliminar en la Nota 2 del Excel.
3. **Alta proporción de causas sin concluir:** **1 190 de 1 724 fallecidos (69,0 %)** en Lima y Callao tienen `EN PROCESO DE INVESTIGACION`.
4. **Valores faltantes en variables secundarias:** Señalización vertical/horizontal (84 %–98 % nulos en el subconjunto limpio) y `CANTIDAD DE VEHICULOS DANADOS` (1 222 nulos de 1 658 = 73,7 %). No se usaron para filtrar porque no son parte de la pregunta principal.
5. **Ausencia de denominadores:** El archivo no incluye población ni flujo vehicular por distrito, por lo que no permite calcular tasas de riesgo per cápita ni por vehículo-km.
