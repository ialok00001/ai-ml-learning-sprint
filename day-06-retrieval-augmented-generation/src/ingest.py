"""Load documents and split them into chunks."""

from dataclasses import dataclass


@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    text: str
    start: int  # character offset in the document, so a source can be shown


def load_documents(path):
    """Return a list of {"id", "title", "text"} dicts."""
    raise NotImplementedError("load_documents")


def chunk_fixed(document_id, text, size, overlap):
    """Split into windows of `size` characters that overlap by `overlap`."""
    raise NotImplementedError("chunk_fixed")


def chunk_recursive(document_id, text, size, overlap):
    """Split on paragraphs, then sentences, then words, until pieces fit."""
    raise NotImplementedError("chunk_recursive")
