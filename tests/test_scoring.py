from app.scoring_rules import compute_dimension_scores, aggregate_score, decision_label

def test_scoring_and_label():
    record = {
        "I_novedad":4,
        "I_prop_tecnologica":4,
        "S_ambiental":5,
        "S_social":5,
        "E_exp_sector":"alta",
        "C_acceso_mercado":4,
        "F_inversion_inicial": 8_000_000
    }
    dim_scores = compute_dimension_scores(record)
    score = aggregate_score(dim_scores)
    label = decision_label(score)
    assert 0.0 <= score <= 1.0
    assert label in {"ALTO POTENCIAL","POTENCIAL MEDIO","REQUIERE REFORMULACIÓN"}
