# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **self-taught AI Master's program monorepo** designed as a 12-month journey for transitioning from Senior Full Stack Developer to AI Engineer/MLOps. The project follows a structured progression through AI/ML fundamentals, classical ML, deep learning, LLM/RAG, and MLOps with production-ready deployments.

### Master's Program Objectives
- **Timeline**: 12 months (8-10 hours/week)
- **Target Role**: AI Engineer / MLOps / Applied ML
- **Background**: Senior Full Stack Developer with systems/platform experience
- **Focus**: LLM-first approach with solid foundations, emphasizing practical deployments and measurable results

### Learning Philosophy
- **Actionable deliverables**: Each month produces a public artifact (repo, demo, metrics)
- **Production mindset**: End-to-end pipelines with APIs, CI/CD, monitoring, and cost tracking
- **Measurable outcomes**: Objective rubrics (sufficient → good → excellent) with clear metrics
- **ChatGPT integration**: Used as tutor, pair programmer, evaluator, and red-team partner

## Development Commands

### Setup and Installation
```bash
# Initial setup (installs Poetry dependencies and pre-commit hooks)
make setup

# Install dependencies manually
poetry install --with dev
pre-commit install
```

### Quality Checks
```bash
# Run linting, formatting, and tests
make check

# Individual quality checks
pre-commit run --all-files  # Runs ruff, black, isort, trailing-whitespace
pytest -q --maxfail=1 --disable-warnings
```

### Machine Learning Training
```bash
# Train classic ML model (sklearn with synthetic data)
make train-classic

# Train deep learning model (CIFAR-10 with PyTorch)
make train-cifar

# MLflow model registry and promotion
make mlflow-train-register
make mlflow-promote
```

### API and Services
```bash
# Run FastAPI inference server (port 8000)
make run-api

# Docker operations
make docker-build
make docker-run
```

### Monitoring and Visualization
```bash
# MLflow UI (port 5000)
make mlflow

# TensorBoard for deep learning experiments (port 6006)
make tensorboard
```

### RAG and LLM Operations
```bash
# Run RAG indexing demo
make rag-index-demo

# Evaluate RAG system with RAGAS metrics
make rag-eval
```

## Master's Program Roadmap

### 6-Block Structure (12 months)
1. **Block 1 - Foundations (Month 1)**: From-scratch implementations (linear/logistic regression), NumPy/Pandas mastery
2. **Block 2 - Classical ML (Month 2)**: End-to-end pipelines with APIs, tests, and CI/CD
3. **Block 3-4 - Deep Learning (Months 3-4)**: PyTorch CNNs (CIFAR-10) and Transformers with experiment tracking
4. **Block 5-6 - LLM/RAG (Months 5-6)**: Production RAG systems with evaluation (RAGAS), security testing, cost tracking
5. **Block 7-8 - MLOps (Months 7-8)**: Model registry, orchestration, monitoring, deployment automation
6. **Block 9-12 - Capstone (Months 9-12)**: Real-world projects (Agua Dulce/Dogcatcher v2) with business impact

### Success Metrics Per Block
- **Sufficient**: Reproducible pipelines, clear documentation
- **Good**: Automated training/deployment, quality & cost metrics, tests & observability
- **Excellent**: Security, reliability, automated evaluation, cost control, documented business impact

## Project Architecture

This monorepo implements the Master's program structure with production-ready components for each learning block.

### Directory Structure
- **00-foundations/**: From-scratch implementations and fundamental algorithms
- **10-ml-classic/**: Classical ML with scikit-learn, produces `artifacts/model.joblib`
- **20-deep-learning/**: PyTorch experiments with TensorBoard logging to `experiments/runs/`
- **30-llm-rag/**: RAG implementation with FAISS indexing and RAGAS evaluation
- **40-mlops/**: MLflow model registry and promotion pipelines
- **50-capstone/**: Final projects (agua-dulce/, dogcatcher/) with business value
- **services/api/**: FastAPI inference server that loads models from `10-ml-classic/artifacts/`
- **shared/**: Common utilities and prompts across projects (includes ChatGPT study prompts)
- **docs/**: Templates, roadmaps, and evaluation plans
- **tests/**: API and component tests

### Key Integration Points

**Model Pipeline**: `10-ml-classic/src/train_sklearn_tabular.py` → `artifacts/model.joblib` → `services/api/main.py`

**Experiment Tracking**: All training scripts integrate with MLflow for metrics and model registry

**RAG System**:
- Index building: `30-llm-rag/src/rag_pipeline.py` (FAISS + sentence-transformers)
- Application layer: `30-llm-rag/src/rag_app.py`
- Evaluation: `30-llm-rag/eval/` with RAGAS metrics

**Continuous Integration**:
- `.github/workflows/ci.yml`: Runs linting, tests, and Docker build
- `.github/workflows/model-promotion.yml`: MLflow model registry workflow

### Technology Stack
- **ML**: scikit-learn, PyTorch, MLflow, FAISS, sentence-transformers, RAGAS
- **API**: FastAPI, uvicorn, Pydantic
- **Quality**: ruff, black, isort, pytest, pre-commit
- **Infrastructure**: Docker, Poetry, GitHub Actions

### Development Notes
- Python 3.11+ required
- Uses Poetry for dependency management
- Pre-commit hooks enforce code quality (ruff, black, isort)
- All experiments should integrate with MLflow for tracking
- RAG evaluation uses RAGAS framework for faithfulness and relevance metrics
- API serves models from the artifacts directory with health checks and prediction endpoints

### Key Capstone Projects
- **Agua Dulce**: WhatsApp/Telegram sales assistant with catalog + RAG policies + payments
- **Dogcatcher v2**: Intelligent Datadog log aggregation agent that groups by semantic patterns, avoids Jira duplicates
- **Olinto-Bots**: Multi-tenant bot platform with templates and observability

### Evaluation Framework
- **Classical ML**: ROC-AUC, F1, calibration curves, learning curves
- **Deep Learning**: Top-1 accuracy, training curves, ablation studies
- **LLM/RAG**: RAGAS metrics (faithfulness, answer_relevancy), recall@k, latency p95, cost per 1k queries
- **MLOps**: Deployment automation, monitoring dashboards, rollback capabilities
- **Security**: Prompt injection tests, PII detection, dependency audits

### Quality Standards
Each project must include:
- Reproducible setup (`make setup`)
- Quality checks (`make check`)
- Clear README with problem/solution/metrics
- Docker containerization
- Cost tracking and latency measurements
- Security considerations and testing
