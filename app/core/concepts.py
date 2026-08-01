KAVRAMLAR = {

    "faiz": [
        "riba",
        "güzel borç"
    ],

    "domuz": [
        "domuz eti",
        "hinzir"
    ],

    "cuma": [
        "cuma günü",
        "cum'a"
    ],

    "zekat": [
        "sadaka",
        "infak"
    ],

    "namaz": [
        "salat",
        "secde",
        "kıyam"
    ],

    "oruç": [
        "savm"
    ],

    "içki": [
        "hamr"
    ],

    "kumar": [
        "meysir"
    ]

}


def expand_query(query):

    query = query.lower()

    kelimeler = query.split()

    sonuc = list(kelimeler)

    for kelime in kelimeler:

        if kelime in KAVRAMLAR:

            sonuc.extend(KAVRAMLAR[kelime])

    # Tekrarları kaldır

    return list(dict.fromkeys(sonuc))