.PHONY: setup check train-classic run-api docker-build docker-run mlflow train-cifar tensorboard rag-index-demo rag-eval mlflow-train-register mlflow-promote

setup:
	pre-commit install
	poetry install --with dev

check:
	pre-commit run --all-files
	PYTHONPATH=. poetry run pytest -q --maxfail=1 --disable-warnings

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

# Deep Learning
train-cifar:
	python 20-deep-learning/experiments/cifar10_train.py

tensorboard:
	tensorboard --logdir 20-deep-learning/experiments/runs --port 6006

# RAG
rag-index-demo:
	python 30-llm-rag/src/rag_app.py

rag-eval:
	python 30-llm-rag/eval/build_eval_dataset.py && \
	python 30-llm-rag/eval/run_ragas_eval.py

# MLOps (MLflow)
mlflow-train-register:
	python 40-mlops/pipelines/train_register.py

mlflow-promote:
	python 40-mlops/pipelines/promote_on_metric.py
