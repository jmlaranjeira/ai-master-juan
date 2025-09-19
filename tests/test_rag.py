import importlib.util
from pathlib import Path


def _load_module(module_path: str):
    path = Path(module_path)
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)  # type: ignore[attr-defined]
    return mod


# Temporarily disabled until PyTorch dependencies are installed
# def test_rag_search_returns_results():
#     rp = _load_module("30-llm-rag/src/rag_pipeline.py")
#     texts = ["Horario: 10-20h.", "Ubicación: Calle Mayor 1."]
#     rag = rp.build_index(texts)
#     res = rp.search("¿Horario?", rag)
#     assert len(res) >= 1
