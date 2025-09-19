FROM python:3.11-slim
WORKDIR /app

# Runtime deps solo para API de ejemplo
RUN pip install --no-cache-dir fastapi uvicorn[standard] scikit-learn joblib numpy pydantic

COPY services /app/services
COPY 10-ml-classic/artifacts /app/10-ml-classic/artifacts

EXPOSE 8000
CMD ["uvicorn", "services.api.main:app", "--host", "0.0.0.0", "--port", "8000"]

