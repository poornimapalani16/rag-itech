# College Handbook Assistant (RAG with LangChain)

## 1. Use case
Students need quick answers about attendance, exams, hostel, library and fee rules, which are spread across several documents. This app answers from those documents and shows the file and page used.

RAG fits because the rules are private to a college and change often. Updating a document and restarting is enough; no model training is needed.

The sample documents in `data/` are **fictional**.

| File | Content |
|---|---|
| academic_regulations.pdf | Attendance, exams, revaluation |
| hostel_rules.docx | Hostel timings and rules |
| library_and_fees.txt | Library limits, fee dates |

## 2. Setup
Needs Python 3.10+, Ollama running, and internet for the first run (the embedding model downloads from Hugging Face).

```
ollama pull hf.co/bartowski/Qwen2.5-7B-Instruct-GGUF:Q4_K_M
```
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python rag.py                      # command line
streamlit run app.py               # web app
python evaluate.py                 # writes results/test_results.md
python chunk_experiment.py         # writes results/chunk_experiment.md
```
To use another local model in CMD: `set LLM_MODEL=qwen2.5-7b-lowmem:latest`
5-0.5B-Instruct` (faster, less accurate).
To use your own documents, replace the files in `data/` (PDF, DOCX, TXT) and update the questions in `evaluate.py`. Scanned PDFs need OCR first.

## 3. Architecture
```mermaid
flowchart TD
  subgraph Indexing
    A[PDF / DOCX / TXT] --> B[LangChain loaders + cleaning + metadata]
    B --> C[RecursiveCharacterTextSplitter 500 / 80]
    C --> D[all-MiniLM-L6-v2 embeddings]
    D --> E[(FAISS index)]
  end
  subgraph Answering
    Q[Question] --> QE[Same embedding model]
    QE --> R[Top 3 similar chunks]
    E --> R
    R --> T{Similarity >= 0.25?}
    T -- No --> N[Not found message]
    T -- Yes --> P[Prompt: rules + context + question]
    P --> L[Qwen2.5-1.5B-Instruct]
    L --> O[Answer + sources]
  end
```

## 4. How the pipeline works (LangChain)
1. **Loading:** `PyPDFLoader`, `Docx2txtLoader` and `TextLoader` return `Document` objects. Extra spaces are removed, and file name and PDF page number are kept as metadata.
2. **Chunking:** `RecursiveCharacterTextSplitter` splits at paragraphs, then lines, then words, up to 500 characters with 80 overlap.
3. **Embeddings:** each chunk becomes a 384-number normalized vector.
4. **Storage:** `FAISS.from_documents` builds an in-memory index, rebuilt at each start.
5. **Retrieval:** the question is embedded and the 3 nearest chunks are fetched. Cosine similarity is computed as `1 - distance / 2`.
6. **Context passing:** chunks above the threshold are labelled with their source and placed in a `ChatPromptTemplate`.
7. **Generation:** the chain `prompt | llm | StrOutputParser` produces the answer. If no chunk passes the threshold, the LLM is not called.

## 5. Models and vector database
| Part | Choice | Reason |
|---|---|---|
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 | Small, fast on CPU, handles English well |
| LLM | Qwen/Qwen2.5-1.5B-Instruct | Open model that runs locally without an API key |
| Vector store | FAISS (flat L2) | Simple and exact; enough for a small corpus |

## 6. RAG fundamentals
*Rewrite this section in your own words before submitting; the assignment asks for that.*

- **RAG:** fetching relevant text first and giving it to an LLM to answer from.
- **Limits of standalone LLMs:** no knowledge of private or recent data, can invent facts, and cannot point to a source.
- **Stages:** load, clean, chunk, embed, store, retrieve, prompt, generate.
- **Embeddings:** vectors that place texts with similar meaning close together, so search works beyond exact words.
- **Vector database:** stores vectors and finds the nearest ones to a query vector.
- **Retriever:** picks the chunks the LLM gets to see. If it misses, the answer usually fails.
- **RAG vs fine-tuning:** RAG supplies knowledge at question time and is easy to update. Fine-tuning changes model weights and suits style or behaviour more than changing facts.

## 7. Sample questions and responses
Run `python evaluate.py`, then paste some real answers here.

| Question | Expected | Actual answer |
|---|---|---|
| Minimum attendance for the exam? | 75 percent | _fill in_ |
| Revaluation fee per paper? | Rs. 400 | _fill in_ |
| Can I keep a kettle in my room? | No (electric cooking appliances are banned) | _fill in_ |
| What is the placement record? | Not found | _fill in_ |

## 8. Screenshots
Add images to `screenshots/` and link them here, e.g. `![Answer](screenshots/answer.png)`.

## 9. Testing, limitations and blockers
`evaluate.py` runs 7 answerable and 3 unanswerable questions. Add the score and any failures here after your run: _fill in_.

What has been checked so far: loading, chunking, FAISS search, source labels and both test scripts ran with a stand-in word-count embedding and a fake LLM. **The real Hugging Face models and the Streamlit screen have not been run.**

Known limitations:
- The 0.25 threshold is a starting guess. Check scores in the app and adjust it.
- Related but unanswerable questions (such as hostel fee) can pass the threshold, so refusal then depends on the LLM.
- The source list shows chunks given to the LLM, not proof that each was used.
- The corpus is very small, so chunk sizes 500 and 1000 are likely to give the same chunks.
- No chat memory or OCR.

Blockers met during development: Hugging Face was not reachable from the build environment, so model testing is pending. Add your own errors here.

## References
- https://docs.langchain.com/oss/python/langchain/rag
