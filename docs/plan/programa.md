# Máster autodidacta en IA (12 meses) — versión mejorada y accionable

## 1) Respuesta clara y directa

Aquí tienes un plan desde cero, optimizado para tu perfil (full-stack senior + sistemas distribuidos), con hitos mensuales, entregables evaluables, rúbrica de dominio y uso intensivo de ChatGPT como tutor, pair-programmer y evaluador. El resultado: un portfolio con 5 proyectos “reclutables”, soltura real en LLMs/MLOps, y puentes directos a roles de **AI Engineer / MLOps / Applied ML** antes de 2026.

---

## 2) Cómo he llegado a este plan (qué mejora vs tu borrador)

* **LLM-first sin perder fundamentos:** mantengo matemáticas y ML clásico, pero priorizo **LLMs, RAG y MLOps** (tu ventaja competitiva como ingeniero de plataformas).
* **Cadencia ágil y entregables “reclutables”:** cada mes produce un artefacto público (repo, demo, README tipo paper, métricas).
* **Rúbrica objetiva de madurez:** defines “suficiente/bien/excelente” por hito para evitar autoengaños.
* **Integración con tu ecosistema:** Azure/Docker/CI, Datadog para métricas, y un **capstone** conectado a Olinto/Agua Dulce/Dogcatcher.
* **Evaluación automática y costos:** introduces tests, evals de LLM (RAGAS, recall\@k, latencias p95), y **cost tracking**.
* **ChatGPT como sistema** (no solo Q\&A): prompts de estudio, de refactor, de diseño experimental, y de “red team” para seguridad.

---

## 3) El plan (12 meses, 6 bloques)

### Bloque 0 · Preparación (1–2 semanas)

**Objetivo:** montar infraestructura de estudio y portfolio.
**Entregables:**

* Monorepo `ai-master-juan/` con carpetas:
  `00-foundations/`, `10-ml-classic/`, `20-deep-learning/`, `30-llm-rag/`, `40-mlops/`, `50-capstone/`, `docs/`, `benchmarks/`.
* Plantilla de README estándar (problema, datos, métricas, decisión técnica, “cómo reproducir”).
* Pipelines mínimos de CI (lint, tests). Docker base.
* Dashboard Datadog/Grafana: **latencia, throughput, coste por petición** (aunque sea mock inicialmente).
* “Contrato” contigo mismo: 8–10 h/semana, 2 sprints de 1 semana/mes.

---

### Bloque 1 · Fundamentos con puntería (Mes 1)

**Objetivo:** refrescar lo justo y practicar **desde cero**.
**Contenido:** álgebra lineal útil (vectores, normas, SVD), prob/estadística (Bayes, varianza), optimización (gradiente), **NumPy/Pandas**.
**Entregables:**

* Notebook “from-scratch”: **Regresión lineal** y **logística** implementadas a mano (gradiente y verificación numérica).
* Mini-Kaggle o dataset tabular real → **pipeline scikit-learn** con métricas claras (ROC-AUC/F1), curva de aprendizaje y error bars.
  **Rúbrica:**
* *Bien:* converge y reproduce métricas básicas.
* *Excelente:* compara con baseline regularizados, valida con k-fold y explica sesgo/varianza.

---

### Bloque 2 · ML clásico end-to-end (Mes 2)

**Objetivo:** cerrar el ciclo completo **datos → modelo → API → tests**.
**Contenido:** pipelines, feature engineering, métricas, validación, drift básico.
**Entregables:**

* Servicio FastAPI/Flask que sirva un modelo clásico.
* **Tests unitarios + contract tests** + smoke test de despliegue local.
* Informe breve tipo paper (2–3 páginas) en `docs/`.
  **Rúbrica:**
* *Bien:* API reproducible con README claro.
* *Excelente:* CI/CD que buildée, teste y publique imagen Docker; monitorización mínima (latencia y tasa de aciertos simulada).

---

### Bloque 3 · Deep Learning moderno (Meses 3–4)

**Objetivo:** soltura en PyTorch y arquitecturas clave.
**Contenido:** MLP, **CNNs** (visión), **Transformers** para texto, entrenamiento y regularización.
**Entregables:**

* Vision: **CIFAR-10** con data aug y early stopping; curva de pérdidas y tensorboard.
* NLP: clasificador **sentimiento** o **tema** con embeddings/transformer pequeño; comparación con baseline clásico.
  **Rúbrica:**
* *Bien:* scripts reproducibles y resultados > benchmark básico.
* *Excelente:* ablations (sin aug/aug, scheduler/no scheduler), explicación de trade-offs y coste/epoch.

---

### Bloque 4 · LLMs y RAG con cabeza (Meses 5–6)

**Objetivo:** construir asistentes robustos y medibles.
**Contenido:** **tokenización, embeddings, retrieval**, chunking, **RAG**, **evaluación de respuestas** (fidelidad), **seguridad** (prompt injection, PII), **costos**.
**Entregables:**

* **RAG vertical** sobre un dominio concreto (p.ej., documentación Olinto o manuales de clientes):

  * Index (FAISS/pgvector), pipeline de ingestión, **evaluador** con RAGAS/Recall\@k, panel de métricas.
  * Pruebas de **robustez**: perturba consultas, inyecciones, adversarial prompts; incident log.
* Informe: diseño, métricas, coste por 1k consultas, guía de operación.
  **Rúbrica:**
* *Bien:* responde con precisión en el “happy path”.
* *Excelente:* **eval automatizado**, alertas de degradación, tests de seguridad que pasan, **presupuesto por uso**.

---

### Bloque 5 · MLOps en serio (Meses 7–8)

**Objetivo:** pasar de “proyecto bonito” a **producto operable**.
**Contenido:** MLflow/W\&B (experimentos), feature store ligero, **contenedores**, **CI/CD**, despliegue cloud (Azure/AKS/App Service), **monitorización** (Datadog), **data & model drift**, **rollback**.
**Entregables:**

* Pipeline de entrenamiento orquestado (GitHub Actions/Prefect).
* Registro de modelos con versionado y **promoción a producción**.
* Dash de **latencia p50/p95**, tasa de error, coste estimado, alarmas.
  **Rúbrica:**
* *Bien:* despliegue automatizado reproducible.
* *Excelente:* **blue-green/canary**, dashboards útiles y runbooks (“si X falla, haz Y”).

---

### Bloque 6 · Capstone aplicado (Meses 9–12)

**Objetivo:** proyecto con valor de negocio y narrativa potente.
**Opciones alineadas contigo:**

1. **Agua Dulce**: asistente de ventas (WhatsApp/Telegram) con **catálogo + RAG de políticas + pagos**, reporting semanal y seguimiento de conversión.
2. **Dogcatcher v2**: agente que lee Datadog, agrupa logs por patrón semántico, **evita duplicados en Jira**, añade contexto, y aprende con feedback.
3. **Olinto-Bots**: plataforma multi-bot con plantillas, multi-tenant, y **observabilidad**.

**Entregables (mínimos comunes):**

* Demo en vivo (video corto), guía de despliegue “one-click”, **benchmarks** (latencia, coste, calidad), y postmortem de seguridad.
* Página de portfolio con caso de negocio, métricas antes/después y **ROI** estimado.
  **Rúbrica:**
* *Bien:* solución útil y estable.
* *Excelente:* historia de impacto + métricas sólidas + costes controlados + checklist de seguridad.

---

## 4) Cómo usar ChatGPT como ventaja injusta

* **Estudio guiado:** “Explícame SVD con visualización + 3 ejercicios graduados y soluciones.”
* **Código supervisado:** “Revisa esta clase de PyTorch, sugiere mejoras de estabilidad y añade tests.”
* **Diseño experimental:** “Propón 3 ablations para elevar F1 un 2% con coste limitado.”
* **Seguridad y red-teaming:** “Genera 20 ataques de prompt injection contra mi RAG y evalúa si escapan a mis guardrails.”
* **Tutor de entrevistas:** “Simula 5 preguntas de diseño de sistemas para un LLM en producción y evalúa mis respuestas con rúbrica.”
* **Guardarraíles de proyecto:** “Hazme una checklist de ‘release readiness’ para el capstone (test, observabilidad, costo, seguridad).”

---

## 5) Calendario de alto nivel (por mes)

* **M1:** Fundamentos + proyecto tabular clásico.
* **M2:** ML end-to-end con API y CI.
* **M3–M4:** PyTorch visión + NLP transformer pequeño.
* **M5–M6:** LLM/RAG con evals y seguridad.
* **M7–M8:** MLOps (orquestación, registry, despliegue, monitoreo, costos).
* **M9–M12:** Capstone + pulido de portfolio + artículo técnico y demo pública.

---

## 6) Rúbrica global de dominio

* **Suficiente:** reproduces pipelines, explicas decisiones principales, documentación clara.
* **Bien:** automatizas entrenamiento/despliegue, mides calidad y coste, añades tests y observabilidad.
* **Excelente:** seguridad y fiabilidad, eval automatizado, control de costes, historias de impacto y ROI, decisión técnica argumentada con datos.

---

## 7) Recursos curados (concreción y foco)

* **Fundamentos:** *Mathematics for Machine Learning* (Deisenroth) + playlists 3Blue1Brown (álgebra/probabilidad).
* **ML/DL:** *Hands-On ML* (Géron), *Dive into Deep Learning* (versión PyTorch).
* **LLMs:** Curso de Hugging Face (transformers, tokenizers), papers clave (Attention, RAG, LoRA/QLoRA).
* **MLOps:** Made With ML, Full Stack Deep Learning, **MLflow + FastAPI**, guías de Azure para desplegar contenedores.
* **Evaluación LLM:** RAGAS, recall\@k/precision\@k, exactitud factual, latencias p95, coste por consulta.

---

## 8) Alternativas y variantes

* **Fast-track 9 meses:** compacta M1–M4 en 3, y M5–M6 en 2; capstone de 4 meses. Requiere 12–14 h/semana.
* **Ruta “LLM-only” (si ya dominas ML clásico):** M1 (rápido) → M4 (LLM/RAG) → M5 (MLOps) → M6 (Capstone).
* **Ruta académica 18–24 meses:** más matemática, teoría de optimización, y proyectos de investigación aplicada (si apuntas a roles de Research/Applied Scientist).

---

## 9) Resumen práctico / Plan de acción inmediato

**Hoy (2–3 horas):**

1. Crea el monorepo `master-ia/` con la estructura propuesta y una **plantilla de README**.
2. Inicializa CI con lint + tests vacíos y Docker base.
3. Abre un tablero Kanban (GitHub Projects) con las primeras 8–10 tareas de M1.

**Semana 1:**

* Notebook “Regresión lineal desde cero” + tests de gradiente.
* Esqueleto de API (FastAPI) y script de entrenamiento scikit-learn para el dataset tabular.
* Primera versión del **dashboard de métricas** (aunque con datos simulados).

**Semana 2:**

* Termina el proyecto tabular end-to-end (API + README + curva ROC/F1).
* Publica repos/artefactos y una mini-entrada en tu blog/LinkedIn explicando hallazgos y límites.

**Salida esperada tras 30 días:**
1 proyecto clásico sólido, 1 API con CI, documentación reproducible, y tu ecosistema listo para los siguientes bloques.

---

La magia aquí es la disciplina + evaluación honesta. Este plan maximiza tus ventajas (backend, sistemas, Azure, Datadog) y te coloca justo donde el mercado está contratando: **construir, desplegar y operar sistemas de IA fiables y medibles**.
Cuando quieras, convierto esto en un tablero de tareas con issues y checklist de cada hito, o te genero los esqueletos de repos y CI para que empieces sin fricción.
