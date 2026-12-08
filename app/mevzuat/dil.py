"""Türkçe metin işleme: küçük harf, kaba kök, gündelik dil → kanun dili eşlemesi."""

import re

# Gündelik dil -> kanun dili. Anahtar: kelime kökü (ilk 5 harf) ya da kısa kelimenin kendisi
ESANLAM = {
    ("çıkar", "atıla", "atarm", "atabi", "boşal"): "tahliye sona erdirme fesih son verme",
    ("evden", "evi", "ev", "evim", "daire"): "konut kiralanan",
    ("sahib",): "kiraya veren",
    ("depoz", "temin"): "güvence",
    ("zam", "zamm", "artır", "artış"): "kira bedeli belirlenmesi tüketici fiyat endeksi",
    ("ödeme", "ödemi", "ödeye"): "ödenmemesi temerrüt",
    ("kefil", "kefal"): "kefalet kefil",
    ("işten",): "fesih hizmet sözleşmesi",
    ("maaş",): "ücret",
    ("patro",): "işveren",
    ("ürün", "aldığ", "satın"): "satılan alıcı satıcı",
    ("iade",): "ayıp sözleşmeden dönme",
    ("gecik",): "temerrüt",
    ("faiz",): "faiz temerrüt",
    ("oğlu", "kızı", "annem", "babam", "kendi"): "gereksinim altsoyu üstsoyu",
    ("dolun", "bitin", "bitti"): "süre sonunda bitimi",
    ("tamir", "onarı", "masra", "bakım"): "onarım bakım giderler küçük temizlik ayıp",
    ("tehdi", "zorla", "baskı", "korku"): "korkutma irade bozukluğu",
    ("kandı", "hile", "aldat", "dolan", "yanlt", "yanıl", "yanıltı"): "aldatma yanılma irade bozukluğu",
    ("ödünç", "borç"): "ödünç tüketim ödüncü geri verme",
    ("avuka", "vekil", "vekal"): "vekalet vekil sona erdirme",
    ("zarar",): "haksız fiil kusurlu hukuka aykırı zarar gidermekle",
    ("dava", "sürem"): "zamanaşımı süre",
    ("ceza",): "ceza koşulu kiracı aleyhine düzenleme yasağı",
    ("bozuk", "bozul", "arıza", "kusur"): "ayıp seçimlik haklar ayıpsız misli bedel indirimi onarım",
    ("zamanaş",): "zamanaşımı süreler on yıllık beş yıllık her alacak",
}

SAYILAR = {"1": "bir", "2": "iki", "3": "üç", "4": "dört", "5": "beş", "6": "altı", "7": "yedi", "8": "sekiz",
           "9": "dokuz", "10": "on", "15": "onbeş", "20": "yirmi", "30": "otuz"}

DURAK = {"bir", "ile", "için", "veya", "olan", "olar", "olma", "olur", "olabi", "olmal", "ancak", "kadar", "gibi", "daha",
         "nasıl", "neden", "miyim", "mıdır", "midir", "yapab", "yapar", "ister", "gerek", "zaman", "beni", "bana", "benim",
         "ne", "mi", "mı", "mu", "mü", "var", "yok", "nedir", "hangi", "nerey", "olurs", "edebi", "eder", "ederi"}


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower().replace("â", "a").replace("î", "i").replace("û", "u")


def kok(k):
    return "zamanaş" if k.startswith("zamanaş") else k[:5]


def kelimeler(metin):
    """Metni arama köklerine çevirir. Uzun kelimeler ayrıca 4 harflik kısa kökle de eklenir."""
    sonuc = []
    for k in re.findall(r"[a-zçğıöşüâîû]{2,}", tr_lower(metin)):
        kk = kok(k)
        if k not in DURAK and kk not in DURAK and (len(k) > 2 or k in ("on", "ev")):
            sonuc.append(kk)
            if len(k) > 4 and not kk.startswith("zamanaş"):
                sonuc.append("~" + k[:4])  # kısa kök: fiil/fiillerden, kefil/kefili
    return sonuc


def sorgu_kelimeleri(soru):
    """Soruyu köklere çevirir; rakamları yazıya, gündelik kelimeleri kanun terimlerine genişletir."""
    soru = re.sub(r"\b\d+\b", lambda m: SAYILAR.get(m.group(), m.group()), tr_lower(soru))
    kokler = kelimeler(soru)
    ek = []
    for k in kokler:
        for anahtarlar, karsilik in ESANLAM.items():
            if k in anahtarlar:
                ek += kelimeler(karsilik)
    return kokler + ek


def gecer(ifade, s):
    """İfade bir kelimenin başında geçiyor mu? ("ev" → "evden" evet, "televizyon" hayır)"""
    return re.search(r"(?<![a-zçğıöşü])" + re.escape(ifade), s) is not None
