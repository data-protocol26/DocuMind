import chromadb
import sqlite3

chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(name="documind_chunks", embedding_function=None)


def db():
    connection = sqlite3.connect("documind.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_table():
    connection = db()
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            file_path TEXT NOT NULL,
            page_count INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id),
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            pages TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) 
        """
    )
    connection.commit()
    connection.close()