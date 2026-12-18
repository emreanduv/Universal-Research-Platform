"""mevzuat.gov.tr PDF'ini madde madde ayrıştırır.

Çıktı: her madde için no, bölüm adı (ust), başlık yolu (yol), başlık, tam metin ve değişiklik notları (dipnot).
PDF okumak için pdfplumber gerekir; yalnız --guncelle sırasında kullanılır, rehberin kendisi gerektirmez.
"""

import datetime
import json
import re
import urllib.request
from pathlib import Path

from .kanunlar import KANUNLAR, pdf_adresi, veri_yolu

DIPNOT = re.compile(r"^\d{1,3} (\d{1,2}/\d{1,2}/\d{4} tarihli|Bu madde|Bu fıkra)")
MADDE = re.compile(r"^((?:GEÇİCİ|Geçici|EK|Ek|MÜKERRER|Mükerrer) )?(?:MADDE|Madde) ((?:\d ?){1,4})"
                   r"(?:\s*/\s*([A-Za-zÇĞİÖŞÜçğıöşü])\b)?(?:\s+(?:ila|ilâ|ilá)\s+(\d{1,4}))?\.?\s*(?:[-–—]\s*|(?=\()|(?<=\s)(?=[A-ZÇĞİÖŞÜ]))(.*)$")
TUR = {"geçici": "Geçici", "ek": "Ek", "mükerrer": "Mükerrer"}
BASLIK_SEVIYE = [  # (desen, seviye)
    (re.compile(r"^[IVX]+\. \S"), 2), (re.compile(r"^[A-ZÇĞİÖŞÜ]\. \S"), 1),
    (re.compile(r"^\d+\. \S"), 3), (re.compile(r"^\d+ ?[-–] \S"), 3), (re.compile(r"^[a-zçğıöşü]{2}\. \S"), 5), (re.compile(r"^[a-zçğıöşü]\. \S"), 4),
]
DN_ISARET = re.compile(r"\[dn:([\d,]+)\]")
ONBELLEK = Path.home() / ".mevzuat_rehberi"


def pdf_indir(kod):
    ONBELLEK.mkdir(exist_ok=True)
    yol = ONBELLEK / f"{KANUNLAR[kod]['kisa']}.pdf"
    print(f"{KANUNLAR[kod]['ad']} mevzuat.gov.tr'den indiriliyor...")
    req = urllib.request.Request(pdf_adresi(kod), headers={"User-Agent": "Mozilla/5.0"})
    yol.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    return yol


def pdf_metni(yol):
    """Satırları ve dipnotları döndürür. Dipnot işaretleri metinde [dn:2,3] biçiminde kalır."""
    import pdfplumber
    sayfalar, dipnotlar = [], {}
    with pdfplumber.open(yol) as pdf:
        for sayfa in pdf.pages:
            govde, dn = [], None
            for s in (sayfa.extract_text() or "").split("\n"):
                if DIPNOT.match(s):
                    dn = int(s.split()[0])
                    dipnotlar[dn] = s.split(" ", 1)[1].strip()
                elif dn is not None:
                    dipnotlar[dn] += " " + s.strip()  # dipnotun devam satırı
                else:
                    govde.append(s.strip())
            sayfalar.append(govde)
    bilinen = {str(k) for k in dipnotlar}

    def isaretle(satir):
        m = re.search(r"(?<=[a-zçğıöşüA-ZÇĞİÖŞÜ.)])(\d{1,3})$", satir)
        if not m or not dipnotlar:
            return satir
        rakam = m.group(1)
        if rakam in bilinen:
            nolar = [rakam]
        elif max(dipnotlar) < 10 and all(c in bilinen for c in rakam):
            nolar = list(rakam)  # "234" → 2, 3, 4
        else:
            return satir
        return satir[:m.start()] + f" [dn:{','.join(nolar)}]"

    satirlar = [isaretle(s) for govde in sayfalar for s in govde]
    return satirlar, {k: re.sub(r"\s+", " ", v) for k, v in dipnotlar.items()}


def _baslik_mi(s):
    s = DN_ISARET.sub("", s).strip()
    if s.endswith(":") and len(s) <= 90 and (s[0].isupper() or s[0].isdigit()):
        s = s[:-1].strip()  # eski kanunlarda kenar başlığı iki noktayla biter: "İtiraz:"
    return (bool(s) and len(s) < 100 and not s.endswith((".", ",", ";", ":"))
            and (s[0].isupper() or any(d.match(s) for d, _ in BASLIK_SEVIYE)))


def maddelere_bol(satirlar, dipnotlar=None):
    """Metni MADDE satırlarından bloklara ayırır; her bloğun sonundaki başlık satırları bir sonraki maddeye aittir."""
    dipnotlar = dipnotlar or {}
    bloklar, son_no, simdiki = [], 0, {"bas": None, "satir": []}
    for s in satirlar:
        if "İŞLENEMEYEN HÜKÜMLER" in s:
            break
        if not s:
            continue
        m = MADDE.match(s)
        if m:
            no = int(m.group(2).replace(" ", ""))
            tur = TUR.get((m.group(1) or "").strip().lower().replace("i̇", "i"))
            harf, son = m.group(3), m.group(4)
            if tur or harf or no > son_no:
                if not tur and not harf:
                    son_no = int(son) if son else no
                bas = f"{tur} {no}" if tur else (f"{no}/{harf.lower()}" if harf else no)
                if son and not tur and not harf:
                    bas = f"{no}-{son}"
                if tur and harf:
                    bas += "/" + harf.lower()
                bloklar.append(simdiki)
                simdiki = {"bas": bas, "satir": [m.group(5)]}
                continue
        simdiki["satir"].append(s)
    bloklar.append(simdiki)

    baslik_listesi = [[] for _ in bloklar]
    for i in range(len(bloklar) - 1):  # her bloğun sonundaki başlıkları bir sonraki maddeye taşı
        satir = bloklar[i]["satir"]
        j = len(satir)
        while j > (0 if i == 0 else 1) and _baslik_mi(satir[j - 1]):
            j -= 1
        baslik_listesi[i + 1], bloklar[i]["satir"] = satir[j:], satir[:j]

    maddeler, yigin, ust = [], {}, ""
    for i in range(1, len(bloklar)):
        dn_nolar = []
        for b in baslik_listesi[i]:
            dn_nolar += [int(x) for g in DN_ISARET.findall(b) for x in g.split(",")]
            b = DN_ISARET.sub("", b).strip()
            sev = next((v for d, v in BASLIK_SEVIYE if d.match(b)), 0)
            yigin = {k: v for k, v in yigin.items() if k < sev}
            yigin[sev] = re.sub(r"(?<=[a-zçğıöşü])\s?:?\s?\d+$", "", b).rstrip(":").strip()
            if sev == 0 and not b.isupper():
                ust = yigin[0]  # kısım/bölüm/ayırım adı, ör. "Haksız Fiillerden Doğan Borç İlişkileri"
        no = bloklar[i]["bas"]
        if isinstance(no, str) and no.startswith("Geçici"):
            ust = "Geçici Maddeler"
        yol = "Geçici madde" if isinstance(no, str) and no.startswith("Geçici") else (
            " › ".join(yigin[k] for k in sorted(yigin) if k > 0) or yigin.get(0, ""))
        maddeler.append({"no": no, "ust": ust, "baslik": yigin[max(yigin)] if yigin else "", "yol": yol,
                         "_satir": bloklar[i]["satir"], "_dn": dn_nolar})

    for x in maddeler:
        ham = " ".join(x.pop("_satir"))
        nolar = x.pop("_dn") + [int(n) for g in DN_ISARET.findall(ham) for n in g.split(",")]
        x["metin"] = re.sub(r"(?<=[a-zçğıöşü])- (?=[a-zçğıöşü])", "",  # satır sonunda bölünmüş kelime
                            re.sub(r"\s+", " ", DN_ISARET.sub("", ham))).strip()
        x["dipnot"] = [dipnotlar[n] + (" (Bu süre 1/7/2020 tarihinde dolmuştur.)"
                                       if "1/7/2012 tarihinden itibaren 8 yıl" in dipnotlar[n] else "")
                       for n in dict.fromkeys(nolar) if n in dipnotlar]
    return maddeler


def guncelle(kod, pdf=None):
    """Kanunu indirir (ya da verilen PDF'i kullanır), ayrıştırır ve data/ altına kaydeder."""
    pdf = Path(pdf) if pdf else pdf_indir(kod)
    maddeler = maddelere_bol(*pdf_metni(pdf))
    veri = {
        "kanun": KANUNLAR[kod],
        "kaynak": pdf_adresi(kod),
        "alinma": datetime.date.fromtimestamp(pdf.stat().st_mtime).strftime("%d.%m.%Y"),
        "maddeler": maddeler,
    }
    hedef = veri_yolu(kod)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(json.dumps(veri, ensure_ascii=False, indent=1), encoding="utf-8")
    return veri
