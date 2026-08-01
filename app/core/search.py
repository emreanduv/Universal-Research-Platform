import unicodedata
import re


# -------------------------------------------------------
# NORMALIZE
# -------------------------------------------------------

def normalize(text):

    if text is None:
        return ""

    text = text.lower()

    cevir = {
        "ç": "c",
        "ğ": "g",
        "ı": "i",
        "ö": "o",
        "ş": "s",
        "ü": "u"
    }

    for a, b in cevir.items():
        text = text.replace(a, b)

    text = unicodedata.normalize("NFKD", text)

    return "".join(
        c
        for c in text
        if not unicodedata.combining(c)
    )


# -------------------------------------------------------
# SEARCH
# -------------------------------------------------------

def search(records, query):

    # query string veya liste olabilir
    if isinstance(query, list):
        kavramlar = [normalize(x) for x in query]
    else:
        kavramlar = [normalize(query)]

    sonuclar = []

    for record in records:

        meal = normalize(record.text)

        puan = 0

        for kavram in kavramlar:

            # Çok kelimeli kavram
            if " " in kavram:

                if kavram in meal:
                    puan += 100

            # Tek kelime
            else:

                pattern = rf"\b{re.escape(kavram)}\b"

                if re.search(pattern, meal):
                    puan += 10

        if puan > 0:
            sonuclar.append((puan, record))

    # En yüksek puan en üste
    sonuclar.sort(
        key=lambda x: x[0],
        reverse=True
    )

    bulunan = []
    gorulen = set()

    for puan, record in sonuclar:

        key = (
            record.chapter,
            record.verse
        )

        if key not in gorulen:

            bulunan.append(record)
            gorulen.add(key)

    return bulunan