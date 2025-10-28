import json, yaml
import typer
from app.config import SCHEMA_PATH, OUTPUTS_DIR
from app.schema_loader import load_schema
from app.validators import validate_case, apply_missing_policies
from app.scoring_rules import compute_dimension_scores, aggregate_score, decision_label
from app.interpretability import explain_dimensions

app = typer.Typer()

@app.command()
def run_case(input: str, schema_path: str = str(SCHEMA_PATH), out: str = str(OUTPUTS_DIR / "case_result.json")):
    schema = load_schema(schema_path)
    with open(input, "r", encoding="utf-8") as f:
        case = yaml.safe_load(f)
    record = validate_case(case, schema)
    record = apply_missing_policies(record, schema)
    dim_scores = compute_dimension_scores(record)
    score = aggregate_score(dim_scores)
    label = decision_label(score)
    dim_expl = explain_dimensions(dim_scores)
    result = {"record": record, "dim_scores": dim_scores, "dim_explain": dim_expl, "score": score, "label": label}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    with open(out, "w", encoding="utf-8") as fo:
        json.dump(result, fo, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    app()
