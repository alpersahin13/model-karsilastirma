Model ve sürüm: Grok (Hızlı)

```python
import re

def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Metindeki en sık geçen n kelimeyi (sıklık, ilk geçiş sırası) döndürür."""
    if not metin or not metin.strip():
        return []

    def turkish_lower(s: str) -> str:
        return s.replace("I", "ı").replace("İ", "i").lower()

    tokens = re.findall(r"[a-zA-ZğüşıöçĞÜŞİÖÇ'’]+", metin)
    counts: dict[str, int] = {}
    first_pos: dict[str, int] = {}

    for i, token in enumerate(tokens):
        kelime = turkish_lower(token)
        if kelime not in first_pos:
            first_pos[kelime] = i
        counts[kelime] = counts.get(kelime, 0) + 1

    sirali = sorted(counts, key=lambda w: (-counts[w], first_pos[w]))
    return [(w, counts[w]) for w in sirali[:n]]


assert en_sik_kelimeler("Kedi uyudu. Kedi, köpek ve KEDİ! Köpek kaçtı.", 2) == [("kedi", 3), ("köpek", 2)]
assert en_sik_kelimeler("Işık İyi Işık İYİ", 2) == [("ışık", 2), ("iyi", 2)]
assert en_sik_kelimeler("elma armut elma armut", 2) == [("elma", 2), ("armut", 2)]
assert en_sik_kelimeler("", 5) == []
assert en_sik_kelimeler("!!! 123 ...", 5) == []
```

Fonksiyon Türkçe büyük/küçük harf dönüşümünü özel olarak yapar, kesme işaretli kelimeleri korur ve eşit sıklıkta ilk geçen kelimeyi öne alır. Boş veya kelimesiz girdide boş liste döner.
