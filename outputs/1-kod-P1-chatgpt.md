Model ve sürüm: ChatGPT 6 Luna (Yüksek)

```python
from collections import Counter

def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Metindeki en sık geçen n kelimeyi ve tekrar sayılarını döndürür."""
    if n <= 0:
        return []

    metin = metin.replace("İ", "i").replace("I", "ı").lower()
    metin = metin.replace("’", "'")

    kelimeler = []
    kelime = ""

    for i, karakter in enumerate(metin):
        if karakter.isalpha():
            kelime += karakter
        elif (
            karakter == "'"
            and kelime
            and i + 1 < len(metin)
            and metin[i + 1].isalpha()
        ):
            kelime += karakter
        else:
            if kelime:
                kelimeler.append(kelime)
                kelime = ""

    if kelime:
        kelimeler.append(kelime)

    return Counter(kelimeler).most_common(n)
```

```python
assert en_sik_kelimeler("IŞIK ışık İZ iz") == [("ışık", 2), ("iz", 2)]

assert en_sik_kelimeler("Kedi köpek kuş", 2) == [("kedi", 1), ("köpek", 1)]

assert en_sik_kelimeler("Ankara'da Ankara’da 123") == [("ankara'da", 2)]

assert en_sik_kelimeler("") == []
```

`Counter.most_common()` eşit sıklıktaki kelimeleri metinde ilk görülme sırasına göre sıralar.
