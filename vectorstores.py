# ==========
# VECTOR STORES (one per entity type)
# ==========

embeddings = OpenAIEmbeddings()  # uses OPENAI_API_KEY from env

customer_vs = PGVector(
    embeddings=embeddings,
    collection_name="customer_profiles",
    connection=DB_URL,
)

film_vs = PGVector(
    embeddings=embeddings,
    collection_name="film_profiles",
    connection=DB_URL,
)

actor_vs = PGVector(
    embeddings=embeddings,
    collection_name="actor_profiles",
    connection=DB_URL,
)
