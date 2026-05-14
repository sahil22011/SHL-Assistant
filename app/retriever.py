import json
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer


MODEL_NAME = "paraphrase-MiniLM-L3-v2"

INDEX_PATH = "data/shl_index.faiss"
CATALOG_PATH = "data/filtered_catalog.json"


model = SentenceTransformer(MODEL_NAME)

index = faiss.read_index(INDEX_PATH)

with open(CATALOG_PATH, "r", encoding="utf-8") as f:
    catalog = json.load(f)


def search_assessments(query, top_k=5):

    query_embedding = model.encode([query])

    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:

        if idx < len(catalog):

            item = catalog[idx]

            results.append({
                "name": item.get("name"),
                "url": item.get("url"),
                "description": item.get("description"),
                "test_type": item.get("test_type")
            })

    return results