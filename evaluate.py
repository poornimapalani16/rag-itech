"""Runs the test questions and writes results/test_results.md."""
from pathlib import Path
from rag import LLM_MODEL, EMBED_MODEL, MIN_SIMILARITY, NOT_FOUND, RAG, label

# (question, expected source file or None if unanswerable, text expected in the answer)
TESTS = [
    ("What is the minimum attendance required to write the exam?", "academic_regulations.pdf", "75"),
    ("What is the fee for revaluation of one paper?", "academic_regulations.pdf", "400"),
    ("By what time must hostel students return?", "hostel_rules.docx", "9:30"),
    ("How many books can an undergraduate borrow?", "library_and_fees.txt", "4"),
    ("What is the maximum late fee for tuition?", "library_and_fees.txt", "3000"),
    ("I have 70% attendance because I was ill. What can I do?", "academic_regulations.pdf", "condonation"),
    ("Can I keep a kettle in my room?", "hostel_rules.docx", "not"),
    ("What is the placement record of the college?", None, ""),
    ("How much is the hostel fee per year?", None, ""),
    ("Who won the 2011 Cricket World Cup?", None, ""),
]


def main():
    rag = RAG()
    out = ["# Test results", "",
           f"LLM: `{LLM_MODEL}` | Embeddings: `{EMBED_MODEL}` | Threshold: {MIN_SIMILARITY}", "",
           "Checks are automatic keyword checks. Read every answer and correct the verdicts by hand.", ""]
    passed = 0
    for i, (q, source, expected) in enumerate(TESTS, 1):
        r = rag.ask(q)
        files = [d.metadata["source"] for d, _ in r["retrieved"]]
        if source:
            retrieval = source in files
            ok = retrieval and expected.lower() in r["answer"].lower() and NOT_FOUND not in r["answer"]
        else:
            retrieval, ok = None, NOT_FOUND in r["answer"]
        passed += ok
        scores = ", ".join(f"{label(d)} ({s:.2f})" for d, s in r["retrieved"])
        out += [f"## {i}. {q}", "", f"- Answer: {r['answer']}",
                f"- Retrieved: {scores}",
                f"- Correct file retrieved: {'n/a' if retrieval is None else retrieval}",
                f"- Verdict: {'PASS' if ok else 'FAIL'}", ""]
    out.insert(4, f"**Passed {passed}/{len(TESTS)}**\n")
    path = Path(__file__).parent / "results" / "test_results.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"Passed {passed}/{len(TESTS)}. Report: {path}")


if __name__ == "__main__":
    main()
