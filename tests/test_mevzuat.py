#!/usr/bin/env python3
"""Mevzuat Rehberi testleri. Başarısız olursa çıkış kodu 1 olur (CI için).

    python3 tests/test_mevzuat.py          # özet
    python3 tests/test_mevzuat.py -v       # her soru
"""

import builtins
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

from mevzuat import Arama, bul, yukle  # noqa: E402
from mevzuat.cli import calistir  # noqa: E402

# (soru, beklenen madde) — beklenen madde ilk 3 sonuçta olmalı
TEMEL = [
    ("kiracı 10 yıl dolunca çıkarılabilir mi", 347),
    ("depozito ne kadar olabilir", 342),
    ("ev sahibi kirayı ne kadar artırabilir", 344),
    ("kirayı ödemezsem ne olur", 315),
    ("ev sahibi oğlu için evi boşaltmamı isteyebilir mi", 350),
    ("yeni ev sahibi evi satın aldı beni çıkarabilir mi", 351),
    ("ev sahibi kira sözleşmesine ceza şartı koyabilir mi", 346),
    ("kefil olmak için eşin izni gerekir mi", 584),
    ("kefalet ne zaman sona erer", 598),
    ("aldığım ürün bozuk çıktı ne yapabilirim", 227),
    ("gecikme faizi ne kadar", 120),
    ("borçlu ne zaman temerrüde düşer", 117),
    ("alacak kaç yılda zamanaşımına uğrar", 146),
    ("birisi bana zarar verdi tazminat isteyebilir miyim", 49),
    ("tazminat davası için ne kadar sürem var", 72),
    ("sözleşmeyi tehdit edilerek imzaladım geçerli mi", 37),
    ("kandırılarak sözleşme imzalattılar", 36),
    ("arkadaşıma borç verdiğim parayı ne zaman geri isteyebilirim", 392),
    ("avukatımla sözleşmemi istediğim zaman bitirebilir miyim", 512),
    ("işten çıkarılırsam ihbar süresi ne kadar", 432),
]

# (soru, beklenen madde ya da yönlendirilecek kanunun ilk kelimesi) — iki soru turundan
SERBEST = [
    ("kiracı sözleşme bitmeden evden çıkarsa kira ödemeye devam eder mi", 325),
    ("ev sahibi habersiz eve girebilir mi", 319),
    ("kombi bozuldu tamir parasını kim öder", 305),
    ("internetten aldığım ürünü iade edebilir miyim", "Tüketicinin"),
    ("senet imzaladım ödeyemiyorum ne olur", "İcra"),
    ("peşin parayla aldığım arsa tapuda başkasının çıktı", "Türk Medeni"),
    ("patron maaşımı geç ödüyor ne yapabilirim", 406),
    ("yıllık izin kaç gün", 422),
    ("eşimle anlaşmalı boşanmak istiyorum", "Türk Medeni"),
    ("babamdan kalan evi kardeşlerle nasıl paylaşırız", "Türk Medeni"),
    ("freelance çalışıyorum fatura kesmem gerekir mi", "Vergi"),
    ("komşunun köpeği sürekli havlıyor", "Kat Mülkiyeti"),
    ("kira ne kadar artar", 344),
    ("kiracım 3 aydır kira ödemiyor evden nasıl çıkarırım", 315),
    ("ev sahibi depozitomu geri vermiyor", 342),
    ("kiraladığım dükkanı başkasına devredebilir miyim", 323),
    ("arkadasima borc verdim senet yok geri alabilir miyim", 386),
    ("usta işi yarım bıraktı parayı geri isteyebilir miyim", 473),
    ("ikinci el araba aldım motor arızalı çıktı", 227),
    ("kefil oldum borçlu ödemezse bana ne olur", 585),
    ("sözleşmede yazan ceza çok fahiş indirtebilir miyim", 182),
    ("kredi kartı borcumu ödeyemiyorum", "Banka"),
    ("işveren beni haftasonu çalıştırabilir mi", 421),
    ("deneme süresinde işten çıkarılırsam tazminat alır mıyım", 433),
    ("trafik kazasında karşı taraf kusurlu sigorta ödemiyor", "Karayolları"),
    ("kiracı olduğum evin sahibi vefat etti ne olacak", 310),
    ("nafaka ne kadar ödenir", "Türk Medeni"),
    ("internetten aldığım telefon bozuk çıktı satıcı ilgilenmiyor", "Tüketicinin"),
]


def soru_testi(ayrintili):
    arama = Arama(yukle("tbk")["maddeler"])
    hatalar = []
    for baslik, liste in (("TEMEL", TEMEL), ("SERBEST", SERBEST)):
        for soru, beklenen in liste:
            bulunan, disari, _ = bul(arama, soru)
            nolar = [m["no"] for m in bulunan]
            ok = (bool(disari) and disari[0].startswith(beklenen)) if isinstance(beklenen, str) else beklenen in nolar
            if not ok:
                hatalar.append(soru)
            if ayrintili or not ok:
                sonuc = f"yönlendirildi → {disari[0]}" if disari else nolar
                print(f"{'✓' if ok else '✗'} [{baslik}] {soru}\n   {sonuc} | beklenen: {beklenen}")
    toplam = len(TEMEL) + len(SERBEST)
    print(f"Sorular: {toplam - len(hatalar)}/{toplam}")
    return not hatalar


def veri_testi():
    """Ayrıştırma bütünlüğü: 649 madde + 2 geçici madde, boş metin yok, işaret kalıntısı yok."""
    m = yukle("tbk")["maddeler"]
    nolar = [x["no"] for x in m if isinstance(x["no"], int)]
    sorunlar = []
    if sorted(nolar) != list(range(1, 650)):
        sorunlar.append(f"madde numaraları eksik/fazla: {sorted(set(range(1, 650)) - set(nolar))}")
    if [x["no"] for x in m if isinstance(x["no"], str)] != ["Geçici 1", "Geçici 2"]:
        sorunlar.append("geçici maddeler eksik")
    if any(not x["metin"] for x in m):
        sorunlar.append("boş madde metni var")
    if any("[dn:" in x["metin"] + x["yol"] for x in m):
        sorunlar.append("dipnot işareti metinde kalmış")
    print(f"Veri: {len(m)} madde, {sum(1 for x in m if x['dipnot'])} maddede değişiklik notu"
          + (" — SORUN: " + "; ".join(sorunlar) if sorunlar else " — tamam"))
    return not sorunlar


def akis_testi():
    """Programın tam akışı: dil sorusu, sorular, md/fihrist komutları, çıkış — çökmeden ve her soruya cevap."""
    sorular = [s for s, _ in TEMEL + SERBEST]
    for dil, secim in (("tr", "1"), ("en", "2")):
        girdiler = iter([secim] + sorular + ["md 344", "md geçici 1", "347. madde", "md 999", "fihrist", "q"])
        eski = builtins.input
        builtins.input = lambda _="": next(girdiler)
        cikti = io.StringIO()
        try:
            with contextlib.redirect_stdout(cikti):
                calistir()
        finally:
            builtins.input = eski
        o = cikti.getvalue()
        basvuru = o.count("→ Başvuru") + o.count("→ Where to apply")
        if basvuru != len(sorular) or "Bir Mr. Anduv! yapımıdır." not in o or "Geçici Maddeler" not in o:
            print(f"Akış ({dil}): SORUN — {basvuru}/{len(sorular)} cevap")
            return False
    print(f"Akış: Türkçe ve İngilizce, {len(sorular)} soru + komutlar — tamam")
    return True


def adapter_testi():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
    from adapters.factory import AdapterFactory
    kayitlar = AdapterFactory.get_adapter("mevzuat").load(yukle("tbk"), {"source": "mevzuat", "language": "tr"})
    ok = len(kayitlar) == 651 and kayitlar[346].chapter == 347 and kayitlar[346].book == "Türk Borçlar Kanunu"
    print(f"Adapter: {len(kayitlar)} Record" + (" — tamam" if ok else " — SORUN"))
    return ok


if __name__ == "__main__":
    sonuc = [veri_testi(), soru_testi("-v" in sys.argv), akis_testi(), adapter_testi()]
    sys.exit(0 if all(sonuc) else 1)
