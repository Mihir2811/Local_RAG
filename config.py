from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Ollama models (must match `ollama list` exactly)
EMBEDDING_MODEL = "nomic-embed-text"
GENERATION_MODEL = "qwen3:0.6b"      # try "qwen3:1.7b" for better answers

# Storage
DOCUMENT_FOLDER = str(BASE_DIR / "documents")
VECTOR_FOLDER = str(BASE_DIR / "vector_db")
COLLECTION_NAME = "personal_documents"

# Chunking (measured in words)
CHUNK_SIZE = 350
CHUNK_OVERLAP = 60

# Retrieval
TOP_K = 4
MAX_DISTANCE = 0.65      # cosine distance; lower = stricter. Tune using printed distances.

# Generation
CONTEXT_SIZE = 4096
MAX_OUTPUT_TOKENS = 400

# How long Ollama keeps a model in RAM after use ("0" = unload immediately).
# Both models are small, so "5m" is fine on 8 GB. Use "0" if memory gets tight.
EMBED_KEEP_ALIVE = "5m"
GENERATION_KEEP_ALIVE = "5m"