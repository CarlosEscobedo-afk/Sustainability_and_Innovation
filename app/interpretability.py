from typing import Dict

def explain_dimensions(dim_scores: Dict[str, float]) -> Dict[str, str]:
    expl = {}
    for dim, s in dim_scores.items():
        if s >= 0.7: expl[dim] = "fortaleza"
        elif s >= 0.5: expl[dim] = "intermedia"
        else: expl[dim] = "área a reforzar"
    return expl
