
# MAIN

import configs
import helpers
import vectorstores
import dataingestion
import retrievrs
if __name__ == "__main__":
    print("Starting ingestion for customers, films, and actors...")

    ingest_customers()
    ingest_films()
    ingest_actors()

    print("Ingestion completed.")

    q = "Tell me about sci-fi films and customers who rent them often"

    docs = unified_retrieve(q, k_each=3)
    for d in docs:
        print(d.metadata["source_collection"], d.metadata, "->", d.page_content[:120], "...\n")


