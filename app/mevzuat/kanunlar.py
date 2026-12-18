"""Desteklenen kanunlar ve verilerinin yeri.

Yeni kanun eklemek için buraya bir satır ekleyip `python3 app/mevzuat_rehberi.py --guncelle <kod>`
çalıştırmak yeterli: metin mevzuat.gov.tr'den indirilip data/sources/mevzuat/tr/<kod>/kanun.json
olarak kaydedilir. Kanun metinleri FSEK md. 31 gereği serbestçe kullanılabilir.

"konu": web arayüzünde ve fihristte kanunların hangi başlık altında gösterileceği.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERI_DIZINI = ROOT / "data" / "sources" / "mevzuat" / "tr"

KONULAR = {
    "temel": "Anayasa ve temel haklar",
    "aile": "Aile, kişi ve miras",
    "borc": "Kira, borç ve tüketici",
    "is": "İş ve sosyal güvenlik",
    "ceza": "Ceza ve güvenlik",
    "yargi": "Dava, icra ve arabuluculuk",
    "vergi": "Vergi ve harç",
    "ticaret": "Ticaret, marka ve eser",
    "kamu": "Devlet, belediye ve kamu",
    "sehir": "Trafik, imar ve çevre",
    "saglik": "Sağlık",
}


def _k(kisa, ad, no, tertip, konu):
    return {"kisa": kisa, "ad": ad, "no": no, "tertip": tertip, "konu": konu}


KANUNLAR = {
    "anayasa": _k("AY", "Türkiye Cumhuriyeti Anayasası", "2709", "5", "temel"),
    "bilgi": _k("BEHK", "Bilgi Edinme Hakkı Kanunu", "4982", "5", "temel"),
    "kvkk": _k("KVKK", "Kişisel Verilerin Korunması Kanunu", "6698", "5", "temel"),
    "tmk": _k("TMK", "Türk Medeni Kanunu", "4721", "5", "aile"),
    "aile": _k("6284", "Ailenin Korunması ve Kadına Karşı Şiddetin Önlenmesine Dair Kanun", "6284", "5", "aile"),
    "cocuk": _k("ÇKK", "Çocuk Koruma Kanunu", "5395", "5", "aile"),
    "tbk": _k("TBK", "Türk Borçlar Kanunu", "6098", "5", "borc"),
    "tkhk": _k("TKHK", "Tüketicinin Korunması Hakkında Kanun", "6502", "5", "borc"),
    "kart": _k("BKKK", "Banka Kartları ve Kredi Kartları Kanunu", "5464", "5", "borc"),
    "kmk": _k("KMK", "Kat Mülkiyeti Kanunu", "634", "5", "borc"),
    "isk": _k("İşK", "İş Kanunu", "4857", "5", "is"),
    "sgk": _k("SSGSSK", "Sosyal Sigortalar ve Genel Sağlık Sigortası Kanunu", "5510", "5", "is"),
    "isg": _k("İSGK", "İş Sağlığı ve Güvenliği Kanunu", "6331", "5", "is"),
    "ismah": _k("İMK", "İş Mahkemeleri Kanunu", "7036", "5", "is"),
    "dmk": _k("DMK", "Devlet Memurları Kanunu", "657", "5", "is"),
    "yurtdisi": _k("3201", "Yurt Dışında Bulunan Türk Vatandaşlarının Yurt Dışında Geçen Sürelerinin "
                   "Sosyal Güvenlikleri Bakımından Değerlendirilmesi Hakkında Kanun", "3201", "5", "is"),
    "tck": _k("TCK", "Türk Ceza Kanunu", "5237", "5", "ceza"),
    "cmk": _k("CMK", "Ceza Muhakemesi Kanunu", "5271", "5", "ceza"),
    "kabahat": _k("KK", "Kabahatler Kanunu", "5326", "5", "ceza"),
    "internet": _k("5651", "İnternet Ortamında Yapılan Yayınların Düzenlenmesi ve Bu Yayınlar Yoluyla "
                   "İşlenen Suçlarla Mücadele Edilmesi Hakkında Kanun", "5651", "5", "ceza"),
    "teror": _k("TMK-3713", "Terörle Mücadele Kanunu", "3713", "5", "ceza"),
    "spor": _k("6222", "Sporda Şiddet ve Düzensizliğin Önlenmesine Dair Kanun", "6222", "5", "ceza"),
    "hmk": _k("HMK", "Hukuk Muhakemeleri Kanunu", "6100", "5", "yargi"),
    "iik": _k("İİK", "İcra ve İflas Kanunu", "2004", "3", "yargi"),
    "arabuluculuk": _k("HUAK", "Hukuk Uyuşmazlıklarında Arabuluculuk Kanunu", "6325", "5", "yargi"),
    "iyuk": _k("İYUK", "İdari Yargılama Usulü Kanunu", "2577", "5", "yargi"),
    "avukatlik": _k("Av.K", "Avukatlık Kanunu", "1136", "5", "yargi"),
    "vuk": _k("VUK", "Vergi Usul Kanunu", "213", "4", "vergi"),
    "gvk": _k("GVK", "Gelir Vergisi Kanunu", "193", "4", "vergi"),
    "kdv": _k("KDVK", "Katma Değer Vergisi Kanunu", "3065", "5", "vergi"),
    "harc": _k("HK", "Harçlar Kanunu", "492", "5", "vergi"),
    "ttk": _k("TTK", "Türk Ticaret Kanunu", "6102", "5", "ticaret"),
    "fsek": _k("FSEK", "Fikir ve Sanat Eserleri Kanunu", "5846", "3", "ticaret"),
    "smk": _k("SMK", "Sınai Mülkiyet Kanunu", "6769", "5", "ticaret"),
    "belediye": _k("BK", "Belediye Kanunu", "5393", "5", "kamu"),
    "buyuksehir": _k("BBK", "Büyükşehir Belediyesi Kanunu", "5216", "5", "kamu"),
    "kamulastirma": _k("KamK", "Kamulaştırma Kanunu", "2942", "5", "kamu"),
    "kik": _k("KİK", "Kamu İhale Kanunu", "4734", "5", "kamu"),
    "dik": _k("DİK", "Devlet İhale Kanunu", "2886", "5", "kamu"),
    "pasaport": _k("PK", "Pasaport Kanunu", "5682", "3", "kamu"),
    "trafik": _k("KTK", "Karayolları Trafik Kanunu", "2918", "5", "sehir"),
    "imar": _k("İK", "İmar Kanunu", "3194", "5", "sehir"),
    "kultur": _k("KTVKK", "Kültür ve Tabiat Varlıklarını Koruma Kanunu", "2863", "5", "sehir"),
    "hifzissihha": _k("UHK", "Umumi Hıfzıssıhha Kanunu", "1593", "3", "saglik"),
    "ailehekim": _k("AHK", "Aile Hekimliği Kanunu", "5258", "5", "saglik"),
}
VARSAYILAN = "tbk"


def pdf_adresi(kod):
    k = KANUNLAR[kod]
    return f"https://www.mevzuat.gov.tr/MevzuatMetin/1.{k['tertip']}.{k['no']}.pdf"


def veri_yolu(kod):
    return VERI_DIZINI / kod / "kanun.json"
