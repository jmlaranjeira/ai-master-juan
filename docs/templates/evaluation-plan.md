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

