import html
import inspect
import os
import re

# Keep the project fully local: disable Gradio telemetry before importing it
os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

import chromadb
import gradio as gr
import ollama

from config import (
    EMBEDDING_MODEL,
    GENERATION_MODEL,
    VECTOR_FOLDER,
    COLLECTION_NAME,
    TOP_K,
    MAX_DISTANCE,
    CONTEXT_SIZE,
    MAX_OUTPUT_TOKENS,
    EMBED_KEEP_ALIVE,
    GENERATION_KEEP_ALIVE,
)

client = chromadb.PersistentClient(path=VECTOR_FOLDER)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"},
)


# ======================================================================
# RAG LOGIC
# ======================================================================

def describe_location(metadata):
    parts = []
    if metadata.get("page"):
        parts.append(f"page {metadata['page']}")
    if metadata.get("heading"):
        parts.append(f"section: {metadata['heading']}")
    return ", ".join(parts) or "whole document"


def retrieve(question):
    """Return relevant chunks as a list of dicts (filtered by MAX_DISTANCE)."""
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input="search_query: " + question,
        keep_alive=EMBED_KEEP_ALIVE,
    )

    results = collection.query(
        query_embeddings=response["embeddings"],
        n_results=min(TOP_K, collection.count()),
        include=["documents", "metadatas", "distances"],
    )

    hits = []
    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        if distance <= MAX_DISTANCE:
            hits.append({
                "text": document,
                "source": metadata["source"],
                "location": describe_location(metadata),
                "distance": distance,
            })

    return hits


def build_context(hits):
    return "\n\n".join(
        f"[{i}] Source: {h['source']} ({h['location']})\n{h['text']}"
        for i, h in enumerate(hits, start=1)
    )


def build_prompt(question, hits):
    return f"""Answer the user's question using ONLY the numbered document excerpts below.

Rules:
1. Do not invent facts.
2. If the excerpts do not contain the answer, say so.
3. Cite the excerpts you used like [1] or [2].
4. Keep the answer clear and simple.

DOCUMENT EXCERPTS:
{build_context(hits)}

USER QUESTION:
{question}
"""


def clean_answer(text):
    """Remove Qwen3 reasoning blocks, including unfinished ones while streaming."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "<think>" in text:
        text = text.split("<think>")[0]
    return text.strip()


def generate_stream(prompt):
    request = dict(
        model=GENERATION_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": 0.2,
            "num_ctx": CONTEXT_SIZE,
            "num_predict": MAX_OUTPUT_TOKENS,
        },
        keep_alive=GENERATION_KEEP_ALIVE,
        stream=True,
    )

    try:
        stream = ollama.chat(think=False, **request)
    except TypeError:
        # Older `ollama` Python package: run `pip install -U ollama`
        stream = ollama.chat(**request)

    for part in stream:
        yield part["message"]["content"]


# ======================================================================
# HTML HELPERS
# ======================================================================

PLACEHOLDER = "Your answer will appear here."


def render_answer(text):
    return text or PLACEHOLDER


def render_status(message):
    return (
        '<div class="govuk-status" role="status">'
        f"{html.escape(message)}</div>"
    )


def render_error(message, link=None):
    target = f'<a href="{link}">{html.escape(message)}</a>' if link else html.escape(message)
    return (
        '<div class="govuk-error-summary" role="alert">'
        '<h2 class="govuk-error-summary__title">There is a problem</h2>'
        f'<ul class="govuk-error-summary__list"><li>{target}</li></ul>'
        "</div>"
    )


def render_sources(hits):
    items = []
    for i, h in enumerate(hits, start=1):
        items.append(f"""
<div class="source-item">
  <h3 class="source-title">[{i}] {html.escape(h['source'])}</h3>
  <p class="source-meta">{html.escape(h['location'])}. Distance {h['distance']:.2f}</p>
  <details class="govuk-details">
    <summary><span>Show excerpt</span></summary>
    <div class="govuk-inset-text">{html.escape(h['text'])}</div>
  </details>
</div>""")

    return '<div class="sources"><h2>Sources</h2>' + "".join(items) + "</div>"


def index_summary():
    metadatas = collection.get(include=["metadatas"])["metadatas"]
    documents = {m["source"] for m in metadatas}
    return (
        '<p class="govuk-hint-text">'
        f"{len(metadatas)} sections from {len(documents)} documents are indexed. "
        f"Generation model: {html.escape(GENERATION_MODEL)}."
        "</p>"
    )


# ======================================================================
# GRADIO HANDLERS
# ======================================================================

def respond(question):
    """Generator returning (answer_markdown, sources_html, feedback_html)."""
    question = (question or "").strip()

    if not question:
        yield PLACEHOLDER, "", render_error("Enter a question", link="#question-box")
        return

    try:
        if collection.count() == 0:
            yield PLACEHOLDER, "", render_error(
                "No documents have been indexed yet. Run ingest.py first"
            )
            return

        yield PLACEHOLDER, "", render_status("Searching your documents...")
        hits = retrieve(question)

        if not hits:
            yield (
                render_answer("I could not find relevant information in your documents."),
                "",
                "",
            )
            return

        yield PLACEHOLDER, "", render_status("Generating answer...")

        text = ""
        for piece in generate_stream(build_prompt(question, hits)):
            text += piece
            visible = clean_answer(text)
            if visible:
                yield render_answer(visible), "", render_status("Generating answer...")

        final = clean_answer(text) or "The model did not return an answer. Try again."
        yield render_answer(final), render_sources(hits), ""

    except Exception as error:
        yield PLACEHOLDER, "", render_error(
            f"The request failed. Check that Ollama is running. Details: {error}"
        )


def clear_all():
    return "", PLACEHOLDER, "", ""

# ======================================================================
# GOV.UK STYLING (CSS ONLY)
# ======================================================================

CSS = """
:root {
  --govuk-text: #0b0c0c;
  --govuk-secondary: #505a5f;
  --govuk-border: #b1b4b6;
  --govuk-blue: #1d70b8;
  --govuk-dark-blue: #003078;
  --govuk-focus: #ffdd00;
  --govuk-green: #00703c;
  --govuk-green-dark: #005a30;
  --govuk-green-shadow: #002d18;
  --govuk-red: #d4351c;
  --govuk-light-grey: #f3f2f1;
}

/* ---------- Page ---------- */
html, body, .gradio-container {
  background: #ffffff !important;
  color: var(--govuk-text) !important;
  font-family: arial, sans-serif !important;
  font-size: 19px;
  line-height: 1.3158;
  -webkit-font-smoothing: antialiased;
}
.gradio-container {
  max-width: 960px !important;
  margin: 0 auto !important;
  padding: 0 15px 40px 15px !important;
}
.gradio-container * { font-family: arial, sans-serif !important; }
.gradio-container .plain {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  padding: 0 !important;
}
footer { display: none !important; }

/* ---------- Header ---------- */
.govuk-header {
  background: var(--govuk-text);
  border-bottom: 10px solid var(--govuk-blue);
  padding: 12px 15px;
  margin: 0 -15px;
}
.govuk-header__product {
  color: #ffffff;
  font-size: 24px;
  font-weight: 700;
  line-height: 1;
}

/* ---------- Phase banner ---------- */
.govuk-phase-banner {
  padding: 10px 0;
  border-bottom: 1px solid var(--govuk-border);
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 16px;
}
.govuk-tag {
  background: var(--govuk-blue);
  color: #ffffff;
  display: inline-block;
  padding: 2px 8px 1px;
  font-size: 16px;
  font-weight: 700;
  letter-spacing: 1px;
  text-transform: uppercase;
}

/* ---------- Typography ---------- */
.govuk-heading-xl {
  font-size: 36px;
  font-weight: 700;
  line-height: 1.1111;
  margin: 30px 0 20px 0;
}
.govuk-body {
  font-size: 19px;
  margin: 0 0 20px 0;
}
.govuk-hint-text {
  color: var(--govuk-secondary);
  font-size: 16px;
  margin: 0 0 25px 0;
}
.gradio-container a { color: var(--govuk-blue); text-decoration: underline; }
.gradio-container a:hover { color: var(--govuk-dark-blue); }
.gradio-container a:focus {
  background: var(--govuk-focus);
  color: var(--govuk-text);
  outline: 3px solid transparent;
  box-shadow: 0 -2px var(--govuk-focus), 0 4px var(--govuk-text);
  text-decoration: none;
}

/* ---------- Question field ---------- */
#question-box span[data-testid="block-info"] {
  color: var(--govuk-text) !important;
  background: transparent !important;
  font-size: 24px !important;
  font-weight: 700 !important;
  line-height: 1.25 !important;
  margin-bottom: 10px !important;
}
#question-box textarea {
  background: #ffffff !important;
  color: var(--govuk-text) !important;
  border: 2px solid var(--govuk-text) !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  font-size: 19px !important;
  padding: 5px !important;
}
#question-box textarea:focus {
  outline: 3px solid var(--govuk-focus) !important;
  outline-offset: 0 !important;
  box-shadow: inset 0 0 0 2px var(--govuk-text) !important;
}

/* ---------- Buttons ---------- */
#button-row { gap: 20px !important; margin: 25px 0 30px 0; }

.govuk-button {
  background: var(--govuk-green) !important;
  color: #ffffff !important;
  border: 2px solid transparent !important;
  border-radius: 0 !important;
  box-shadow: 0 2px 0 var(--govuk-green-shadow) !important;
  font-size: 19px !important;
  font-weight: 400 !important;
  line-height: 1 !important;
  padding: 8px 10px 7px !important;
  min-height: 40px !important;
  cursor: pointer;
}
.govuk-button:hover { background: var(--govuk-green-dark) !important; }
.govuk-button:focus,
.govuk-button:focus-visible {
  background: var(--govuk-focus) !important;
  color: var(--govuk-text) !important;
  border-color: var(--govuk-focus) !important;
  outline: 3px solid transparent !important;
  box-shadow: 0 2px 0 var(--govuk-text) !important;
}
.govuk-button:active { box-shadow: none !important; transform: translateY(2px); }

.govuk-button.govuk-button--secondary {
  background: var(--govuk-light-grey) !important;
  color: var(--govuk-text) !important;
  box-shadow: 0 2px 0 #929191 !important;
}
.govuk-button.govuk-button--secondary:hover { background: #dbdad9 !important; }
.govuk-button.govuk-button--secondary:focus,
.govuk-button.govuk-button--secondary:focus-visible {
  background: var(--govuk-focus) !important;
  box-shadow: 0 2px 0 var(--govuk-text) !important;
}

/* ---------- Status and error summary ---------- */
.govuk-status {
  border-left: 10px solid var(--govuk-blue);
  padding: 15px 20px;
  margin: 0 0 30px 0;
  font-size: 19px;
}
.govuk-error-summary {
  border: 5px solid var(--govuk-red);
  padding: 20px;
  margin: 0 0 30px 0;
}
.govuk-error-summary:focus { outline: 3px solid var(--govuk-focus); }
.govuk-error-summary__title {
  font-size: 24px;
  font-weight: 700;
  margin: 0 0 15px 0;
}
.govuk-error-summary__list { margin: 0; padding: 0; list-style: none; font-weight: 700; }
.govuk-error-summary__list a { color: var(--govuk-red) !important; }

/* ---------- Answer ---------- */
.answer-heading {
  font-size: 29px;
  font-weight: 700;
  line-height: 1.1;
  margin: 0 0 15px 0;
}

#answer-box {
  background: #ffffff !important;
  border: 2px solid var(--govuk-text) !important;
  border-left: 10px solid var(--govuk-blue) !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  padding: 20px !important;
  gap: 0 !important;
  min-height: 160px;
  max-height: 520px;
  overflow-y: auto;
  margin-bottom: 30px;
}

#answer-panel,
#answer-panel .prose,
#answer-panel .md {
  color: var(--govuk-text) !important;
  font-size: 19px !important;
  line-height: 1.3158 !important;
}
#answer-panel p,
#answer-panel li { margin: 0 0 15px 0; }
#answer-panel > *:last-child,
#answer-panel .prose > *:last-child { margin-bottom: 0 !important; }
#answer-panel code {
  background: var(--govuk-light-grey) !important;
  border-radius: 0 !important;
  padding: 1px 4px;
}

/* ---------- Sources ---------- */
.sources {
  margin-top: 30px;
  border-top: 1px solid var(--govuk-border);
  padding-top: 20px;
}
.sources h2 { font-size: 29px; font-weight: 700; margin: 0 0 20px 0; }
.source-item {
  border-bottom: 1px solid var(--govuk-border);
  padding-bottom: 15px;
  margin-bottom: 15px;
}
.source-title { font-size: 19px; font-weight: 700; margin: 0 0 5px 0; }
.source-meta { color: var(--govuk-secondary); font-size: 16px; margin: 0 0 10px 0; }

.govuk-details summary {
  color: var(--govuk-blue);
  cursor: pointer;
  text-decoration: underline;
  font-size: 19px;
}
.govuk-details summary:hover { color: var(--govuk-dark-blue); }
.govuk-details summary:focus {
  background: var(--govuk-focus);
  color: var(--govuk-text);
  outline: 3px solid transparent;
  box-shadow: 0 -2px var(--govuk-focus), 0 4px var(--govuk-text);
  text-decoration: none;
}
.govuk-inset-text {
  border-left: 10px solid var(--govuk-border);
  padding: 15px;
  margin: 15px 0;
  font-size: 16px;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

/* ---------- Footer note ---------- */
.govuk-footer-note {
  border-top: 1px solid var(--govuk-border);
  margin-top: 40px;
  padding-top: 20px;
  color: var(--govuk-secondary);
  font-size: 16px;
}

@media (max-width: 640px) {
  html, body, .gradio-container { font-size: 16px; }
  .govuk-heading-xl { font-size: 32px; }
  #button-row { flex-direction: column !important; }
}
"""

HEADER_HTML = """
<header class="govuk-header" role="banner">
  <span class="govuk-header__product">Document assistant</span>
</header>
<div class="govuk-phase-banner">
  <strong class="govuk-tag">Local</strong>
  <span>This service runs entirely on this computer. Your documents are not sent anywhere.</span>
</div>
<h1 class="govuk-heading-xl">Ask questions about your documents</h1>
<p class="govuk-body">
  Answers are generated from the Markdown, PDF, TXT and DOCX files you have indexed.
  Each answer lists the sources it used.
</p>
"""

FOOTER_HTML = """
<div class="govuk-footer-note">
  Answers are produced by a small local language model and may contain errors.
  Check the cited sources before relying on an answer.
</div>
"""


# ======================================================================
# USER INTERFACE
# ======================================================================

# Gradio 6 moved `css` and `theme` from gr.Blocks() to launch().
# Detect which one this installed version expects.
theme = gr.themes.Base(font=["Arial", "sans-serif"], font_mono=["Consolas", "monospace"])

blocks_kwargs, launch_kwargs = {}, {}
target = launch_kwargs if "css" in inspect.signature(gr.Blocks.launch).parameters else blocks_kwargs
target["css"] = CSS
target["theme"] = theme

with gr.Blocks(title="Document assistant", **blocks_kwargs) as demo:

    gr.HTML(HEADER_HTML, elem_classes=["plain"])
    index_status = gr.HTML(elem_classes=["plain"])

    question = gr.Textbox(
        label="Ask a question about your documents",
        info="For example: Explain how a HashMap works.",
        lines=3,
        max_lines=8,
        elem_id="question-box",
        elem_classes=["plain"],
    )

    with gr.Row(elem_id="button-row"):
        ask_button = gr.Button(
            "Ask question",
            variant="primary",
            scale=0,
            min_width=180,
            elem_classes=["govuk-button"],
        )
        clear_button = gr.Button(
            "Clear",
            variant="secondary",
            scale=0,
            min_width=120,
            elem_classes=["govuk-button", "govuk-button--secondary"],
        )

    feedback = gr.HTML(elem_id="feedback", elem_classes=["plain"])

    gr.HTML('<h2 class="answer-heading">Answer</h2>', elem_classes=["plain"])
    with gr.Column(elem_id="answer-box"):
        answer = gr.Markdown(
            value=PLACEHOLDER,
            elem_id="answer-panel",
            elem_classes=["plain"],
        )

    sources = gr.HTML(elem_id="sources-panel", elem_classes=["plain"])

    gr.HTML(FOOTER_HTML, elem_classes=["plain"])

    outputs = [answer, sources, feedback]

    ask_button.click(respond, question, outputs, show_progress="hidden")
    question.submit(respond, question, outputs, show_progress="hidden")
    clear_button.click(clear_all, None, [question, answer, sources, feedback])
    demo.load(index_summary, None, index_status)


if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", inbrowser=True, **launch_kwargs)