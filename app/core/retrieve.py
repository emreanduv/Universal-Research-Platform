from core.search import search
from core.concepts import expand_query


def retrieve(quran, query):

    # Sorguyu kavramlarla genişlet
    yeni_sorgu = expand_query(query)

    print("\nArama Kavramları:")
    print(yeni_sorgu)

    # Genişletilmiş sorguyla ara
    return search(quran, yeni_sorgu)