from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

ORDINAL = ["I_novedad","I_prop_tecnologica","S_ambiental","S_social","C_acceso_mercado"]
CATEGORICAL = ["E_exp_sector"]
CONTINUOUS = ["F_inversion_inicial"]

def build_preprocessor():
    ordinal = Pipeline([("imp", SimpleImputer(strategy="most_frequent"))])
    categorical = Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                            ("ohe", OneHotEncoder(handle_unknown="ignore"))])
    continuous = Pipeline([("imp", SimpleImputer(strategy="median"))])
    return ColumnTransformer([
        ("ord", ordinal, ORDINAL),
        ("cat", categorical, CATEGORICAL),
        ("con", continuous, CONTINUOUS),
    ])

def build_pipeline():
    pre = build_preprocessor()
    clf = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42)
    return Pipeline([("pre", pre), ("clf", clf)])
