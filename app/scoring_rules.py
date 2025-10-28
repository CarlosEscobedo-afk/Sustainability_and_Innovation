from typing import Dict, Any

DIM_WEIGHTS = {
    "innovacion": 0.30,
    "sostenibilidad": 0.25,
    "equipo": 0.20,
    "escalabilidad": 0.15,
    "finanzas": 0.10,
}

CAT_MAP = {"baja": 1, "media": 3, "alta": 5}

def norm_ordinal(x: float, low=1, high=5) -> float:
    return (float(x) - low) / (high - low)

def norm_cont_pos(x: float, cap: float = 10_000_000) -> float:
    x = max(0.0, min(float(x), cap))
    return x / cap

def compute_dimension_scores(record: Dict[str, Any]) -> Dict[str, float]:
    scores = {}
    i_vars = [norm_ordinal(record["I_novedad"]), norm_ordinal(record["I_prop_tecnologica"])]
    scores["innovacion"] = sum(i_vars) / len(i_vars)
    s_vars = [norm_ordinal(record["S_ambiental"]), norm_ordinal(record["S_social"])]
    scores["sostenibilidad"] = sum(s_vars) / len(s_vars)
    e_score_raw = {"baja":1,"media":3,"alta":5}.get(str(record["E_exp_sector"]).lower(), 1)
    scores["equipo"] = norm_ordinal(e_score_raw)
    scores["escalabilidad"] = norm_ordinal(record["C_acceso_mercado"])
    scores["finanzas"] = norm_cont_pos(record["F_inversion_inicial"])
    return scores

def aggregate_score(dim_scores: Dict[str, float]) -> float:
    return sum(DIM_WEIGHTS[d]*dim_scores[d] for d in DIM_WEIGHTS)

def decision_label(score: float) -> str:
    if score >= 0.70:
        return "ALTO POTENCIAL"
    if score >= 0.50:
        return "POTENCIAL MEDIO"
    return "REQUIERE REFORMULACIÓN"
