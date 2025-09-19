from __future__ import annotations

import mlflow

MODEL_NAME = "classic_model"

if __name__ == "__main__":
    client = mlflow.tracking.MlflowClient()
    versions = client.search_model_versions(f"name='{MODEL_NAME}'")
    if not versions:
        raise SystemExit("No hay versiones del modelo registradas")
    latest = sorted(versions, key=lambda v: int(v.version))[-1]
    client.transition_model_version_stage(
        name=MODEL_NAME, version=latest.version, stage="Staging"
    )
    print(f"Promovido {MODEL_NAME} v{latest.version} → Staging")
