"""Semantic index of all YC companies (local embeddings, no API key).

Builds once and caches in ~/.cache/yc-batch-analyst/:
    emb_<model>.npy    one normalized vector per company
    emb_<model>.json   company ids in the same order + data fingerprint

Usage as a module:
    from yc_index import load_index, embed_query
    ids, vecs = load_index(companies)        # rebuilds automatically when the data changes
    q = embed_query("help kids learn to read")
    scores = vecs @ q                         # cosine similarity

CLI:  python yc_index.py   (builds/refreshes the index and prints its size)
Needs: pip install fastembed numpy
"""
import hashlib
import json
import os

import numpy as np

MODEL = "BAAI/bge-small-en-v1.5"
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "yc-batch-analyst")
_model = None


def _get_model():
    global _model
    if _model is None:
        from fastembed import TextEmbedding
        _model = TextEmbedding(MODEL, cache_dir=os.path.join(CACHE, "models"))
    return _model


def company_text(c):
    # Name is left out on purpose: it adds noise, not meaning.
    return " ".join(filter(None, [c.get("one_liner"), (c.get("long_description") or "")[:700],
                                  "Tags: " + ", ".join(c.get("tags") or []), c.get("subindustry")]))


def _norm(m):
    m = np.asarray(m, dtype=np.float32)
    return m / np.clip(np.linalg.norm(m, axis=-1, keepdims=True), 1e-9, None)


def load_index(companies):
    os.makedirs(CACHE, exist_ok=True)
    tag = MODEL.split("/")[-1]
    vec_path, meta_path = os.path.join(CACHE, f"emb_{tag}.npy"), os.path.join(CACHE, f"emb_{tag}.json")
    texts = [company_text(c) for c in companies]
    ids = [c["id"] for c in companies]
    fp = hashlib.sha1("\n".join(f"{i}|{t}" for i, t in zip(ids, texts)).encode("utf-8")).hexdigest()

    old_vecs, old_map = None, {}
    if os.path.exists(vec_path) and os.path.exists(meta_path):
        meta = json.load(open(meta_path, encoding="utf-8"))
        if meta.get("fingerprint") == fp:
            return ids, np.load(vec_path)
        old_vecs = np.load(vec_path)
        old_map = {(i, h): k for k, (i, h) in enumerate(zip(meta["ids"], meta["hashes"]))}

    # Re-embed only companies that are new or whose text changed.
    hashes = [hashlib.sha1(t.encode("utf-8")).hexdigest()[:16] for t in texts]
    vecs = np.zeros((len(ids), 384), dtype=np.float32)
    todo = []
    for k, (i, h) in enumerate(zip(ids, hashes)):
        if (i, h) in old_map:
            vecs[k] = old_vecs[old_map[(i, h)]]
        else:
            todo.append(k)
    if todo:
        print(f"Embedding {len(todo)} companies (first run takes a few minutes)...", flush=True)
        new = list(_get_model().embed([texts[k] for k in todo], batch_size=64))
        vecs[todo] = _norm(new)
    np.save(vec_path, vecs)
    json.dump({"model": MODEL, "fingerprint": fp, "ids": ids, "hashes": hashes}, open(meta_path, "w", encoding="utf-8"))
    return ids, vecs


def embed_query(text):
    return _norm(list(_get_model().embed([QUERY_PREFIX + text]))[0])


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    from yc_evidence import load
    cos = load()
    ids, vecs = load_index(cos)
    print(f"Index ready: {len(ids)} companies x {vecs.shape[1]} dims")
