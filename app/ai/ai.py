import json
import re
import requests

from config.config import OLLAMA_URL, MODEL
from ai.prompt import SYSTEM_PROMPT, KEYWORD_PROMPT


# -------------------------------------------------------
# OLLAMA
# -------------------------------------------------------

def ollama(prompt: str) -> str:
    """
    Ollama'ya istek gönderir ve cevabı döndürür.
    """

    response = requests.post(

        OLLAMA_URL,

        json={

            "model": MODEL,
            "prompt": prompt,
            "stream": False

        },

        timeout=300

    )

    response.raise_for_status()

    data = response.json()

    return data["response"]


# -------------------------------------------------------
# KAVRAM ÇIKAR
# -------------------------------------------------------

def kavram_bul(soru):

    prompt = f"""
{KEYWORD_PROMPT}

Soru:

{soru}
"""

    cevap = ollama(prompt)

    print("\n=== GPT KAVRAM CEVABI ===")
    print(cevap)
    print("=========================\n")

    match = re.search(r"\{.*\}", cevap, re.DOTALL)

    if match:

        try:

            veri = json.loads(match.group())

            if "keywords" in veri:
                return veri["keywords"]

        except Exception:
            pass

    if "," in cevap:

        return [

            x.strip().lower()

            for x in cevap.split(",")

            if x.strip()

        ]

    return [cevap.strip().lower()]


# -------------------------------------------------------
# CEVAP ÜRET
# -------------------------------------------------------

def cevap_uret(soru, ayetler):

    context = ""

    for a in ayetler:

        context += f"""

Sure : {a.book}
Ayet : {a.chapter}:{a.verse}

Meal:

{a.text}

"""

        if a.original_text:

            context += f"""

Orijinal:

{a.original_text}

"""

    prompt = f"""
{SYSTEM_PROMPT}

Kullanıcının Sorusu:

{soru}

İlgili Ayetler:

{context}

Lütfen:

1- Ayetleri tek tek değerlendir.

2- Ortak temayı çıkar.

3- Eğer farklı yorumlar mümkünse bunu belirt.

4- Sonunda kısa bir sonuç yaz.

5- Cevabını yalnızca verilen ayetlere dayandır.
"""

    cevap = ollama(prompt)

    if not cevap or not cevap.strip():

        return f"""
============================================================

AI SONUCU

Bu ayetlere dayanarak sorunuza doğrudan bir yanıt üretilemedi.

Olası nedenler:

• İlgili ayetler soruyu cevaplamak için yeterli olmayabilir.

• Yapay zekâ modeli güvenilir bir çıkarım oluşturamamış olabilir.

• Soru farklı kavramlar içeriyor olabilir.

============================================================
"""

    cevap += f"""

------------------------------------------------------------
Analiz Bilgisi

İncelenen ayet sayısı : {len(ayetler)}
Kullanılan model      : {MODEL}
Yanıt türü            : Kontrollü Kur'an Analizi
------------------------------------------------------------
"""

    return cevap