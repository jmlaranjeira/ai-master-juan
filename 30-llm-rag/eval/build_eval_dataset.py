from __future__ import annotations

import json
from pathlib import Path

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
    records = [
        {"question": qa["q"], "answer": qa["a"], "contexts": contexts} for qa in QAS
    ]
    OUT.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved → {OUT}")
