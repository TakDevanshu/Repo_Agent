import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
import shutil

REPO_DIR = "C:/React/repo-doc-agent/code"
CHROMA_PATH = "./chroma_store"

chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = chroma_client.get_or_create_collection(
    name="repo_data",
    metadata={"hnsw:space": "cosine"}
)

embedder = SentenceTransformer("intfloat/e5-small-v2")

def embed_text(text):
    return embedder.encode(f"passage: {text}", normalize_embeddings=True).tolist()

def embed_query(text):
    return embedder.encode(f"query: {text}", normalize_embeddings=True).tolist()


def reset_db():
    global chroma_client, collection
    print("Resetting ChromaDB...")

    shutil.rmtree(CHROMA_PATH, ignore_errors=True)

    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = chroma_client.get_or_create_collection(
        name="repo_data",
        metadata={"hnsw:space": "cosine"}
    )


def ingest_files():
    reset_db()

    file_patterns = ["*.txt", "*.md", "*.py", "*.js", "*.html", "*.css", "*.json"]
    files = []

    for p in file_patterns:
        files.extend(Path(REPO_DIR).rglob(p))

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    for file in files:
        text = file.read_text(encoding="utf-8", errors="ignore")

        chunks = splitter.split_text(text)
        embeddings = [embed_text(c) for c in chunks]
        ids = [f"{file.relative_to(REPO_DIR)}-{i}" for i in range(len(chunks))]

        collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings
        )

        print(f"Indexed {len(chunks)} chunks from {file}")

    print("Ingestion complete!")


# ====== SEARCH ======
def search_context(query, top_k=3):
    query_emb = embed_query(query)

    results = collection.query(
        query_embeddings=[query_emb],
        n_results=top_k
    )

    docs = results.get("documents", [[]])[0]
    return "\n\n".join(docs)
