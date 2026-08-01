from core.source_discovery import (
    list_sources,
    list_languages,
    list_versions,
)


def choose(title, items):

    print()
    print("=" * 60)
    print(title)
    print("=" * 60)

    for i, item in enumerate(items, 1):

        print(f"{i}) {item}")

    while True:

        secim = input("\nSeçiminiz : ")

        try:

            secim = int(secim)

            if 1 <= secim <= len(items):
                return items[secim - 1]

        except:
            pass

        print("Geçersiz seçim.")