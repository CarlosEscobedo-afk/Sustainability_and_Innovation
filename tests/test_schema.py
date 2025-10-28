from app.schema_loader import load_schema
from app.validators import validate_case

def test_validate_case_ok():
    schema = load_schema("schema/variables.yaml")
    case = {
        "I_novedad": 4,
        "I_prop_tecnologica": 3,
        "S_ambiental": 5,
        "S_social": 4,
        "E_exp_sector": "media",
        "C_acceso_mercado": 3,
        "F_inversion_inicial": 5000000
    }
    out = validate_case(case, schema)
    assert out["I_novedad"] == 4
    assert out["E_exp_sector"] == "media"

def test_validate_case_out_of_domain():
    schema = load_schema("schema/variables.yaml")
    bad = {"I_novedad": 7}  # fuera de escala
    try:
        validate_case(bad, schema)
        assert False, "Debe lanzar excepción por fuera de escala"
    except AssertionError:
        assert True
