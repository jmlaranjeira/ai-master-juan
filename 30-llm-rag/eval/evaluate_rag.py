from __future__ import annotations

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    answer_relevancy,
    context_precision,
    context_recall,
    faithfulness,
)


def eval_rag(records: list[dict]):
    ds = Dataset.from_list(records)
    result = evaluate(
        ds,
        metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
    )
    return result


if __name__ == "__main__":
    recs = [
        {
            "question": "¿Horario de la tienda?",
            "answer": "Abrimos de 10 a 20h.",
            "contexts": ["Horario: 10-20h de lunes a sábado."],
        }
    ]
    print(eval_rag(recs))
