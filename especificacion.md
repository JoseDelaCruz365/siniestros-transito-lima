# Especificación del proyecto

## 1. Pregunta principal
**¿En qué distritos y horarios de Lima Metropolitana y Callao conviene priorizar la fiscalización para reducir las muertes por accidentes de tránsito?**

## 2. Usuario y decisión que apoya
- **Usuarios:** Municipalidades distritales/provinciales y la Policía Nacional del Perú (PNP) encargadas de planificar operativos de fiscalización vial.
- **Decisión:** Priorizar dónde (distritos) y cuándo (días y franjas horarias) focalizar operativos de control, presencia policial y medidas de protección vial, complementado con el tipo de siniestro predominante.
- **Contexto académico:** Trabajo final individual de *Fundamentos de Ciencia de Datos (ISIL)*. Entrega: **sábado 19/12/2026 a las 11:59 a. m.**

## 3. Alcance de esta versión
- **Incluido:**
  - Fuente oficial: Observatorio Nacional de Seguridad Vial (ONSV – MTC), registro de siniestros de tránsito fatales (UPIAT-PNP), descargado de `https://www.onsv.gob.pe/datosabiertos`.
  - Ámbito geográfico: **Lima Metropolitana (provincia de Lima, `DEPARTAMENTO == "LIMA"` y `PROVINCIA == "LIMA"`) + Callao (`DEPARTAMENTO == "CALLAO"`)**.
  - Periodo analizado: **2021–2024** (se excluye 2025 por ser año incompleto con subregistro).
  - Lenguaje y librerías: Python 3 (`pandas`, `matplotlib`, `seaborn`, `openpyxl`).
  - Flujo reproducible ejecutado por `src/analisis_distritos.py` (sin web scraping ni datos personales).
  - Página web estática en `docs/index.html` lista para GitHub Pages.
- **Fuera de alcance (para mejoras futuras):**
  - Modelos predictivos o geoespaciales avanzados (clusters/mapas de calor con latitud y longitud).
  - Normalización por población (INEI) o flujo vehicular / parque automotor.
  - Cruce con tablas adicionales de personas y vehículos del ONSV.
  - Análisis de siniestros no fatales (solo heridos o daños materiales).

## 4. Flujo: obtener → limpiar → analizar → visualizar → publicar
| Etapa | Entrada | Proceso (`src/analisis_distritos.py`) | Salida |
| --- | --- | --- | --- |
| **Obtener** | `data/raw/BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx` (hoja `SINIESTROS`, `header=4`) | Lectura completa en texto (`dtype=str`) y normalización de nombres de columna | DataFrame de 9 106 filas × 27 columnas |
| **Limpiar** | DataFrame bruto | Normalización de texto (ASCII, mayúsculas, sin espacios extremos), parseo de `fecha`, `hora` y `fallecidos`, deduplicación por `CODIGO SINIESTRO`, descarte de nulos/inválidos en variables clave, filtro Lima Metropolitana + Callao y años 2021–2024, creación de `dia` y `franja` | `results/siniestros_lima_callao_limpio.csv`, `results/registro_limpieza_distritos.csv`, `results/cobertura_nacional_por_anio.csv` |
| **Analizar** | Dataset limpio (1 658 siniestros, 1 724 fallecidos) | Agrupaciones y conteos por distrito, día × franja, top distrito × franja, horario nocturno (20–04 h), clase anual y causa principal; estadísticas descriptivas | `results/estadisticas_distritos.csv`, `results/estadisticas_descriptivas_distritos.csv`, `results/top_distrito_franja.csv`, `results/nocturno_20_04h.csv`, `results/causas_principales.csv` |
| **Visualizar** | Tablas agregadas | Gráficos estáticos con Matplotlib/Seaborn (título, ejes, etiqueta de fuente, 130 dpi) | `docs/graficos/d1_distritos.png`, `d2_dia_franja.png`, `d3_clase_anual.png`, `d4_causas.png` |
| **Publicar** | `docs/graficos/*.png` y resultados de `results/` | Página HTML estática en `docs/index.html` publicada con GitHub Pages | URL pública de GitHub Pages (pendiente de subir y activar) |

## 5. Preguntas de análisis
| # | Pregunta de análisis | Cálculo principal | Gráfico / tabla |
| --- | --- | --- | --- |
| P1 | ¿Qué distritos concentran más fallecidos por siniestros de tránsito (2021–2024)? | Conteo de siniestros, suma de fallecidos, % del total y % acumulado por distrito; estadísticas descriptivas (`mean`, `std`, cuartiles) | `d1_distritos.png` + `estadisticas_distritos.csv` + `estadisticas_descriptivas_distritos.csv` |
| P2 | ¿En qué días y franjas horarias (y cruces distrito × franja) ocurren más fallecidos? | Suma de fallecidos por `dia × franja`, top 10 combinaciones `DISTRITO × franja` (sobre el top 10 de distritos) y comparación nocturno (20–04 h) vs. resto | `d2_dia_franja.png` + `top_distrito_franja.csv` + `nocturno_20_04h.csv` |
| P3 | ¿Cómo evolucionan las muertes según la clase de siniestro entre 2021 y 2024? | Suma de fallecidos por `anio` y las 5 clases principales | `d3_clase_anual.png` |
| P4 | ¿Qué causas principales se registran y cuánta información sigue en investigación? | Suma de fallecidos por `CAUSA FACTOR PRINCIPAL` | `d4_causas.png` + `causas_principales.csv` |

## 6. Supuestos y limitaciones
- **Solo siniestros fatales:** No captura choques con solo heridos o daños materiales.
- **Datos preliminares:** La propia nota del Excel advierte que **2024 y 2025 son preliminares**; a nivel nacional 2024 cae a 1 891 fallecidos frente a 2 380 en 2023 (−20,5 %), y 2025 registra 789 fallecidos (por lo que se excluye).
- **Sin denominadores:** Se comparan conteos absolutos, no tasas por habitante, por kilómetro de vía ni por flujo vehicular.
- **Alta proporción sin causa concluida:** 1 190 de 1 724 fallecidos (69,0 %) figuran como `EN PROCESO DE INVESTIGACION`.
- **Redondeo en porcentajes acumulados:** `pct_acumulado` en `estadisticas_distritos.csv` suma porcentajes ya redondeados a 1 decimal (alcanza 99,7 % en el distrito 49).

## 7. Criterios de aceptación
| Etapa | Comprobación | Resultado esperado | Estado |
| --- | --- | --- | --- |
| Obtención | Excel presente en `data/raw/` | `BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx` (9 106 filas, 27 columnas) | Verificado |
| Limpieza | Registro antes y después en `results/registro_limpieza_distritos.csv` | 9 106 → 1 658 siniestros (0 duplicados, 2 inválidos/nulos, 7 348 fuera de Lima/Callao, 98 de 2025) | Verificado |
| Limpieza | Rango de fechas y valores válidos en CSV limpio | `2021-01-01` a `2024-12-31`; sin nulos en `fecha`, `fallecidos`, `hora`, `DISTRITO` | Verificado |
| Análisis | Tablas descriptivas y agregaciones generadas por código | 8 archivos CSV en `results/` con 1 724 fallecidos totales en 49 distritos | Verificado |
| Visualización | 4 gráficos en `docs/graficos/` con título, ejes y fuente | `d1_distritos.png`, `d2_dia_franja.png`, `d3_clase_anual.png`, `d4_causas.png` legibles | Verificado |
| Publicación | `docs/index.html` muestra los 4 gráficos y tablas reales de `results/` | Carga local verificada; publicación en GitHub Pages pendiente de push/activación | Pendiente de despliegue |
