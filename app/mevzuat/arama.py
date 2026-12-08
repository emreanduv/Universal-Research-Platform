"""Madde arama: BM25 puanlaması, başlık yolu ve bölüm adı ağırlıklı."""

import math
from collections import Counter

from .dil import kelimeler, sorgu_kelimeleri


class Arama:
    def __init__(self, maddeler):
        self.m = maddeler
        self.sira = {m["no"]: i for i, m in enumerate(maddeler)}
        self.docs = [Counter(kelimeler(x.get("ust", "") + " " + (x["yol"] + " ") * 3 + x["metin"])) for x in maddeler]
        self.ort = sum(sum(d.values()) for d in self.docs) / max(len(self.docs), 1)
        n, df = len(self.docs), Counter(k for d in self.docs for k in d)
        self.idf = {k: math.log(1 + (n - v + 0.5) / (v + 0.5)) for k, v in df.items()}

    def madde(self, no):
        i = self.sira.get(no)
        return None if i is None else self.m[i]

    def ara(self, soru, k=3):
        q = Counter(sorgu_kelimeleri(soru))
        puanlar = []
        for i, d in enumerate(self.docs):
            L = sum(d.values())
            p = sum(w * self.idf[t] * d[t] * 2.2 / (d[t] + 1.2 * (0.25 + 0.75 * L / self.ort))
                    for t, w in q.items() if t in d)
            if p > 0:
                puanlar.append((p, i))
        sirali = sorted(puanlar, reverse=True)[:k]
        if k <= 3 and sirali:  # ilk sonuca göre çok zayıf kalanları gösterme
            sirali = [(p, i) for p, i in sirali if p >= sirali[0][0] * 0.55]
        return [self.m[i] for _, i in sirali]
