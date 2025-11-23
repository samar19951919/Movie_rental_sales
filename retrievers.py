#here defining all the individual retrievrs

# ----- Individual retrievers -----

customer_retriever = customer_vs.as_retriever(
    search_kwargs={
        "k": 5,          # top 5 docs
        # "filter": {...}  # optional metadata filter
    }
)

film_retriever = film_vs.as_retriever(
    search_kwargs={
        "k": 5,
    }
)

actor_retriever = actor_vs.as_retriever(
    search_kwargs={
        "k": 5,
    }
)


#Now the unified search for the retrievers

def unified_retrieve(query: str, k_each: int = 3):
    customer_docs = customer_retriever.get_relevant_documents(query)
    film_docs = film_retriever.get_relevant_documents(query)
    actor_docs = actor_retriever.get_relevant_documents(query)

    # Tag where they came from
    for d in customer_docs:
        d.metadata["source_collection"] = "customer_profiles"
    for d in film_docs:
        d.metadata["source_collection"] = "film_profiles"
    for d in actor_docs:
        d.metadata["source_collection"] = "actor_profiles"

    # Simple concat; you can later re-rank if you want
    all_docs = customer_docs + film_docs + actor_docs
    return all_docs

