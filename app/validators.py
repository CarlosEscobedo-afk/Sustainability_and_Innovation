from typing import Dict, Any

def validate_case(record: Dict[str, Any], schema: dict) -> Dict[str, Any]:
    validated = {}
    for dim, content in schema.get("dimensions", {}).items():
        for var in content.get("variables", []):
            name = var["name"]
            if name not in record or record[name] is None:
                validated[name] = None
                continue
            val = record[name]
            t = var["type"]
            if t == "ordinal":
                assert int(val) in var["scale"], f"{name} fuera de escala"
                validated[name] = int(val)
            elif t == "categorical":
                assert str(val).lower() in [str(x).lower() for x in var["domain"]], f"{name} fuera de dominio"
                validated[name] = str(val).lower()
            elif t == "continuous_pos":
                v = float(val)
                assert v >= (var.get("min", 0)), f"{name} debe ser >= {var.get('min',0)}"
                validated[name] = v
            else:
                raise ValueError(f"Tipo no soportado: {t}")
    return validated

def apply_missing_policies(record: Dict[str, Any], schema: dict) -> Dict[str, Any]:
    for dim, content in schema.get("dimensions", {}).items():
        for var in content.get("variables", []):
            name = var["name"]
            if record.get(name) is None:
                t = var["type"]
                if t == "ordinal":
                    scale = var["scale"]
                    record[name] = scale[len(scale)//2]
                elif t == "categorical":
                    record[name] = var["domain"][0]
                elif t == "continuous_pos":
                    record[name] = max(0.0, float(var.get("min", 0)))
    return record
