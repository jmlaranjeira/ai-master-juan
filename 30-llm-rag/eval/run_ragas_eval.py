from __future__ import annotations

import json
from pathlib import Path

from evaluate_rag import eval_rag

if __name__ == "__main__":
    fp = Path("30-llm-rag/eval/eval_records.json")
    records = json.loads(fp.read_text(encoding="utf-8"))
    res = eval_rag(records)
    print(res)
