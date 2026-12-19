# Fiscalización vial en Lima Metropolitana y Callao (2021–2024)

Trabajo final individual del curso **Fundamentos de Ciencia de Datos (ISIL)**.

## Pregunta principal
**¿En qué distritos y horarios de Lima Metropolitana y Callao conviene priorizar la fiscalización para reducir las muertes por accidentes de tránsito?**

## Fuente de datos
- **Observatorio Nacional de Seguridad Vial (ONSV) – Ministerio de Transportes y Comunicaciones (MTC)**
- Registro de siniestros de tránsito fatales (**UPIAT-PNP**), versión **preliminar 2021–2025** (en este estudio se usa **2021–2024**; 2025 se excluye por año incompleto / subregistro).
- Portal de datos abiertos: https://www.onsv.gob.pe/datosabiertos
- Archivo utilizado: `data/raw/BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx` (hoja `SINIESTROS`, descargado el 18/12/2026).

## Resumen rápido de resultados (generados por código)
- **9 106 → 1 658 siniestros** tras limpieza y filtro (0 duplicados, 2 inválidos/nulos, 7 348 fuera de Lima Metropolitana y Callao, 98 de 2025).
- **1 724 fallecidos** en **49 distritos** (43 de Lima Metropolitana y 6 del Callao).
- **Top 5 distritos:** San Martín de Porres (106), San Juan de Lurigancho (103), Lurín (100), Ate (94), Comas (88) y Callao (88). Los **10 primeros distritos concentran 860 fallecidos (49,9 %)**.
- **Horarios pico:** Domingo `04-08h` (82 fallecidos), Sábado `20-24h` (62), Domingo `00-04h` (58) y Jueves `04-08h` (58). En horario nocturno (`20-04h`) ocurren **548 fallecidos (31,8 %)**.
- **Limitación crítica:** **1 190 fallecidos (69,0 %)** figuran con causa `EN PROCESO DE INVESTIGACION`.

## Estructura del repositorio
```
data/raw/        Excel original ONSV-MTC (no editar a mano)
src/             analisis_distritos.py (limpieza, análisis y gráficos)
results/         8 tablas CSV generadas por el código
docs/graficos/   4 gráficos PNG generados por el código
docs/index.html  Página estática publicada en GitHub Pages
especificacion.md Pregunta, alcance, flujo y criterios de aceptación
datos.md         Fuente, licencia, diccionario real (27 + 6 variables) y calidad
AGENTS.md        Instrucciones de trabajo para agentes de código
CLAUDE.md        Referencia @AGENTS.md
memory.md        Estado actual, verificaciones y registro de IA
requirements.txt Dependencias de Python
```

## Cómo reproducir el análisis
```bash
pip install -r requirements.txt
python src/analisis_distritos.py
```

El script lee `data/raw/BBDD_ONSV*.xlsx`, genera las tablas en `results/` y guarda los gráficos en `docs/graficos/`.

## Despliegue en GitHub Pages
- Página publicada: *(pendiente de subir el repositorio a GitHub y activar Settings → Pages → Source: `main` / `/docs`)*.
- Para verla en local, abre `docs/index.html` en el navegador.

## Limitaciones
- Solo incluye siniestros fatales.
- Datos preliminares (2024 y 2025 marcados como preliminares en el archivo oficial).
- Sin denominadores de población ni flujo vehicular (conteos absolutos, no tasas).
- Alta proporción de registros con causa principal `EN PROCESO DE INVESTIGACION` (69,0 %).
