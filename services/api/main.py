from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
import joblib
import pathlib

app = FastAPI(title="AI Master – Inference API")


class Input(BaseModel):
    features: list[float]


MODEL_PATH = (
    pathlib.Path(__file__).resolve().parents[2]
    / "10-ml-classic"
    / "artifacts"
    / "model.joblib"
)
model = None


@app.on_event("startup")
def load_model():
    global model
    if MODEL_PATH.exists():
        model = joblib.load(MODEL_PATH)


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict")
def predict(inp: Input):
    if model is None:
        raise HTTPException(503, "Model not loaded")
    X = np.array([inp.features])
    if hasattr(model, "predict_proba"):
        y = model.predict_proba(X).tolist()
    else:
        y = model.predict(X).tolist()
    return {"prediction": y}

