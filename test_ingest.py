import ingest
from ingest import chunk_text

def test_chunk_sizes():
    chunks = chunk_text("a"*1000)
    assert [len(c) for c in chunks] == [500, 500, 100]

def test_chunks_overlap():
    text = ""
    for i in range(1000):
        text += str(i%10)
    chunks = chunk_text(text)
    assert chunks[0][-50:] == chunks[1][:50]

def test_empty_text():
    assert chunk_text("") == []

def test_short_text_is_one_chunk():
    assert chunk_text("hello") == ["hello"]

def test_load_and_chunk_keeps_source_and_page(monkeypatch):
    fake_pages = [(1, "hello world"), (2, "second page")]
    monkeypatch.setattr(ingest, "load_pdf", lambda path: fake_pages)
    results = ingest.load_and_chunk("docs/fake.pdf")

    assert len(results) == 2
    assert results[0] == {"text": "hello world", "source": "fake.pdf", "page": 1}
    assert results[1]["page"] == 2