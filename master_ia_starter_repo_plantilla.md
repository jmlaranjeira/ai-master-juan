# Máster IA — Starter Repo (Plantilla)

> Copia/pega estos archivos en tu nuevo monorepo `ai-master-juan/`.
> Estructura pensada para 12 meses, con ML clásico, DL, LLM/RAG y MLOps.

---

## Árbol de carpetas
```
ai-master-juan/
  00-foundations/
    notebooks/
    src/
  10-ml-classic/
    data/            # (gitignored)
    src/
    artifacts/
  20-deep-learning/
    src/
    experiments/
  30-llm-rag/
    src/
    eval/
    indexes/
  40-mlops/
    pipelines/
    infra/
  50-capstone/
    agua-dulce/
    dogcatcher/
  shared/
    utils/
    prompts/
    configs/
  docs/
    roadmap.md
    templates/
    backlog.md
  services/
    api/
      main.py
  tests/
    test_api.py
  .github/workflows/ci.yml
  .pre-commit-config.yaml
  .gitignore
  Makefile
  pyproject.toml
  docker/Dockerfile
  .env.example
  README.md
```

---

## README.md
```markdown
# AI Master – Monorepo (Juan)

Monorepo para mi Máster autodidacta en IA: fundamentos → ML clásico → DL → LLM/RAG → MLOps → Capstone.

## Quickstart

1. Requisitos: Python 3.11+, Git, Docker, Poetry, pre-commit.
2. Instala:
   ```bash
   pre-commit install
   poetry install --with dev
   ```
3. Lint + tests:
   ```bash
   make check
   ```
4. Entrena ejemplo sklearn y sirve API:
   ```bash
   make train-classic
   make run-api
   ```

## Estructura
- `00-foundations/`: notebooks "from-scratch" (regresión lineal/logística) y NumPy/Pandas.
- `10-ml-classic/`: pipelines sklearn + FastAPI.
- `20-deep-learning/`: PyTorch (visión/NLP) con experiment tracking.
- `30-llm-rag/`: RAG con eval (RAGAS, recall@k) y guardrails.
- `40-mlops/`: MLflow, orquestación, despliegue, observabilidad.
- `50-capstone/`: Agua Dulce / Dogcatcher v2.
- `services/api/`: API de inferencia (FastAPI).
- `docs/`: roadmap, plantillas, backlog.

## Métricas transversales
- Calidad (F1/accuracy/bleu/faithfulness), latencia p50/p95, coste/1k req, cobertura de tests, seguridad (inyecciones).

## Roadmap
Consulta `docs/roadmap.md` y `docs/backlog.md`.
```

---

## .gitignore
```gitignore
# Python
__pycache__/
*.pyc
.venv/
.env

# Data/Artifacts
10-ml-classic/data/
**/artifacts/
30-llm-rag/indexes/

# Misc
.idea/
.vscode/
.DS_Store
```

---

## pyproject.toml (Poetry)
```toml
[tool.poetry]
name = "ai-master-juan"
version = "0.1.0"
description = "Monorepo del Máster autodidacta en IA"
authors = ["Juan"]
readme = "README.md"
packages = [
  { include = "shared" },
  { include = "services" }
]

[tool.poetry.dependencies]
python = "^3.11"
numpy = "^2.0.0"
pandas = "^2.2.0"
scikit-learn = "^1.5.0"
matplotlib = "^3.8.0"
fastapi = "^0.115.0"
uvicorn = {version = "^0.30.0", extras=["standard"]}
joblib = "^1.4.0"
pydantic = "^2.7.0"
mlflow = "^2.14.0"
loguru = "^0.7.0"
rich = "^13.7.0"

# DL + LLM stack
torch = "^2.3.0"
torchvision = "^0.18.0"
transformers = "^4.43.0"
datasets = "^2.19.0"
faiss-cpu = "^1.8.0"
sentence-transformers = "^3.0.0"
ragas = "^0.1.14"
evaluate = "^0.4.2"

[tool.poetry.group.dev.dependencies]
pytest = "^8.2.0"
pytest-cov = "^5.0.0"
ruff = "^0.6.0"
black = "^24.8.0"
isort = "^5.13.0"
pre-commit = "^3.7.0"
httpx = "^0.27.0"
requests = "^2.32.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

---

## .pre-commit-config.yaml
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.8.0
    hooks:
      - id: black
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.8
    hooks:
      - id: ruff
        args: ["--fix"]
  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: end-of-file-fixer
      - id: trailing-whitespace
```

---

## .github/workflows/ci.yml
```yaml
name: ci

on:
  push:
    branches: [ main ]
  pull_request:

jobs:
  build-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install Poetry
        run: |
          pip install poetry
          poetry config virtualenvs.create false
      - name: Install deps
        run: poetry install --with dev
      - name: Lint & Format
        run: pre-commit run --all-files
      - name: Tests
        run: pytest -q --maxfail=1 --disable-warnings
      - name: Build API image (smoke)
        run: |
          docker build -f docker/Dockerfile -t ai-master-api:ci .
```

---

## Makefile
```makefile
.PHONY: setup check train-classic run-api docker-build docker-run mlflow

setup:
	pre-commit install
	poetry install --with dev

check:
	pre-commit run --all-files
	pytest -q --maxfail=1 --disable-warnings

train-classic:
	python 10-ml-classic/src/train_sklearn_tabular.py

run-api:
	uvicorn services.api.main:app --reload --port 8000

docker-build:
	docker build -f docker/Dockerfile -t ai-master-api:latest .

docker-run:
	docker run --rm -p 8000:8000 ai-master-api:latest

mlflow:
	mlflow ui --host 0.0.0.0 --port 5000
```

---

## docker/Dockerfile
```dockerfile
FROM python:3.11-slim
WORKDIR /app

# Runtime deps solo para API de ejemplo
RUN pip install --no-cache-dir fastapi uvicorn[standard] scikit-learn joblib numpy pydantic

COPY services /app/services
COPY 10-ml-classic/artifacts /app/10-ml-classic/artifacts

EXPOSE 8000
CMD ["uvicorn", "services.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## services/api/main.py
```python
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
```

---

## 10-ml-classic/src/train_sklearn_tabular.py
```python
from __future__ import annotations
import os
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier

ARTIFACTS = Path(__file__).resolve().parents[1] / "artifacts"
ARTIFACTS.mkdir(parents=True, exist_ok=True)

# Ejemplo: dataset sintético si no hay datos reales
np.random.seed(42)
N = 1000
X_num = np.random.randn(N, 3)
X_cat = np.random.choice(["a", "b", "c"], size=(N, 1))
y = (X_num[:, 0] + 0.5 * (X_cat[:, 0] == "a").astype(float) + np.random.randn(N) * 0.5 > 0).astype(int)

df = pd.DataFrame(X_num, columns=["n1", "n2", "n3"])
df["cat1"] = X_cat
df["target"] = y

X = df.drop("target", axis=1)
y = df["target"]

num_feats = ["n1", "n2", "n3"]
cat_feats = ["cat1"]

pre = ColumnTransformer(
    transformers=[
        ("num", Pipeline([("imp", SimpleImputer()), ("sc", StandardScaler())]), num_feats),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")), ("oh", OneHotEncoder())]), cat_feats),
    ]
)

pipe = Pipeline(steps=[
    ("pre", pre),
    ("clf", RandomForestClassifier(n_estimators=200, random_state=42)),
])

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
pipe.fit(X_tr, y_tr)

pred = pipe.predict(X_te)
proba = pipe.predict_proba(X_te)[:, 1]
auc = roc_auc_score(y_te, proba)
print(classification_report(y_te, pred))
print({"roc_auc": auc})

joblib.dump(pipe, ARTIFACTS / "model.joblib")
print(f"Saved model → {ARTIFACTS / 'model.joblib'}")
```

---

## 30-llm-rag/src/rag_pipeline.py
```python
from __future__ import annotations
from pathlib import Path
from dataclasses import dataclass

from datasets import Dataset
from sentence_transformers import SentenceTransformer
import faiss

@dataclass
class RAGIndex:
    index: faiss.IndexFlatIP
    embeddings: list[list[float]]
    texts: list[str]


def build_index(texts: list[str], model_name: str = "sentence-transformers/all-MiniLM-L6-v2") -> RAGIndex:
    model = SentenceTransformer(model_name)
    emb = model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    idx = faiss.IndexFlatIP(emb.shape[1])
    idx.add(emb)
    return RAGIndex(index=idx, embeddings=emb, texts=texts)


def search(query: str, rag: RAGIndex, k: int = 5, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    model = SentenceTransformer(model_name)
    q = model.encode([query], normalize_embeddings=True)
    D, I = rag.index.search(q, k)
    return [(float(D[0][i]), rag.texts[I[0][i]]) for i in range(min(k, len(rag.texts)))]
```

---

## 30-llm-rag/eval/evaluate_rag.py (RAGAS esqueleto)
```python
from __future__ import annotations
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision, context_recall
from datasets import Dataset

# Espera un dataset con columnas: question, answer, contexts
# contexts es list[str]

def eval_rag(records: list[dict]):
    ds = Dataset.from_list(records)
    result = evaluate(ds, metrics=[faithfulness, answer_relevancy, context_precision, context_recall])
    return result

if __name__ == "__main__":
    # Ejemplo mínimo
    recs = [
        {
            "question": "¿Horario de la tienda?",
            "answer": "Abrimos de 10 a 20h.",
            "contexts": ["Horario: 10-20h de lunes a sábado."]
        }
    ]
    print(eval_rag(recs))
```

---

## tests/test_api.py
```python
from fastapi.testclient import TestClient
from services.api.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert "status" in r.json()
```

---

## docs/roadmap.md (resumen operativo)
```markdown
# Roadmap Máster IA (12 meses)

M1: Fundamentos + proyecto tabular.
M2: ML end-to-end con API y CI.
M3–M4: PyTorch (visión+NLP) con experiment tracking.
M5–M6: LLM/RAG con evaluación y seguridad.
M7–M8: MLOps (MLflow, despliegue, observabilidad).
M9–M12: Capstone (Agua Dulce / Dogcatcher) + portfolio.

Rúbrica global: suficiente → bien → excelente (definidas en el plan).
```

---

## docs/templates/README-project.md
```markdown
# {Proyecto}

## Problema y contexto
¿Qué resuelve, para quién, impacto esperado?

## Datos y metodología
Dataset, limpieza, splits, validación, métricas.

## Arquitectura
Diagrama breve + decisiones clave.

## Resultados
Métricas (con intervalos), coste/latencia si aplica, análisis de errores.

## Reproducibilidad
```bash
poetry install
python train.py
uvicorn services.api.main:app --reload
```

## Limitaciones y trabajo futuro
Riesgos, deuda técnica, siguientes experimentos.
```

---

## docs/backlog.md (issues sugeridos)
```markdown
# Backlog inicial

## Milestone M1
- [ ] Implementar regresión lineal "from-scratch" con gradiente y tests de gradiente.
- [ ] Notebook de regresión logística con regularización L2 y comparación con sklearn.
- [ ] Proyecto tabular: baseline + pipeline sklearn + ROC-AUC/F1 + curva de aprendizaje.
- [ ] Esqueleto de API FastAPI + endpoint /predict + test de contrato.

## Milestone M2
- [ ] Dockerizar API, añadir GitHub Actions (build + tests).
- [ ] Añadir validación cruzada y calibración de probabilidades.
- [ ] Añadir monitoring mínimo (latencia p95, tasa de error), aunque sea simulado.

## Milestone M3–M4
- [ ] PyTorch CIFAR-10 con aug + early stopping + tensorboard.
- [ ] NLP: clasificador con transformer pequeño + comparación con baseline clásico.
- [ ] Ablations y análisis de errores (matriz de confusión + ejemplos mal clasificados).

## Milestone M5–M6
- [ ] RAG: indexación + búsqueda + respuesta con evaluación (RAGAS, recall@k).
- [ ] Pruebas de seguridad (inyecciones, PII) y guardrails básicos.
- [ ] Panel de costes por 1k consultas (estimado).

## Milestone M7–M8
- [ ] MLflow para versiones de modelos + promoción a prod.
- [ ] Orquestación (GH Actions/Prefect) de entrenamiento periódico.
- [ ] Observabilidad: latencia p50/p95, errores, drift (placeholder) y alertas.

## Milestone M9–M12 (Capstone)
- [ ] Diseño detallado + KPIs de negocio.
- [ ] Implementación, demo, y guía de despliegue "one-click".
- [ ] Post técnico con resultados y ROI.
```

---

## .env.example
```env
# Variables de ejemplo
ENV=dev
MODEL_PATH=10-ml-classic/artifacts/model.joblib
```


---

# Extensiones para M3–M6: PyTorch, RAG y MLOps

A continuación se añaden plantillas listas para usar en **20-deep-learning**, **30-llm-rag** y **40-mlops**, además de nuevas tareas y workflows.

## 20-deep-learning/ (PyTorch · CIFAR-10)

### 20-deep-learning/experiments/cifar10_train.py
```python
from __future__ import annotations
import os
from dataclasses import dataclass
from pathlib import Path

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
from torch.utils.tensorboard import SummaryWriter

try:
    import mlflow
    MLFLOW = True
except Exception:
    MLFLOW = False

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
RUN_DIR = Path("20-deep-learning/experiments/runs")
RUN_DIR.mkdir(parents=True, exist_ok=True)

class SmallCNN(nn.Module):
    def __init__(self, num_classes: int = 10):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Flatten(),
            nn.Linear(64 * 8 * 8, 256), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(256, num_classes)
        )

    def forward(self, x):
        return self.net(x)

@dataclass
class Config:
    batch_size: int = 128
    epochs: int = 15
    lr: float = 1e-3
    early_stop_patience: int = 3


def accuracy(logits, y):
    preds = logits.argmax(dim=1)
    return (preds == y).float().mean().item()


def train(cfg: Config = Config()):
    tfm = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomCrop(32, padding=4),
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.247, 0.243, 0.261)),
    ])
    tfm_val = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.247, 0.243, 0.261)),
    ])

    train_ds = datasets.CIFAR10(root="20-deep-learning/data", train=True, download=True, transform=tfm)
    val_ds = datasets.CIFAR10(root="20-deep-learning/data", train=False, download=True, transform=tfm_val)

    train_dl = DataLoader(train_ds, batch_size=cfg.batch_size, shuffle=True, num_workers=2)
    val_dl = DataLoader(val_ds, batch_size=cfg.batch_size, shuffle=False, num_workers=2)

    model = SmallCNN().to(DEVICE)
    opt = optim.Adam(model.parameters(), lr=cfg.lr)
    criterion = nn.CrossEntropyLoss()
    writer = SummaryWriter(log_dir=str(RUN_DIR / "cifar10"))

    best_acc = 0.0
    patience = 0

    if MLFLOW:
        mlflow.set_experiment("dl-cifar10")
        mlflow.start_run()
        mlflow.log_params(vars(cfg))

    for epoch in range(cfg.epochs):
        model.train()
        total_loss = 0.0
        total_acc = 0.0
        for x, y in train_dl:
            x, y = x.to(DEVICE), y.to(DEVICE)
            opt.zero_grad()
            logits = model(x)
            loss = criterion(logits, y)
            loss.backward()
            opt.step()
            total_loss += loss.item()
            total_acc += accuracy(logits, y)
        train_loss = total_loss / len(train_dl)
        train_acc = total_acc / len(train_dl)

        model.eval()
        val_loss = 0.0
        val_acc = 0.0
        with torch.no_grad():
            for x, y in val_dl:
                x, y = x.to(DEVICE), y.to(DEVICE)
                logits = model(x)
                loss = criterion(logits, y)
                val_loss += loss.item()
                val_acc += accuracy(logits, y)
        val_loss /= len(val_dl)
        val_acc /= len(val_dl)

        writer.add_scalars("loss", {"train": train_loss, "val": val_loss}, epoch)
        writer.add_scalars("acc", {"train": train_acc, "val": val_acc}, epoch)
        if MLFLOW:
            mlflow.log_metrics({"train_loss": train_loss, "val_loss": val_loss, "train_acc": train_acc, "val_acc": val_acc}, step=epoch)

        # Early stopping
        if val_acc > best_acc:
            best_acc = val_acc
            patience = 0
            torch.save(model.state_dict(), RUN_DIR / "cifar10_best.pt")
        else:
            patience += 1
            if patience >= cfg.early_stop_patience:
                break

    if MLFLOW:
        mlflow.log_metric("best_val_acc", best_acc)
        mlflow.log_artifact(str(RUN_DIR / "cifar10_best.pt"))
        mlflow.end_run()

    print({"best_val_acc": best_acc})

if __name__ == "__main__":
    train()
```

### Makefile (añadir objetivos)
```makefile
train-cifar:
	python 20-deep-learning/experiments/cifar10_train.py

tensorboard:
	tensorboard --logdir 20-deep-learning/experiments/runs --port 6006
```

---

## 30-llm-rag/ (RAG end-to-end + eval)

### 30-llm-rag/src/rag_app.py (esqueleto end-to-end)
```python
from __future__ import annotations
from pathlib import Path
from typing import List
from dataclasses import dataclass
from transformers import pipeline
from .rag_pipeline import build_index, search, RAGIndex

DOCS_DIR = Path("30-llm-rag/corpus")
DOCS_DIR.mkdir(parents=True, exist_ok=True)

@dataclass
class LLMConfig:
    task: str = "text-generation"  # placeholder básico
    model: str = "gpt2"            # sustituir por proveedor/endpoint productivo
    max_new_tokens: int = 128


def load_docs() -> list[str]:
    texts = []
    for p in DOCS_DIR.glob("**/*.txt"):
        texts.append(p.read_text(encoding="utf-8"))
    return texts


def llm_answer(prompt: str, cfg: LLMConfig = LLMConfig()) -> str:
    # En producción, sustituye por tu proveedor (OpenAI, Azure, etc.)
    gen = pipeline(cfg.task, model=cfg.model)
    out = gen(prompt, max_new_tokens=cfg.max_new_tokens)
    # pipeline devuelve lista de dicts
    if isinstance(out, list) and len(out) > 0:
        text = out[0].get("generated_text", "")
    else:
        text = str(out)
    return text


def answer(query: str, rag: RAGIndex, k: int = 4) -> dict:
    ctx = search(query, rag, k=k)
    context_text = "

".join([c for _, c in ctx])
    prompt = f"""
Eres un asistente que responde basándose solo en el CONTEXTO.
Si no está en el contexto, responde: "No tengo esa información".

CONTEXTO:
{context_text}

PREGUNTA: {query}
RESPUESTA:
"""
    ans = llm_answer(prompt)
    return {"answer": ans, "contexts": [c for _, c in ctx]}

if __name__ == "__main__":
    docs = load_docs()
    rag = build_index(docs)
    print(answer("¿Cuál es el horario?", rag))
```

### 30-llm-rag/eval/build_eval_dataset.py
```python
from __future__ import annotations
from pathlib import Path
import json

CORPUS = Path("30-llm-rag/corpus")
OUT = Path("30-llm-rag/eval/eval_records.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

# Define aquí tus pares Q/A de referencia
QAS = [
    {"q": "¿Horario?", "a": "Horario: 10-20h de lunes a sábado."},
]

if __name__ == "__main__":
    contexts = []
    for p in CORPUS.glob("**/*.txt"):
        contexts.append(p.read_text(encoding="utf-8"))

    # RAGAS espera lista de dicts: question, answer, contexts(list[str])
    records = [{"question": qa["q"], "answer": qa["a"], "contexts": contexts} for qa in QAS]
    OUT.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved → {OUT}")
```

### 30-llm-rag/eval/run_ragas_eval.py
```python
from __future__ import annotations
import json
from pathlib import Path
from evaluate_rag import eval_rag

if __name__ == "__main__":
    fp = Path("30-llm-rag/eval/eval_records.json")
    records = json.loads(fp.read_text(encoding="utf-8"))
    res = eval_rag(records)
    print(res)
```

### Makefile (añadir objetivos RAG)
```makefile
rag-index-demo:
	python -c "from 30-llm-rag.src.rag_app import load_docs, build_index, answer; docs=load_docs(); rag=build_index(docs); print(answer('¿Horario?', rag))"

rag-eval:
	python 30-llm-rag/eval/build_eval_dataset.py && \
	python 30-llm-rag/eval/run_ragas_eval.py
```

---

## 40-mlops/ (MLflow · Registro y Promoción)

### 40-mlops/pipelines/train_register.py
```python
from __future__ import annotations
from pathlib import Path
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

mlflow.set_experiment("classic-register")

if __name__ == "__main__":
    X, y = load_breast_cancer(return_X_y=True, as_frame=True)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    with mlflow.start_run() as run:
        clf = RandomForestClassifier(n_estimators=300, random_state=42)
        clf.fit(Xtr, ytr)
        proba = clf.predict_proba(Xte)[:, 1]
        auc = roc_auc_score(yte, proba)
        mlflow.log_metric("roc_auc", auc)
        mlflow.sklearn.log_model(clf, artifact_path="model", registered_model_name="classic_model")
        print({"run_id": run.info.run_id, "roc_auc": auc})
```

### 40-mlops/pipelines/promote_on_metric.py
```python
from __future__ import annotations
import mlflow

MODEL_NAME = "classic_model"

if __name__ == "__main__":
    client = mlflow.tracking.MlflowClient()
    versions = client.search_model_versions(f"name='{MODEL_NAME}'")
    # Ordenar por última métrica conocida (si está en tags)
    # Como ejemplo simple, promovemos la última versión creada
    if not versions:
        raise SystemExit("No hay versiones del modelo registradas")
    latest = sorted(versions, key=lambda v: int(v.version))[-1]
    client.transition_model_version_stage(name=MODEL_NAME, version=latest.version, stage="Staging")
    print(f"Promovido {MODEL_NAME} v{latest.version} → Staging")
```

### .github/workflows/model-promotion.yml
```yaml
name: model-promotion
on:
  workflow_dispatch:
  push:
    paths:
      - '40-mlops/pipelines/**'

jobs:
  promote:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install Poetry
        run: |
          pip install poetry
          poetry config virtualenvs.create false
      - name: Install deps
        run: poetry install --with dev
      - name: Train & Register
        run: python 40-mlops/pipelines/train_register.py
      - name: Promote to Staging
        run: python 40-mlops/pipelines/promote_on_metric.py
```

### Makefile (añadir objetivos MLOps)
```makefile
mlflow-train-register:
	python 40-mlops/pipelines/train_register.py

mlflow-promote:
	python 40-mlops/pipelines/promote_on_metric.py
```

---

## tests/test_rag.py (básico)
```python
from 30-llm-rag.src.rag_pipeline import build_index, search

def test_rag_search_returns_results():
    texts = ["Horario: 10-20h.", "Ubicación: Calle Mayor 1."]
    rag = build_index(texts)
    res = search("¿Horario?", rag)
    assert len(res) >= 1
```

---

## docs/templates/release-readiness.md (Checklist)
```markdown
# Release Readiness Checklist

**Calidad**
- [ ] Métrica principal (F1/ROC-AUC/faithfulness) >= umbral definido
- [ ] Análisis de errores y casos límite documentados

**Operación**
- [ ] Docker image versionada
- [ ] Observabilidad: latencia p50/p95, error rate, logs
- [ ] Runbook y alarmas definidas

**Seguridad**
- [ ] Tests de inyección / PII pasan
- [ ] Dependencias auditadas

**Coste**
- [ ] Estimación de coste por 1k req
- [ ] Presupuesto y límites configurados
```

---

## docs/templates/evaluation-plan.md (Plan de evaluación)
```markdown
# Plan de Evaluación

## Métricas
- ML clásico: ROC-AUC, F1, calibración
- DL visión: top-1 acc, curva aprendizaje
- LLM/RAG: recall@k, context_precision, faithfulness, latencia p95, coste

## Protocolo
1. Define dataset de validación (fijado y versionado)
2. Ejecuta ablations (1 cambio por experimento)
3. Registra resultados en MLflow con params/metrics
4. Degrada/Promueve según umbrales y deltas
```

---

## shared/prompts/llm_study_pack.md (pack de prompts útiles)
```markdown
# LLM Study Pack

## Explicación guiada
Explica *{tema}* con intuición + fórmula + ejemplo en Python. Termina con 5 ejercicios y soluciones.

## Debug socrático
Mi entrenamiento falla de esta forma: *{síntoma}*. Hazme preguntas diagnósticas y propone 3 experimentos mínimos.

## Evaluación RAG
Dado este set Q/A y mis respuestas, calcula recall@k y faithfulness. Sugiere 5 mejoras de chunking/prompt.

## Seguridad
Genera 20 pruebas de inyección específicas para este dominio y evalúa mis guardrails.
```

---

# Backlog — Nuevas tareas añadidas

- [ ] `train-cifar` entrenando y guardando `cifar10_best.pt` + tensorboard (`make tensorboard`).
- [ ] `rag-index-demo` con 2–3 documentos en `30-llm-rag/corpus/` y prueba de pregunta.
- [ ] `rag-eval` generando `eval_records.json` y corriendo RAGAS.
- [ ] `mlflow-train-register` + `mlflow-promote` (revisar UI en `make mlflow`).
- [ ] Completar `release-readiness` antes de cada entrega.

