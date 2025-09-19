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

