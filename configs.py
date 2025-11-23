import os
import psycopg2
from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector


# ==========
# CONFIG
# ==========

# DATABASE_URL: e.g. postgresql://user:pass@host:5432/dbname
DB_URL = os.getenv("PG_CONNECTION_STRING")
if not DB_URL:
    raise ValueError("DATABASE_URL env var is not set")


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY env var is not set")


# ==========
# DB CONNECTION (for reading views)
# ==========

conn = psycopg2.connect(DB_URL)
conn.autocommit = True  # simple mode
cur = conn.cursor()









