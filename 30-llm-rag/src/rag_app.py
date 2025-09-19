from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from transformers import pipeline

from .rag_pipeline import RAGIndex, build_index, search

DOCS_DIR = Path("30-llm-rag/corpus")
DOCS_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class LLMConfig:
    task: str = "text-generation"  # placeholder básico
    model: str = "gpt2"  # sustituir por proveedor/endpoint productivo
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
    context_text = "\n\n".join([c for _, c in ctx])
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
    if not docs:
        # Crear un doc de muestra
        sample = DOCS_DIR / "demo.txt"
        sample.write_text("Horario: 10-20h de lunes a sábado.", encoding="utf-8")
        docs = load_docs()
    rag = build_index(docs)
    print(answer("¿Cuál es el horario?", rag))
