import chromadb
import sqlite3
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

def test_tables():
    db_path = "chroma_db/chroma.sqlite3"

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

# Inspect available tables
    cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""")

    tables = cursor.fetchall()

    print("Tables in ChromaDB:")
    for table in tables:
        print(table[0])

    connection.close()


def test_collection():

    client = chromadb.PersistentClient(path="./chroma_db")

    collections = client.list_collections()

    print("Collections found:", len(collections))

    for collection in collections:
        print("\nCollection:", collection.name)
        print("Record count:", collection.count())

# test_tables()

test_collection()