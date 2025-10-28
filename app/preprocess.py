from typing import Dict, Any
from .validators import apply_missing_policies

def apply_missing_policies_public(record: Dict[str, Any], schema: dict) -> Dict[str, Any]:
    return apply_missing_policies(record, schema)
