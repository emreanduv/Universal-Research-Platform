"""Mevzuat Rehberi terminal arayüzü.

Komutlar: soru yaz | md 347 | md geçici 1 | fihrist | q
"""

import re
import sys
import textwrap

from .arama import Arama
from .dil import tr_lower
from .kanunlar import KANUNLAR, VARSAYILAN
from .rehber import bul, yonlendir
from .veri import yukle

METIN = {
    "tr": {
        "baslik": " MEVZUAT REHBERİ  |  Bir Mr. Anduv! yapımıdır.",
        "kapsam": " Kapsam: {ad} ({no})",
        "kaynak": " Kaynak: mevzuat.gov.tr — metnin alındığı tarih: {tarih}",
        "komut": " Komutlar: soru yaz | md 347 | fihrist | q (çıkış)",
        "istem": "\nSoru > ",
        "kapsam_disi": "\nBu konu {ad} kapsamında değil; {kanun} ile düzenlenir.",
        "basvuru": "→ Başvuru: {yer}",
        "uyari": "  (Bilgilendirme amaçlıdır, hukuki danışmanlık değildir. Metin tarihi: {tarih})",
        "yok": "Bu konuda doğrudan bir madde bulamadım.",
        "ilgili": "\nİlgili maddeler:",
        "tamami": "…  (tamamı için: md {no})",
        "notlu": "  (Bu maddede değişiklik notu var: md {no})",
        "not": "Not: {notu}",
        "madde_yok": "{kisa}'da {no} numaralı madde yok.",
        "degisiklik": "Değişiklik notu: {d}",
        "onceki": "Önceki", "sonraki": "Sonraki",
        "gor": "(görmek için: md {no})",
        "bolumler": "\n{ad} — bölümler",
        "veda": "\nGörüşmek üzere.",
        "dil_notu": "",
    },
    "en": {
        "baslik": " LEGISLATION GUIDE  |  Bir Mr. Anduv! yapımıdır.",
        "kapsam": " Scope: {ad} (Law No. {no})",
        "kaynak": " Source: mevzuat.gov.tr — text retrieved on: {tarih}",
        "komut": " Commands: type a question | md 347 | fihrist (index) | q (quit)",
        "istem": "\nQuestion > ",
        "kapsam_disi": "\nThis topic is outside the {ad}; it is governed by: {kanun}.",
        "basvuru": "→ Where to apply: {yer}",
        "uyari": "  (For information only, not legal advice. Text date: {tarih})",
        "yok": "No article directly matches this question.",
        "ilgili": "\nRelevant articles:",
        "tamami": "…  (full text: md {no})",
        "notlu": "  (This article has amendment notes: md {no})",
        "not": "Note: {notu}",
        "madde_yok": "{kisa} has no article {no}.",
        "degisiklik": "Amendment note: {d}",
        "onceki": "Previous", "sonraki": "Next",
        "gor": "(to view: md {no})",
        "bolumler": "\n{ad} — sections",
        "veda": "\nGoodbye.",
        "dil_notu": " Note: Turkish law texts, notes and authorities are shown in Turkish; ask in Turkish.",
    },
}

MADDE_KOMUT = re.compile(r"^(?:md\.?|madde)\s*(geçici\s*)?(\d+)\s*$|^(\d+)\.?\s*madde$", re.I)


def dil_sor():
    """Açılışta dil sorusu (her uygulamada ilk ekran, atlanmaz)."""
    print("\nDil / Language\n  1) Türkçe\n  2) English")
    while True:
        secim = input("> ").strip().lower()
        if secim in ("1", "tr", "türkçe", "turkce"):
            return "tr"
        if secim in ("2", "en", "english", "ingilizce"):
            return "en"


def _yaz(metin, girinti="  "):
    print(textwrap.fill(metin, 90, initial_indent=girinti, subsequent_indent=girinti))


class Rehber:
    def __init__(self, kod=VARSAYILAN, dil="tr"):
        self.kod, self.dil, self.t = kod, dil, METIN[dil]
        veri = yukle(kod)
        self.kanun, self.tarih = KANUNLAR[kod], veri["alinma"]
        self.arama = Arama(veri["maddeler"])

    def basliga_yaz(self):
        print("=" * 64)
        print(self.t["baslik"])
        print(self.t["kapsam"].format(ad=self.kanun["ad"], no=self.kanun["no"]))
        print(self.t["kaynak"].format(tarih=self.tarih))
        print(self.t["komut"])
        if self.t["dil_notu"]:
            print(self.t["dil_notu"])
        print("=" * 64)

    def madde_goster(self, no):
        """Maddenin tam metni, değişiklik notları ve önceki/sonraki madde."""
        m = self.arama.madde(no)
        if not m:
            print(self.t["madde_yok"].format(kisa=self.kanun["kisa"], no=no))
            return
        i = self.arama.sira[no]
        print(f"\n■ {self.kanun['ad']} md. {m['no']}")
        if m.get("ust"):
            print(f"  {m['ust']}")
        print(f"  {m['yol']}\n")
        _yaz(m["metin"])
        for d in m.get("dipnot", []):
            print()
            _yaz(self.t["degisiklik"].format(d=d))
        for etiket, j in ((self.t["onceki"], i - 1), (self.t["sonraki"], i + 1)):
            if 0 <= j < len(self.arama.m):
                k = self.arama.m[j]
                print(f"\n  {etiket}: md. {k['no']} — {k['baslik']}   {self.t['gor'].format(no=k['no'])}")

    def fihrist(self):
        """Kanunun ana bölümleri ve madde aralıkları."""
        print(self.t["bolumler"].format(ad=self.kanun["ad"]))
        onceki, bas, son = None, None, None
        for m in self.arama.m + [{"no": None, "ust": None}]:
            if m["ust"] != onceki:
                if onceki is not None:
                    aralik = f"md. {bas}" if bas == son else f"md. {bas}–{son}"
                    print(f"  {aralik:<22}{onceki}")
                onceki, bas = m["ust"], m["no"]
            son = m["no"]

    def cevapla(self, soru):
        bulunan, disari, notu = bul(self.arama, soru)
        if disari:
            print(self.t["kapsam_disi"].format(ad=self.kanun["ad"], kanun=disari[0]))
            print(self.t["basvuru"].format(yer=disari[1]))
            print(self.t["uyari"].format(tarih=self.tarih))
            return
        if not bulunan:
            print(self.t["yok"])
        else:
            print(self.t["ilgili"])
            for m in bulunan:
                metin = m["metin"] if len(m["metin"]) < 600 else m["metin"][:600] + self.t["tamami"].format(no=m["no"])
                print(f"\n■ {self.kanun['kisa']} md. {m['no']} — {m['yol']}")
                _yaz(metin)
                if m.get("dipnot"):
                    print(self.t["notlu"].format(no=m["no"]))
        if notu:
            print()
            _yaz(self.t["not"].format(notu=notu), girinti="")
        print("\n" + self.t["basvuru"].format(yer=yonlendir(soru)))
        print(self.t["uyari"].format(tarih=self.tarih))

    def isle(self, girdi):
        """Tek bir girdiyi işler. Çıkış komutunda False döner."""
        girdi = girdi.strip()
        if girdi.lower() in ("q", "çık", "exit", "quit"):
            return False
        if not girdi:
            return True
        kucuk = tr_lower(girdi)
        if kucuk in ("fihrist", "içindekiler", "bölümler", "index"):
            self.fihrist()
            return True
        komut = MADDE_KOMUT.match(kucuk)
        if komut:
            gecici, sayi, sayi2 = komut.groups()
            self.madde_goster(f"Geçici {int(sayi)}" if gecici else int(sayi or sayi2))
            return True
        self.cevapla(girdi)
        return True

    def calistir(self):
        self.basliga_yaz()
        while self.isle(input(self.t["istem"])):
            pass


def calistir(dil=None):
    dil = dil or dil_sor()
    rehber = Rehber(dil=dil)
    try:
        rehber.calistir()
    except (KeyboardInterrupt, EOFError):
        pass
    print(METIN[dil]["veda"])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--guncelle" in argv:
        from .ayristir import guncelle
        i = argv.index("--guncelle")
        kod = argv[i + 1] if len(argv) > i + 1 and not argv[i + 1].startswith("-") else VARSAYILAN
        pdf = argv[argv.index("--pdf") + 1] if "--pdf" in argv else None
        veri = guncelle(kod, pdf)
        print(f"{veri['kanun']['ad']}: {len(veri['maddeler'])} madde kaydedildi ({veri['alinma']}).")
        return
    calistir()
