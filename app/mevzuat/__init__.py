"""Mevzuat Rehberi — Universal Research Platform'un hukuk modülü.

Türk mevzuatını (şimdilik Türk Borçlar Kanunu) madde madde arar; maddesi olan soruya
madde numarası ve tam metinle, kapsam dışı soruya ilgili kanun ve başvuru yeriyle cevap verir.
Tamamen çevrimdışı ve ücretsizdir: API, anahtar ya da internet gerekmez.

Bir Mr. Anduv! yapımıdır.
"""

from .kanunlar import KANUNLAR, VARSAYILAN
from .veri import yukle
from .arama import Arama
from .rehber import bul, yonlendir

__all__ = ["KANUNLAR", "VARSAYILAN", "yukle", "Arama", "bul", "yonlendir"]
