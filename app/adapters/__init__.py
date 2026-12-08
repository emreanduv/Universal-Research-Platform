from .quran_adapter import QuranAdapter
from .mevzuat_adapter import MevzuatAdapter


ADAPTERS = {

    "kuran": QuranAdapter(),

    "mevzuat": MevzuatAdapter(),

}