# Complete project explanation

## 1. What the project is

A **local, private question-answering system for your own documents**, built with Retrieval-Augmented Generation (RAG). You put Markdown, PDF, TXT and DOCX files in a folder, index them once, then ask questions in a browser page. Answers come from your documents and cite their sources.

Nothing leaves your computer. Ollama runs the models, ChromaDB stores the data on disk, and Gradio serves the page on `127.0.0.1` only.

| Layer | Technology | Job |
|---|---|---|
| Model runtime | Ollama | Runs both models locally |
| Embedding model | `nomic-embed-text` | Turns text into vectors |
| Generation model | `qwen3:0.6b` | Writes the answer |
| Vector database | ChromaDB | Stores and searches vectors |
| Extraction | pypdf, python-docx, plain file reads | Gets text out of files |
| Interface | Gradio plus GOV.UK-style CSS | Browser front end |

## 2. Folder structure

```
Comp 6481/
  venv/              Python virtual environment
  documents/         Your original files (the source of truth)
  vector_db/         ChromaDB's persistent index (created automatically)
  config.py          All settings in one place
  ingest.py          Reads documents and builds the index
  chat.py            Retrieval, generation and the Gradio interface
  requirements.txt   ollama, chromadb, pypdf, python-docx, gradio
```

`documents/` holds your **information**. `vector_db/` holds a **searchable index** of it. You can delete `vector_db/` at any time and rebuild it with `python ingest.py`. Deleting `documents/` loses your data.

## 3. The core idea

A small model can't read your whole library for every question, and it doesn't know your notes. RAG fixes this in two phases.

**Phase 1: indexing (`ingest.py`, run when documents change)**

```
File -> extract text -> split into chunks -> embed each chunk -> store in ChromaDB
```

**Phase 2: answering (`chat.py`, run for every question)**

```
Question -> embed -> find nearest chunks -> filter by relevance
         -> build prompt with those chunks -> Qwen3 writes answer -> show answer + sources
```

The embedding model never writes answers. The generation model never searches. ChromaDB does neither. Each does one job.

An embedding is a list of numbers representing the meaning of a text. Texts with similar meaning get vectors that point in similar directions, so "How does a HashMap store data?" lands near a chunk about key-value pairs and buckets even if they share few words.

## 4. `config.py`: the control panel

| Setting | Meaning |
|---|---|
| `BASE_DIR` | The project folder, so paths work from any launch location |
| `EMBEDDING_MODEL`, `GENERATION_MODEL` | Ollama model tags (must match `ollama list`) |
| `DOCUMENT_FOLDER`, `VECTOR_FOLDER`, `COLLECTION_NAME` | Where files and the index live |
| `CHUNK_SIZE`, `CHUNK_OVERLAP` | 350 words per chunk, 60 shared with the next chunk |
| `TOP_K` | Retrieve at most 4 chunks |
| `MAX_DISTANCE` | Relevance cut-off (cosine distance, lower means more similar) |
| `CONTEXT_SIZE`, `MAX_OUTPUT_TOKENS` | Passed to Ollama as `num_ctx` and `num_predict` |
| `EMBED_KEEP_ALIVE`, `GENERATION_KEEP_ALIVE` | How long a model stays in RAM after use |

## 5. `ingest.py`: building the index

1. **Find files.** It scans `documents/` and its subfolders for `.pdf`, `.txt`, `.md`, `.markdown` and `.docx`, and skips Word's `~$` lock files.
2. **Clean up deleted files.** Any source in the index that no longer exists on disk has its chunks removed.
3. **Fingerprint each file.** A SHA-256 hash covers the file's bytes plus the embedding model, chunk size, overlap and `INDEX_VERSION`. If the stored fingerprint matches, the file is skipped. Editing a file, changing `CHUNK_SIZE`, or switching the embedding model triggers a re-index automatically.
4. **Extract text.**
   - PDF: page by page, so page numbers are kept.
   - DOCX: paragraphs joined together.
   - TXT: the whole file.
   - Markdown: split by headings into sections, with a breadcrumb such as `Chapter 2 > HashMap`. Lines starting with `#` inside code fences are not treated as headings.
5. **Chunk.** Each section or page is split into overlapping 350-word windows. The overlap stops a sentence at a boundary from losing its context.
6. **Prepend the heading.** For Markdown, the heading path is added to the front of each chunk so it helps retrieval and shows in citations.
7. **Create IDs.** Each ID is a SHA-256 of source, page, chunk number and content. The chunk number prevents duplicate-ID errors when two chunks have identical text.
8. **Embed in batches of 16.** The text is prefixed with `search_document: ` at embedding time only (Nomic performs better with task prefixes), so the stored text stays clean.
9. **Store.** ChromaDB receives the ID, text, embedding and metadata.
10. **Handle failure.** If a file fails midway, its partial chunks are deleted so it is never marked as up to date. It is retried next run.

Each stored chunk looks like this:

| Part | Example |
|---|---|
| ID | `a3f9...` (SHA-256) |
| Document | `Chapter 2 > HashMap\nHashMap stores information using...` |
| Embedding | 768 numbers from Nomic |
| Metadata | `source: chapter02.md`, `page: 0`, `chunk: 2`, `heading: "Chapter 2 > HashMap"`, `fingerprint: ...` |

Markdown and DOCX files use `page: 0` because they have no reliable page numbers.

## 6. `chat.py`: answering and the interface

### Retrieval logic

- **`retrieve(question)`** embeds the question with the `search_query: ` prefix, asks ChromaDB for the `TOP_K` nearest chunks, and **drops any with distance above `MAX_DISTANCE`**. If nothing passes, the model is never called and the app says it found nothing relevant. This prevents confident answers built from irrelevant text.
- **`describe_location()`** turns metadata into readable text, such as `page 4` or `section: Chapter 2 > HashMap`.
- **`build_context()`** numbers the surviving chunks as `[1]`, `[2]`, and so on, each with its source.
- **`build_prompt()`** wraps the excerpts and question in rules: use only the excerpts, don't invent facts, say so if the answer isn't there, and cite `[1]` or `[2]`.
- **`generate_stream()`** calls `ollama.chat` with temperature 0.2 (focused, low creativity), your `num_ctx` and `num_predict`, and `think=False` to suppress Qwen3's reasoning mode. If your `ollama` package is too old to accept `think`, it falls back automatically.
- **`clean_answer()`** strips any `<think>...</think>` block, including a half-finished one while streaming.

### The Gradio interface

`respond(question)` is a generator, so the page updates as work progresses:

1. Empty question: a GOV.UK-style "There is a problem" summary.
2. Empty index: an error telling you to run `ingest.py`.
3. "Searching your documents..." status, then retrieval.
4. "Generating answer..." status, with text streaming into the answer box.
5. Final answer, plus a **Sources** panel. Each source shows file, location, distance, and a "Show excerpt" disclosure with the exact text the model saw.
6. Any exception (typically Ollama not running) becomes an error summary instead of a traceback.

The page has a black header with a blue rule, a phase banner stating the service is local, a question field with a thick black border and yellow focus state, a green **Ask question** button, a grey **Clear** button, and the bordered answer box with a blue left edge. Only the visual style of the GOV.UK Design System is reproduced (using Arial, with no crest or logo).

## 7. How to run

```powershell
.\venv\Scripts\activate
ollama list                  # confirm both model tags exist
python ingest.py             # build or update the index
python chat.py               # opens http://127.0.0.1:7860
```

If Ollama isn't already running, start it with `ollama serve`. Run `ingest.py` again whenever you add, edit or delete documents. Unchanged files are skipped, so repeat runs are fast.

## 8. Which setting to change for which problem

| Symptom | Adjust |
|---|---|
| Good questions return "nothing relevant" | Raise `MAX_DISTANCE` |
| Irrelevant questions still get answers | Lower `MAX_DISTANCE` |
| Answers ignore the context or skip citations | Use `qwen3:1.7b` (a larger model follows instructions better) |
| Answers cut off mid-sentence | Raise `MAX_OUTPUT_TOKENS`, or reduce `CHUNK_SIZE` to about 250 |
| Memory pressure on 8 GB | Set `*_KEEP_ALIVE = "0"`, or use the smaller model |
| Answers miss information you know exists | Raise `TOP_K` (and watch `CONTEXT_SIZE`) |
| Changed extraction logic | Bump `INDEX_VERSION` in `ingest.py` |

The distances printed in the Sources panel are your calibration tool. Ask several questions your notes can answer and several they can't, then set `MAX_DISTANCE` between the two groups.

## 9. Limitations

- **No conversation memory.** Each question is independent, so "explain that more simply" won't work.
- **No OCR.** Scanned PDFs have no extractable text and are reported as "No extractable text found."
- **Word-based chunking** collapses whitespace, so code indentation inside Markdown is lost in stored chunks. DOCX tables are not extracted either, since only paragraphs are read.
- **Small-model quality.** `qwen3:0.6b` is fast but can misread context or cite inaccurately. The excerpt disclosures exist so you can verify.
- **Vector search only.** Exact terms such as error codes or names can rank poorly. Hybrid keyword search would help.
- **Untested here.** I have not run this code in your environment, so expect minor first-run adjustments, mostly to CSS selectors, because Gradio's internal class names vary between versions.
- **OneDrive.** The project sits inside a synced folder. Syncing `venv/` and `vector_db/` (which contains SQLite files) can cause locking errors, so move the project or exclude those two folders.

## 10. Sensible next steps

1. Conversation memory by rewriting follow-up questions into standalone ones.
2. A line-aware chunker that respects paragraphs and code blocks.
3. Reranking or hybrid keyword search for better retrieval.
4. A "re-index" button in the interface.
5. OCR for scanned PDFs.