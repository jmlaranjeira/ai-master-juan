from __future__ import annotations

from dataclasses import dataclass

import faiss
from sentence_transformers import SentenceTransformer


@dataclass
class RAGIndex:
    index: faiss.IndexFlatIP
    embeddings: list[list[float]]
    texts: list[str]


def build_index(
    texts: list[str], model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
) -> RAGIndex:
    model = SentenceTransformer(model_name)
    emb = model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    idx = faiss.IndexFlatIP(emb.shape[1])
    idx.add(emb)
    return RAGIndex(index=idx, embeddings=emb, texts=texts)


def search(
    query: str,
    rag: RAGIndex,
    k: int = 5,
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
):
    model = SentenceTransformer(model_name)
    q = model.encode([query], normalize_embeddings=True)
    distances, indices = rag.index.search(q, k)
    return [
        (float(distances[0][i]), rag.texts[indices[0][i]])
        for i in range(min(k, len(rag.texts)))
    ]
