from .quran_adapter import QuranAdapter
from .mevzuat_adapter import MevzuatAdapter

class AdapterFactory:

    _adapters = {
        "kuran": QuranAdapter(),
        "mevzuat": MevzuatAdapter(),
    }

    @classmethod
    def get_adapter(cls, source):

        if source not in cls._adapters:
            raise ValueError(f"Desteklenmeyen kaynak: {source}")

        return cls._adapters[source]