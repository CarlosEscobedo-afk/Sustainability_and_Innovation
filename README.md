# Early-Stage Idea Evaluation — Case Study Runnable (No-Data Mode)

Este proyecto acompaña un artículo metodológico. Permite **correr un caso de estudio end-to-end** sin datos de entrenamiento, y deja listo el **pipeline ML** para ser entrenado cuando exista un dataset.

## Modos de ejecución

### 1) Case Mode (hoy, sin datos)
Valida el contrato de datos y calcula sub-scores por dimensión + decisión final con explicabilidad.
```bash
pip install -r requirements.txt
python -m app.cli run_case case_study/caso_1.yaml
# -> outputs/case_result.json
```

### 2) Train Mode (futuro, con datos)
Cuando dispongas de `data/train.csv`, podrás construir y persistir un modelo (no incluido aquí por falta de datos).
El pipeline está en `app/ml_pipeline.py`.

## Estructura
- `schema/variables.yaml`: contrato de datos (sin datos).
- `case_study/caso_1.yaml`: caso de estudio (un registro).
- `app/`: código (validación, scoring, CLI, pipeline ML).
- `tests/`: pruebas mínimas.
- `outputs/`: resultados del caso.

## Notas
- Este repositorio **no** contiene datasets.
- El **Case Mode** utiliza un motor de reglas transparente (no-ML) para demostrar el flujo y la explicabilidad.
- El pipeline ML es modular y compatible con scikit-learn (ColumnTransformer + RF).

## Licencia
MIT (o la que definas).
