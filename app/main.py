from config.settings import load_settings, save_settings

from core.source_loader import load_source
from core.search import search
from core.retrieve import retrieve
from core.concepts import expand_query

from ai.ai import cevap_uret

from ui.menu import choose

from core.source_discovery import (
    list_sources,
    list_languages,
    list_versions
)

sources = list_sources()

source = choose(
    "Kaynak Seçiniz",
    sources
)

languages = list_languages(source)

language = choose(
    "Dil",
    languages
)

versions = list_versions(
    source,
    language
)

version = choose(
    "Versiyon",
    versions
)

records = load_source(
    source,
    language,
    version
)


# =====================================================
# İLK KURULUM
# =====================================================

def first_run_wizard(settings):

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


# =====================================================
# AYARLARI YÜKLE
# =====================================================

settings = load_settings()

if settings["first_run"]:

    first_run_wizard(settings)

    settings = load_settings()


# =====================================================
# KUR'ANI YÜKLE
# =====================================================

print("Kur'an yükleniyor...")

quran = load_source(
    source="kuran",
    language="tr",
    version="diyanet"
)

print(f"{len(quran)} ayet yüklendi.")


# =====================================================
# ANA DÖNGÜ
# =====================================================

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

    # =====================================================
    # ANALİZ MOTORU KAPALI
    # =====================================================

    if settings["analysis_mode"] == "off":

        print("\nAnaliz Motoru Kapalı.")
        print("Yeni arama yapabilirsiniz.")

        continue

    # =====================================================
    # AI SORUSU
    # =====================================================

    print("\nBu ayetler hakkında soru sorabilirsiniz.")
    print("Boş bırakıp Enter'a basarsanız yeni aramaya dönülür.")

    soru = input("\nSorunuz: ").strip()

    if soru == "":
        continue

    print("\nYapay zekâ düşünüyor...\n")

    cevap = cevap_uret(soru, bulunan)

    print(cevap)

    print("\n" + "=" * 60)