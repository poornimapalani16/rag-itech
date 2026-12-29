"""Compares chunk size / overlap settings by retrieval hit rate."""
from pathlib import Path
from langchain_community.vectorstores import FAISS
from evaluate import TESTS
from rag import get_embeddings, load_documents, split_documents


def main():
    emb, docs = get_embeddings(), load_documents()
    rows = ["| Chunk size | Overlap | Chunks | Hit@1 | Answer text in top 1 |", "|---|---|---|---|---|"]
    answerable = [t for t in TESTS if t[1]]
    for size, overlap in [(100, 0), (200, 40), (500, 80), (1000, 150)]:
        chunks = split_documents(docs, size, overlap)
        store = FAISS.from_documents(chunks, emb)
        top = [(store.similarity_search(q, k=1)[0], src, exp) for q, src, exp in answerable]
        hit = sum(d.metadata["source"] == src for d, src, _ in top)
        text = sum(exp.lower() in d.page_content.lower() for d, _, exp in top)
        n = len(answerable)
        rows.append(f"| {size} | {overlap} | {len(chunks)} | {hit}/{n} | {text}/{n} |")
    table = "\n".join(rows)
    (Path(__file__).parent / "results" / "chunk_experiment.md").write_text(table + "\n", encoding="utf-8")
    print(table)


if __name__ == "__main__":
    main()
