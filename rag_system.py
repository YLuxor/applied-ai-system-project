import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)

KNOWLEDGE_FILE = Path("data/petcare_knowledge.txt")


def load_knowledge():
    if not KNOWLEDGE_FILE.exists():
        logging.warning("Knowledge file not found: %s", KNOWLEDGE_FILE)
        return []

    text = KNOWLEDGE_FILE.read_text(encoding="utf-8")
    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    logging.info("Loaded %s knowledge chunks.", len(chunks))
    return chunks


def retrieve_context(query, top_k=2):
    logging.info("RAG query: %s", query)

    chunks = load_knowledge()

    if not chunks:
        logging.warning("No knowledge chunks available. Returning empty context.")
        return []

    if not query or not query.strip():
        logging.warning("Empty query received. Returning empty context.")
        return []

    query_words = set(query.lower().split())

    scored = []
    for chunk in chunks:
        words = set(chunk.lower().split())
        score = len(query_words.intersection(words))
        scored.append((score, chunk))

    scored.sort(reverse=True)

    results = [chunk for score, chunk in scored[:top_k] if score > 0]

    logging.info("Retrieved %s matching chunks.", len(results))
    logging.info("Retrieved context: %s", results)

    if not results:
        logging.warning("No relevant RAG context found for query: %s", query)

    return results