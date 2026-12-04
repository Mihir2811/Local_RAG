import hashlib
import re
from pathlib import Path

import chromadb
import ollama

from pypdf import PdfReader
from docx import Document

from config import (
    EMBEDDING_MODEL,
    DOCUMENT_FOLDER,
    VECTOR_FOLDER,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBED_KEEP_ALIVE,
)

# Bump this when you change extraction/chunking logic to force a full re-index.
INDEX_VERSION = 2

SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md", ".markdown", ".docx"}

client = chromadb.PersistentClient(path=VECTOR_FOLDER)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"},
)


def split_markdown(text):
    """Split Markdown into [(heading_path, section_text)]."""
    sections = []
    stack = []        # [(level, title)]
    buffer = []
    in_code = False

    def flush():
        body = "\n".join(buffer).strip()
        if body:
            path = " > ".join(title for _, title in stack)
            sections.append((path, body))
        buffer.clear()

    for line in text.splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_code = not in_code

        match = None if in_code else re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)

        if match:
            flush()
            level = len(match.group(1))
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, match.group(2).strip()))
        else:
            buffer.append(line)

    flush()
    return sections


def extract_text(file_path):
    """Return a list of (text, page_number, heading)."""
    extension = file_path.suffix.lower()
    pages = []

    if extension == ".pdf":
        reader = PdfReader(str(file_path))
        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append((text, page_number, ""))

    elif extension in {".txt", ".md", ".markdown"}:
        text = file_path.read_text(encoding="utf-8", errors="replace")

        if extension == ".txt":
            if text.strip():
                pages.append((text, 0, ""))
        else:
            for heading, section in split_markdown(text):
                pages.append((section, 0, heading))

    elif extension == ".docx":
        document = Document(str(file_path))
        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )
        if text.strip():
            pages.append((text, 0, ""))

    return pages


def split_text(text):
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + CHUNK_SIZE
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end >= len(words):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def compute_fingerprint(file_path):
    """Changes if the file OR the indexing settings change."""
    digest = hashlib.sha256()
    digest.update(file_path.read_bytes())
    digest.update(
        f"|{EMBEDDING_MODEL}|{CHUNK_SIZE}|{CHUNK_OVERLAP}|{INDEX_VERSION}".encode()
    )
    return digest.hexdigest()


def get_file_chunks(file_path, source, fingerprint):
    documents, metadatas, ids = [], [], []
    chunk_number = 0

    for text, page_number, heading in extract_text(file_path):
        for chunk in split_text(text):

            # Heading is part of the chunk, so it also helps retrieval
            content = f"{heading}\n{chunk}" if heading else chunk

            chunk_id = hashlib.sha256(
                f"{source}|{page_number}|{chunk_number}|{content}".encode("utf-8")
            ).hexdigest()

            documents.append(content)
            ids.append(chunk_id)
            metadatas.append({
                "source": source,
                "page": page_number,
                "chunk": chunk_number,
                "heading": heading,
                "fingerprint": fingerprint,
            })

            chunk_number += 1

    return documents, metadatas, ids


def embed_documents(texts):
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=["search_document: " + t for t in texts],
        keep_alive=EMBED_KEEP_ALIVE,
    )
    return response["embeddings"]


def process_documents():
    folder = Path(DOCUMENT_FOLDER)
    folder.mkdir(exist_ok=True)

    files = {
        str(f.relative_to(folder)): f
        for f in folder.rglob("*")
        if f.is_file()
        and f.suffix.lower() in SUPPORTED_EXTENSIONS
        and not f.name.startswith("~$")      # Word temp/lock files
    }

    # Remove chunks belonging to files that no longer exist
    indexed_sources = {
        m["source"] for m in collection.get(include=["metadatas"])["metadatas"]
    }
    for gone in indexed_sources - files.keys():
        collection.delete(where={"source": gone})
        print(f"Removed deleted file from index: {gone}")

    for source, file_path in files.items():
        print(f"\nProcessing: {source}")

        try:
            fingerprint = compute_fingerprint(file_path)

            existing = collection.get(
                where={"source": source}, limit=1, include=["metadatas"]
            )
            if (
                existing["metadatas"]
                and existing["metadatas"][0].get("fingerprint") == fingerprint
            ):
                print("Unchanged - skipped.")
                continue

            documents, metadatas, ids = get_file_chunks(
                file_path, source, fingerprint
            )

            # Always clear old chunks, even if the file is now empty
            collection.delete(where={"source": source})

            if not documents:
                print("No extractable text found.")
                continue

            batch_size = 16
            for start in range(0, len(documents), batch_size):
                batch_docs = documents[start:start + batch_size]

                collection.add(
                    ids=ids[start:start + batch_size],
                    documents=batch_docs,
                    metadatas=metadatas[start:start + batch_size],
                    embeddings=embed_documents(batch_docs),
                )

            print(f"Stored {len(documents)} chunks.")

        except Exception as error:
            # Don't leave partial data marked as "up to date"
            collection.delete(where={"source": source})
            print(f"Failed ({error}). Will retry on next run.")

    print("\nDocument indexing completed!")
    print("Total stored chunks:", collection.count())


if __name__ == "__main__":
    process_documents()