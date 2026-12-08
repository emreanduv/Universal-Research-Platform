"""Universal Research Platform — ana menü. Bir Mr. Anduv! yapımıdır.

    python3 app/main.py

Önce dil sorulur, sonra kaynak seçilir:
  - mevzuat : Mevzuat Rehberi (Türk Borçlar Kanunu; çevrimdışı, kurulum gerekmez)
  - kuran   : ilk deneme olan Kur'an araştırma akışı (yerel yapay zekâ için Ollama ve requests gerekir)
"""

from adapters.factory import AdapterFactory
from core.source_discovery import list_sources, list_languages, list_versions
from ui.menu import choose
from mevzuat.cli import dil_sor, calistir as mevzuat_calistir


# =====================================================
# KUR'AN AKIŞI (ilk deneme, olduğu gibi korunuyor)
# =====================================================

def first_run_wizard(settings, save_settings):

    print("\n" + "=" * 60)
    print("         KUR'AN ARAŞTIRMA PLATFORMU")
    print("=" * 60)
    print()
    print("İlk Kurulum")
    print()
    print("Analiz Motorunu seçiniz")
    print()
    print("1) Yapay Zekâ Kullanmayacağım")
    print("2) Yerel Yapay Zekâ")
    print("3) İnternet Yapay Zekâ")
    print()

    while True:

        secim = input("Seçiminiz : ").strip()

        if secim == "1":
            settings["analysis_mode"] = "off"
            settings["provider"] = ""
            settings["model"] = ""
            break

        elif secim == "2":
            settings["analysis_mode"] = "local"
            break

        elif secim == "3":
            settings["analysis_mode"] = "api"
            break

        else:
            print("\nLütfen sadece 1, 2 veya 3 giriniz.\n")

    settings["first_run"] = False

    save_settings(settings)

    print("\nKurulum tamamlandı.")
    print()


def kuran_akisi(source):

    from config.settings import load_settings, save_settings
    from core.source_loader import load_source
    from core.retrieve import retrieve

    language = choose("Dil", list_languages(source))
    version = choose("Versiyon", list_versions(source, language))

    settings = load_settings()

    if settings["first_run"]:
        first_run_wizard(settings, save_settings)
        settings = load_settings()

    print("Kur'an yükleniyor...")

    quran = load_source(source=source, language=language, version=version)

    print(f"{len(quran)} ayet yüklendi.")

    while True:

        print("\n" + "=" * 60)
        print(f"Analiz Motoru : {settings['analysis_mode'].upper()}")

        kelime = input("\nArama (çık): ").strip()

        if kelime.lower() == "çık":
            break

        bulunan = retrieve(quran, kelime)

        if not bulunan:
            print("\nSonuç bulunamadı.")
            continue

        print(f"\n{len(bulunan)} ayet bulundu.\n")
        print("=" * 60)
        print("Önce ilgili Kur'an ayetlerini inceleyiniz.")
        print("Daha sonra isterseniz bu ayetler hakkında yapay zekâya soru sorabilirsiniz.")
        print("=" * 60)
        print()

        for i, a in enumerate(bulunan, 1):
            print(f"{i}. {a.book} ({a.chapter}:{a.verse})")
            print(a.text)
            print("-" * 60)

        if settings["analysis_mode"] == "off":
            print("\nAnaliz Motoru Kapalı.")
            print("Yeni arama yapabilirsiniz.")
            continue

        print("\nBu ayetler hakkında soru sorabilirsiniz.")
        print("Boş bırakıp Enter'a basarsanız yeni aramaya dönülür.")

        soru = input("\nSorunuz: ").strip()

        if soru == "":
            continue

        print("\nYapay zekâ düşünüyor...\n")

        from ai.ai import cevap_uret

        print(cevap_uret(soru, bulunan))
        print("\n" + "=" * 60)


# =====================================================
# ANA MENÜ
# =====================================================

def main():

    dil = dil_sor()

    # Yalnız adapter'ı olan kaynaklar listelenir (İncil verisi henüz metin içermiyor)
    kaynaklar = [s for s in list_sources() if s in AdapterFactory._adapters]
    baslik = "Kaynak Seçiniz" if dil == "tr" else "Choose a source"
    source = choose(baslik, kaynaklar)

    if source == "mevzuat":
        mevzuat_calistir(dil)
    else:
        kuran_akisi(source)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
