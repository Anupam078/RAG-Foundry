from typing import Any
from pydantic import BaseModel, Field

class Document(BaseModel):
    """
    Represents a document with an ID, content, and optional metadata.
    """
    id: str = Field(description="The unique identifier for the document.")
    content: str = Field(description="The textual content of the document.")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Optional metadata associated with the document.")

class Chunk(BaseModel):
    """
    Represents a chunk with its own ID, Documnet ID, text content, chunk index, and optional metadata.
    """
    id: str = Field(description="The unique identifier for the chunk.")
    document_id: str = Field(description="The ID of the document this chunk belongs to.")
    text: str = Field(description="The textual content of the chunk.")
    chunk_index: int = Field(description="The index of the chunk within the document.")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Optional metadata associated with the chunk.")

class SearchHit(BaseModel):
    """
    Represents a search hit with its associated chunk, score, and rank.
    """
    chunk:str = Field(description="The chunk that was retrieved as a search hit.")
    score: float = Field(description="The relevance score of the search hit.")
    rank:int = Field(description="The rank of the search hit in the search results.")