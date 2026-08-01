from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Record:

    source: str
    language: str
    version: str

    book: str
    chapter: int
    verse: int

    text: str

    original: Optional[str] = None

    metadata: dict = field(default_factory=dict)