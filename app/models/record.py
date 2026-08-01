from dataclasses import dataclass, field
from typing import Any


@dataclass
class Record:
    """
    Evrensel veri modeli.

    Kur'an
    İncil
    Tevrat
    Zebur
    Hadis
    Kanunlar
    IFRS
    PDF
    DOCX

    hepsi bu modele dönüştürülür.
    """

    # Kaynağın türü
    source: str

    # Dil
    language: str

    # Versiyon / Meal / Çeviri
    version: str

    # Kitap adı
    book: str

    # Bölüm numarası
    chapter: int

    # Alt bölüm numarası
    verse: int

    # Başlık (kanunlarda madde başlığı vb.)
    title: str = ""

    # Çeviri / okunabilir metin
    text: str = ""

    # Orijinal metin
    original_text: str = ""

    # İleride ihtiyaç duyulacak ek bilgiler
    metadata: dict[str, Any] = field(default_factory=dict)

    def reference(self) -> str:
        """
        İnsan tarafından okunabilir referans.
        """

        return f"{self.book} ({self.chapter}:{self.verse})"

    def to_dict(self) -> dict:

        return {

            "source": self.source,
            "language": self.language,
            "version": self.version,
            "book": self.book,
            "chapter": self.chapter,
            "verse": self.verse,
            "title": self.title,
            "text": self.text,
            "original_text": self.original_text,
            "metadata": self.metadata

        }

    def __str__(self):

        return self.reference()