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

