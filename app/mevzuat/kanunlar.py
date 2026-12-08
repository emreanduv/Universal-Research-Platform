"""Desteklenen kanunlar ve verilerinin yeri.

Yeni kanun eklemek için buraya bir satır ekleyip `python3 app/mevzuat_rehberi.py --guncelle <kod>`
çalıştırmak yeterli: metin mevzuat.gov.tr'den indirilip data/sources/mevzuat/tr/<kod>/kanun.json
olarak kaydedilir. Kanun metinleri FSEK md. 31 gereği serbestçe kullanılabilir.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERI_DIZINI = ROOT / "data" / "sources" / "mevzuat" / "tr"

KANUNLAR = {
    "tbk": {"kisa": "TBK", "ad": "Türk Borçlar Kanunu", "no": "6098", "tertip": "5"},
}
VARSAYILAN = "tbk"


def pdf_adresi(kod):
    k = KANUNLAR[kod]
    return f"https://www.mevzuat.gov.tr/MevzuatMetin/1.{k['tertip']}.{k['no']}.pdf"


def veri_yolu(kod):
    return VERI_DIZINI / kod / "kanun.json"
