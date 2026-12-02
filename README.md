
# RAG Chat with Your Documents

Upload a PDF, ask questions in plain English, and get answers with page citations pulled from the document itself.

![Demo](assets/demo.gif)

## How it works

1. **Chunk:** each PDF page is split into 500-character pieces (50-character overlap), and each piece keeps its filename and page number.
2. **Embed and store:** every chunk is turned into a vector with `all-MiniLM-L6-v2` and saved in a Chroma database.
3. **Retrieve:** a question is embedded with the same model, and the 5 closest chunks are returned.
4. **Answer:** the chunks and the question go to Claude Haiku, which is told to answer only from that context and say "I don't know" if the answer isn't there.
5. **Show sources:** the app displays the answer plus the exact chunks and pages used, so you can verify it.

## Tech stack

Python, pypdf, sentence-transformers, ChromaDB, Anthropic API (Claude Haiku), Streamlit, pytest

## Evaluation

I wrote 10 test questions about a class syllabus, each with the page where the answer lives. The score is how often the correct page appears in the top-k retrieved chunks.\

| Chunk size | k | Hit rate |
|-----|---|---|
| 300 | 3 | 10/10|
| 300 | 5 | 10/10|
| 350 | 3 | 6/10 |
| 350 | 5 | 9/10 |
| 500 | 3 | 8/10 |
| 500 | 5 | 9/10 |
| 800 | 3 | 9/10 |
| 800 | 5 | 9/10 |

**What I learned:** smaller chunks increased the hit rate, I thought it was interesting that 300 was more accurate than 350, but 800 was more accurate than 350 as well, the small chunk size does cause passages to be split mid sentence more often. 

**Limitations:** the eval checks the page, not the exact chunk, and the test set is small and covers a single document.

## Setup

```
git clone https://github.com/abbyjones-7/rag-chat-docs.git
cd rag-chat-docs
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Set your Anthropic API key (restart your terminal afterward):

```
setx ANTHROPIC_API_KEY "your-key-here"
```

## Usage

Run the app:

```
streamlit run app.py
```

Upload a PDF, wait for "Ready", and ask a question. Open the **Sources** section to see the retrieved text.

Run the tests:

```
python -m pytest
```

Run the evaluation (edit the questions in `eval.py` to match your own document):

```
python eval.py
```

## Project structure

| File | Purpose |
|---|---|
| `ingest.py` | Load PDFs and split them into chunks |
| `store.py` | Embed chunks and save them in Chroma |
| `search.py` | Retrieve the chunks closest to a question |
| `answer.py` | Build the prompt and get an answer from Claude |
| `app.py` | Streamlit interface |
| `eval.py` | Retrieval hit-rate evaluation |
| `test_ingest.py` | Unit tests for chunking |

## What I'd improve

- Filter retrieval by document, so old uploads don't mix into answers.
- Chunk by sentences or sections instead of a fixed character count.
- Score the eval on the exact chunk, and use a larger test set.
- Add conversation memory for follow-up questions.