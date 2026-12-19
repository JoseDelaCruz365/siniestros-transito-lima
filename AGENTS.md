# Instrucciones del proyecto (`AGENTS.md`)

## Stack y estructura confirmada
- **Lenguaje:** Python 3 (`pandas`, `matplotlib`, `seaborn`, `openpyxl`).
- **Estructura real del repositorio:**
  - `data/raw/` — Excel original de ONSV-MTC (`BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx`). **No editar a mano.**
  - `src/` — Script principal reproducible `src/analisis_distritos.py` (**no modificar** salvo indicación explícita de la persona usuaria).
  - `results/` — Tablas CSV generadas por `src/analisis_distritos.py`.
  - `docs/graficos/` — Gráficos PNG generados por `src/analisis_distritos.py`.
  - `docs/` — Página estática publicada en GitHub Pages (`docs/index.html`) que muestra exclusivamente los gráficos de `docs/graficos/` y los datos/tablas de `results/`.
  - `README.md` — Resumen del proyecto, fuente, cómo reproducir y enlace de despliegue.
  - `requirements.txt` — Dependencias de Python.
  - `.agents/skills/inicia-tu-proyecto-datos/` — Skill de arranque instalada en el proyecto.

## Reglas de trabajo
1. Antes de editar, lee `especificacion.md`, `datos.md` y `memory.md`.
2. **No inventes datos, cifras ni columnas.** Usa únicamente los valores generados por el código en `results/` y `docs/graficos/`.
3. Todo cálculo y gráfico debe generarse con código Python reproducible.
4. La página `docs/index.html` solo puede mostrar resultados generados por `src/analisis_distritos.py` (tablas en `results/` y gráficos en `docs/graficos/`), citando siempre la fuente oficial (ONSV-MTC, registro de siniestros fatales, UPIAT-PNP, 2021-2024, preliminar).
5. **No modifiques `data/raw/`** ni publiques datos personales.
6. **No modifiques `src/analisis_distritos.py`** sin autorización explícita.
7. Propón un plan antes de cambiar la pregunta principal, el filtro geográfico o el periodo (2021-2024).
8. Verifica cada etapa (archivos generados, cifras consistentes, página renderizada) y actualiza `memory.md` al cerrar la sesión.
