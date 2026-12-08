"""Ayrıştırılmış kanun verisini yükler (data/sources/mevzuat/tr/<kod>/kanun.json)."""

import json

from .kanunlar import veri_yolu


def yukle(kod):
    """{"kanun", "kaynak", "alinma", "maddeler"} döndürür. Veri yoksa açık bir hata verir."""
    yol = veri_yolu(kod)
    if not yol.exists():
        raise FileNotFoundError(
            f"{yol} bulunamadı. Oluşturmak için: python3 app/mevzuat_rehberi.py --guncelle {kod}")
    return json.loads(yol.read_text(encoding="utf-8"))
