import json, datetime, pathlib

BASE = pathlib.Path(__file__).resolve().parent

def load_result(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def format_table_input(record):
    rows = []
    meta = {
        "I_novedad": ("Ordinal","Innovación"),
        "I_prop_tecnologica": ("Ordinal","Innovación"),
        "S_ambiental": ("Ordinal","Sostenibilidad"),
        "S_social": ("Ordinal","Sostenibilidad"),
        "E_exp_sector": ("Categórica","Equipo"),
        "C_acceso_mercado": ("Ordinal","Escalabilidad"),
        "F_inversion_inicial": ("Continua positiva","Finanzas"),
    }
    for k, (tipo, dim) in meta.items():
        val = record.get(k, "")
        if k == "F_inversion_inicial" and isinstance(val,(int,float)):
            val = f"{val:,.0f}".replace(",", ".")
        rows.append(f"| {k} | {val} | {tipo} | {dim} |")
    header = "| Variable | Valor ingresado | Tipo | Dimensión |\n|---|---|---|---|"
    return header + "\n" + "\n".join(rows)

def format_table_scores(dim_scores, dim_explain):
    header = "| Dimensión | Puntuación Normalizada | Clasificación |\n|---|---|---|---|"
    rows = []
    for dim in ["innovacion","sostenibilidad","equipo","escalabilidad","finanzas"]:
        s = dim_scores.get(dim, 0.0)
        c = dim_explain.get(dim, "")
        rows.append(f"| {dim.capitalize()} | {s:.3f} | {c.capitalize()} |")
    return header + "\n" + "\n".join(rows)

def build_report(result_path="outputs/case_result.json", out_path="docs/case_report_filled.md"):
    data = load_result(result_path)
    record = data.get("record", {})
    dims   = data.get("dim_scores", {})
    explain= data.get("dim_explain", {})
    score  = data.get("score", 0.0)
    label  = data.get("label", "")

    now = datetime.date.today().isoformat()

    md = []
    md.append(f"---\ntitle: \"Informe del Caso de Estudio — Evaluación Temprana de Ideas de Negocio\"\nauthor: \"Framework Basado en Algoritmos de Aprendizaje Automático\"\ndate: \"{now}\"\n---\n")
    md.append("## 1. Descripción del Caso de Estudio\n\n")
    md.append("Este informe resume la aplicación del **pipeline metodológico propuesto** sobre un **caso de estudio** representativo.  \nEl framework calcula puntuaciones normalizadas por dimensión, explica los resultados y genera una **decisión final**.  \nNo se emplean datos de entrenamiento ni modelos predictivos; el proceso es **reglado y transparente**.\n\n---\n")

    md.append("## 2. Datos de Entrada del Caso\n\n")
    md.append(format_table_input(record))
    md.append("\n\n---\n")

    md.append("## 3. Resultados del Motor de Decisión\n\n")
    md.append(format_table_scores(dims, explain))
    md.append(f"\n\n**Puntaje global:** {score:.3f}  \n**Etiqueta:** {label}\n\n---\n")

    md.append("## 4. Interpretación y Análisis\n\n")
    md.append("- **Innovación:** " + ("fortaleza" if explain.get("innovacion")=="fortaleza" else "nivel "+explain.get("innovacion","medio")) + ".\n")
    md.append("- **Sostenibilidad:** " + ("fortaleza" if explain.get("sostenibilidad")=="fortaleza" else "nivel "+explain.get("sostenibilidad","medio")) + ".\n")
    md.append("- **Equipo:** " + ("fortaleza" if explain.get("equipo")=="fortaleza" else "nivel "+explain.get("equipo","medio")) + ".\n")
    md.append("- **Escalabilidad:** " + ("fortaleza" if explain.get("escalabilidad")=="fortaleza" else "nivel "+explain.get("escalabilidad","medio")) + ".\n")
    md.append("- **Finanzas:** " + ("fortaleza" if explain.get("finanzas")=="fortaleza" else "nivel "+explain.get("finanzas","medio")) + ".\n")
    md.append("\n---\n")

    md.append("## 5. Conclusión\n\n")
    md.append("El caso analizado presenta un **potencial** acorde al puntaje global obtenido.  \nSe recomienda reforzar aquellas dimensiones clasificadas como “área a reforzar” y consolidar las “fortalezas”.\n\n---\n")

    md.append("## 6. Referencia al Framework\n\n")
    md.append("El flujo metodológico corresponde al pipeline propuesto en el artículo:\n\n> Framework conceptual para un modelo algorítmico basado en aprendizaje automático para la evaluación temprana de ideas de negocio (Dominique Garrido, 2025).\n\nRepositorio con código fuente: (DOI o enlace anónimo según modalidad).\n\n---\n")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("".join(md))

    print(f"Reporte generado: {out_path}")

if __name__ == "__main__":
    build_report()
