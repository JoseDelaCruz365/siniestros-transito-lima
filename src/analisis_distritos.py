"""Siniestros de tránsito fatales en Lima Metropolitana y Callao, 2021-2024.
Fuente: ONSV-MTC, base de registro de siniestros fatales (UPIAT-PNP), preliminar.
Uso: python src/analisis_distritos.py   (el Excel BBDD_ONSV va en data/raw/)"""
import glob, unicodedata
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns

ARCHIVO = glob.glob("data/raw/BBDD_ONSV*.xlsx")[0]
FUENTE = "Fuente: ONSV-MTC, registro de siniestros fatales (UPIAT-PNP), 2021-2024, preliminar"
log = []

def norm(s):
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().strip().upper()

# ---------- 1. Obtención y limpieza ----------
d = pd.read_excel(ARCHIVO, header=4, dtype=str)
d.columns = [norm(c) for c in d.columns]
log.append(("Registros originales (todo el país, 2021-2025)", len(d)))

for c in ["DEPARTAMENTO", "PROVINCIA", "DISTRITO", "CLASE SINIESTRO", "CAUSA FACTOR PRINCIPAL", "ZONA"]:
    d[c] = d[c].map(lambda x: norm(x) if pd.notna(x) else None)           # formato de texto
d["fecha"] = pd.to_datetime(d["FECHA SINIESTRO"], format="%d/%m/%Y", errors="coerce")
d["fallecidos"] = pd.to_numeric(d["CANTIDAD DE FALLECIDOS"], errors="coerce")
d["hora"] = pd.to_datetime(d["HORA SINIESTRO"], format="%H:%M", errors="coerce").dt.hour   # tipos

n = len(d); d = d.drop_duplicates(subset="CODIGO SINIESTRO"); log.append(("Duplicados eliminados", n - len(d)))
n = len(d); d = d.dropna(subset=["fecha", "fallecidos", "hora", "DISTRITO"])
log.append(("Eliminados por fecha/hora/fallecidos/distrito faltante o inválido", n - len(d)))
d["anio"] = d.fecha.dt.year
nacional = d.groupby("anio").agg(registros=("fallecidos", "size"), fallecidos=("fallecidos", "sum"))

n = len(d)
d = d[((d.DEPARTAMENTO == "LIMA") & (d.PROVINCIA == "LIMA")) | (d.DEPARTAMENTO == "CALLAO")]
log.append(("Excluidos por estar fuera de Lima Metropolitana y Callao", n - len(d)))
n = len(d); d = d[d.anio.between(2021, 2024)]
log.append(("Excluidos 2025 (año incompleto)", n - len(d)))
log.append(("REGISTROS FINALES (Lima Metropolitana + Callao, 2021-2024)", len(d)))
log.append(("Fallecidos en el análisis", int(d.fallecidos.sum())))
log.append(("Distritos con al menos un siniestro", d.DISTRITO.nunique()))

dias = {0: "Lunes", 1: "Martes", 2: "Miércoles", 3: "Jueves", 4: "Viernes", 5: "Sábado", 6: "Domingo"}
d["dia"] = d.fecha.dt.dayofweek.map(dias)
bins = [0, 4, 8, 12, 16, 20, 24]; etiq = ["00-04h", "04-08h", "08-12h", "12-16h", "16-20h", "20-24h"]
d["franja"] = pd.cut(d.hora, bins=bins, labels=etiq, right=False, include_lowest=True)
d.drop(columns=["FECHA SINIESTRO", "HORA SINIESTRO", "CANTIDAD DE FALLECIDOS"]).to_csv("results/siniestros_lima_callao_limpio.csv", index=False)
pd.DataFrame(log, columns=["paso", "valor"]).to_csv("results/registro_limpieza_distritos.csv", index=False)
nacional.to_csv("results/cobertura_nacional_por_anio.csv")

# ---------- 2. Estadísticas ----------
dist = d.groupby("DISTRITO").agg(siniestros=("fallecidos", "size"), fallecidos=("fallecidos", "sum")).sort_values("fallecidos", ascending=False)
dist["pct_fallecidos"] = (dist.fallecidos / dist.fallecidos.sum() * 100).round(1)
dist["pct_acumulado"] = dist.pct_fallecidos.cumsum().round(1)
dist.to_csv("results/estadisticas_distritos.csv")
dist.describe().round(2).to_csv("results/estadisticas_descriptivas_distritos.csv")
top10 = dist.head(10).index
combo = d[d.DISTRITO.isin(top10)].groupby(["DISTRITO", "franja"], observed=True).fallecidos.sum().sort_values(ascending=False).head(10)
combo.to_csv("results/top_distrito_franja.csv")
noct = d.assign(noche=d.hora.isin([20, 21, 22, 23, 0, 1, 2, 3])).groupby("noche").fallecidos.sum()
pd.DataFrame({"fallecidos": noct}).to_csv("results/nocturno_20_04h.csv")
causas = d.groupby("CAUSA FACTOR PRINCIPAL").fallecidos.sum().sort_values(ascending=False)
causas.to_csv("results/causas_principales.csv")

# ---------- 3. Gráficos ----------
sns.set_theme(style="whitegrid")
def cierre(fig, ax, titulo, nombre):
    ax.set_title(titulo, fontsize=12, weight="bold")
    fig.text(0.01, 0.01, FUENTE, fontsize=7, color="gray")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(f"docs/graficos/{nombre}.png", dpi=130); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
sns.barplot(data=dist.head(15).reset_index(), y="DISTRITO", x="fallecidos", color="#c0392b", ax=ax)
ax.set_xlabel("Personas fallecidas, 2021-2024"); ax.set_ylabel("Distrito")
cierre(fig, ax, "15 distritos con más fallecidos en Lima Metropolitana y Callao", "d1_distritos")

orden = list(dias.values())
m = d.groupby(["dia", "franja"], observed=True).fallecidos.sum().unstack().reindex(orden)
fig, ax = plt.subplots(figsize=(8, 5))
sns.heatmap(m, annot=True, fmt=".0f", cmap="Reds", ax=ax, cbar_kws={"label": "Fallecidos"})
ax.set_xlabel("Franja horaria"); ax.set_ylabel("Día de la semana")
cierre(fig, ax, "¿Cuándo mueren más personas? Día y franja horaria, 2021-2024", "d2_dia_franja")

top_cl = d.groupby("CLASE SINIESTRO").fallecidos.sum().nlargest(5).index
ev = d[d["CLASE SINIESTRO"].isin(top_cl)].groupby(["anio", "CLASE SINIESTRO"]).fallecidos.sum().unstack()
fig, ax = plt.subplots(figsize=(8, 5)); ev.plot(marker="o", ax=ax)
ax.set_xticks([2021, 2022, 2023, 2024]); ax.set_xlabel("Año"); ax.set_ylabel("Fallecidos"); ax.legend(title="Clase", fontsize=8)
cierre(fig, ax, "Fallecidos por clase de siniestro (5 clases principales)", "d3_clase_anual")

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(x=causas.head(8).values, y=causas.head(8).index, color="#34495e", ax=ax)
ax.set_xlabel("Fallecidos, 2021-2024"); ax.set_ylabel("Causa principal registrada")
cierre(fig, ax, "Causa principal registrada de los siniestros fatales", "d4_causas")

print(pd.DataFrame(log, columns=["paso", "valor"]).to_string(index=False)); print(nacional.to_string())
print(dist.head(12).to_string()); print(combo.to_string()); print(noct.to_string()); print(causas.head(6).to_string()); print(m.to_string())
