# Memoria del proyecto (`memory.md`)

## Estado actual (18/12/2026, ~23:55)
- **Etapa actual:** Documentación completa, análisis ejecutado y verificado, página web `docs/index.html` en construcción/lista para revisión local.
- **Plazo de entrega:** Sábado 19/12/2026 a las 11:59 a. m.

## Decisiones confirmadas
1. **Skill instalada:** Ya reside en `.agents/skills/inicia-tu-proyecto-datos/` (con `SKILL.md` y `references/`).
2. **Script intacto:** `src/analisis_distritos.py` se copió desde `Downloads` y **no se modificó**.
3. **Dataset real:** `Downloads\BBDD ONSV - SINIESTROS FATALES 2021-2025 (preliminar).xlsx` se copió como `data/raw/BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx` (renombrado con guion bajo solo para coincidir con el patrón `data/raw/BBDD_ONSV*.xlsx` del script).
4. **Alcance geográfico y temporal:** Definido por el script en **Lima Metropolitana (`LIMA/LIMA`) + Callao (`CALLAO/CALLAO`)**, periodo **2021–2024** (se excluye 2025).
5. **Métrica principal:** Personas fallecidas y número de siniestros fatales (conteos absolutos).
6. **Publicación:** Página estática en `docs/index.html` que muestra `docs/graficos/*.png` y tablas exactas de `results/*.csv` (datos incrustados verificados para que funcione tanto en local `file://` como en GitHub Pages publicado desde `docs/`).

## Comprobaciones ejecutadas
| Etapa | Comprobación | Resultado esperado | Estado |
| --- | --- | --- | --- |
| Skill | Verificar `SKILL.md` en `.agents/skills/inicia-tu-proyecto-datos/` | Archivo existente y leído | Verificado |
| Copia de insumos | Copiar script a `src/` y Excel a `data/raw/BBDD_ONSV*.xlsx` | `src/analisis_distritos.py` (5 965 B) y Excel (1 519 015 B) | Verificado |
| Entorno | `pip install pandas matplotlib seaborn openpyxl` | Paquetes instalados en Python 3.13.14 | Verificado |
| Ejecución | `python src/analisis_distritos.py` | Exit code 0; 8 CSV en `results/` y 4 PNG en `docs/graficos/` | Verificado |
| Limpieza | Revisar `results/registro_limpieza_distritos.csv` | 9 106 → 1 658 siniestros; 1 724 fallecidos; 49 distritos; 0 duplicados | Verificado |
| Perfil de columnas | Inspección real del Excel (hoja `SINIESTROS`, `header=4`) | 27 columnas reales + 6 derivadas = 30 columnas en limpio | Verificado |
| Gráficos | Revisión visual de los 4 PNG en `docs/graficos/` | Títulos, ejes y fuente presentes (nota menor: en `d3_clase_anual.png` la leyenda se solapa levemente con la línea `VOLCADURA`) | Verificado |
| Documentación | Redactar `especificacion.md`, `datos.md`, `AGENTS.md`, `CLAUDE.md`, `memory.md`, `README.md`, `requirements.txt` | Todos creados en la raíz con cifras reales | Verificado |
| Página web | Construir y verificar `docs/index.html` | Renderiza los 4 gráficos y tablas reales de `results/` (49 distritos, 7 causas y 10 cruces verificados contra los CSV) | Verificado |
| Script intacto | Comparar SHA-256 de `src/analisis_distritos.py` vs. `Downloads\analisis_distritos.py` | Idéntico (`97d38aa968dfb117...`) | Verificado |
| Despliegue | Subir a GitHub y activar GitHub Pages desde `docs/` | URL pública respondiendo | Pendiente (acción del usuario) |

## Hallazgos clave verificados
- **Top 5 distritos** concentran **491 fallecidos (28,5 %)**; **Top 10** concentran **860 (49,9 %)**; **Top 15** concentran **1 137 (66,0 %)** de los 1 724 totales.
- **Líderes por fallecidos:** San Martín de Porres (106), San Juan de Lurigancho (103), Lurín (100), Ate (94), Comas (88) y Callao (88).
- **Horarios más críticos:** Franja `04-08h` (373 fallecidos), `20-24h` (334) y `16-20h` (320). El pico semanal es **domingo 04–08 h (82 fallecidos)**, seguido de **sábado 20–24 h (62)** y **domingo 00–04 h (58)** / **jueves 04–08 h (58)**.
- **Horario nocturno (20–04 h):** 548 fallecidos (**31,8 %** del total) en 8 horas del día.
- **Cruces distrito × franja:** Lurín `04-08h` (31), Lurín `20-24h` (29) y San Martín de Porres `04-08h` (27) encabezan el ranking.
- **Clase de siniestro:** `ATROPELLO` (635) + `ATROPELLO FUGA` (244) = **879 fallecidos (51,0 %)**.
- **Causas registradas:** `EN PROCESO DE INVESTIGACION` representa **1 190 fallecidos (69,0 %)**; solo **534 (31,0 %)** tienen causa asignada (liderada por `IMPRUDENCIA DEL CONDUCTOR` con 372 y `IMPRUDENCIA DEL PEATON` con 126).

## Preguntas abiertas / notas pendientes
- Confirmar la viñeta exacta de licencia en `https://www.onsv.gob.pe/datosabiertos` antes de hacer público el repositorio (y decidir si se sube el Excel de 1,5 MB en `data/raw/` o se deja un `.gitignore` con instrucciones de descarga).
- Hay una carpeta vacía `raw/` en la raíz creada antes de esta sesión; no se eliminó para no borrar nada sin confirmar.
- En `d3_clase_anual.png` (generado por el script original sin modificar), la leyenda cubre un tramo de la línea `VOLCADURA` entre 2022 y 2023.
- `src/analisis_distritos.py` emite una advertencia no bloqueante de pandas (`Series.dt.dayofweek` deprecado en favor de `day_of_week`).

## Próximo paso
Subir el repositorio a GitHub, activar GitHub Pages (`Settings → Pages → Branch: main / Folder: /docs`) y comprobar la URL pública antes de la entrega del sábado 19/12 a las 11:59 a. m.

## Registro de IA
| Fecha / Turno | Qué se pidió al agente | Qué se aceptó o cambió | Cómo se comprobó |
| --- | --- | --- | --- |
| 18/12/2026 – Turno 1 | Verificar ubicación de skill `inicia-tu-proyecto-datos`, revisar condiciones de uso y hacer preguntas antes de crear archivos | Se confirmó que la skill ya estaba en `.agents/skills/inicia-tu-proyecto-datos/` (no hizo falta copiarla). Se revisó la política general de datos abiertos ONSV-MTC y se plantearon 3 preguntas sin crear archivos aún. | Listado de carpetas con PowerShell, lectura de `SKILL.md` y referencias, y búsqueda web de ONSV-MTC. |
| 18/12/2026 – Turno 2 | Copiar `analisis_distritos.py` y el Excel, instalar librerías, correr el script sin modificarlo, actualizar `datos.md` con columnas reales y construir `docs/` | Se localizaron los archivos en `Downloads` (Excel con espacios en el nombre, copiado como `BBDD_ONSV_SINIESTROS_FATALES_2021-2025_preliminar.xlsx`). Se instalaron `seaborn` y `openpyxl`, se ejecutó `src/analisis_distritos.py` (sin tocarlo), se documentaron las 27 columnas reales + 6 derivadas y se construyó `docs/index.html` + documentos de traspaso. | Exit code 0 del script, lectura directa de los 8 CSV en `results/`, perfilado Python del Excel bruto y limpio, e inspección visual de los 4 PNG en `docs/graficos/`. |
