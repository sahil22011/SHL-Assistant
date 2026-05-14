import sys
import os

sys.path.append(os.path.abspath("."))

from app.retriever import search_assessments


query = "Java developer with communication skills"

results = search_assessments(query)


for idx, item in enumerate(results, start=1):

    print(f"\nResult {idx}")
    print("Name:", item["name"])
    print("URL:", item["url"])