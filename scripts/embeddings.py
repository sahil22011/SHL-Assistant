import json
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer

MODEL_NAME = "paraphrase-MiniLM-L3-v2"

CATALOG_PATH = "data/catalog.json"
INDEX_PATH = "data/shl_index.faiss"


def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def create_embeddings():

    print("Loading catalog...")

    catalog = load_catalog()

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    texts = []

    filtered_catalog = []

    for item in catalog:

        name = item.get("name", "").strip()

        if len(name) < 3:
            continue

        if name.isdigit():
            continue

        description = item.get("description", "")

        combined_text = f"{name}. {description}"

        texts.append(combined_text)

        filtered_catalog.append(item)

    print(f"Creating embeddings for {len(texts)} assessments...")

    embeddings = model.encode(texts)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    faiss.write_index(index, INDEX_PATH)

    with open("data/filtered_catalog.json", "w", encoding="utf-8") as f:
        json.dump(filtered_catalog, f, indent=2)

    print("FAISS index saved.")
    print("Filtered catalog saved.")


if __name__ == "__main__":
    create_embeddings()