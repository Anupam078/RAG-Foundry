from pydantic import BaseModel,Field , ValidationError
import pytest
from typing import Any

from rag.models import Document, Chunk, SearchHit

def test_document_can_be_created_with_required_fields():
    doc = Document(id="doc1", content="This is a test document.")
    assert doc.id == "doc1"
    assert doc.content == "This is a test document."
    assert doc.metadata == {}

def test_chunk_can_reference_a_document_using_document_id():
    chk= Chunk(id="chk1",document_id="doc1",text="sample text",chunk_index=1)
    assert chk.document_id == "doc1"
    assert chk.text == "sample text"
    assert chk.chunk_index == 1

def test_SearchHit_can_be_created_with_chunk_score_and_rank():
    hit = SearchHit(chunk="chk1", score=0.95, rank=1)
    assert hit.chunk == "chk1"
    assert hit.score == 0.95
    assert hit.rank == 1

def test_document_requires_required_fields():
    with pytest.raises(ValidationError):
        Document(id="doc1")


def test_document_metadata_is_not_shared_between_instances():
    doc1 = Document(id="doc1", content="First document")
    doc2 = Document(id="doc2", content="Second document")

    doc1.metadata["source"] = "first.pdf"

    assert "source" not in doc2.metadata