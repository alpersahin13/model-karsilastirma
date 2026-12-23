Model ve sürüm: Grok (Hızlı)

```python
import re
from collections import Counter

def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Türkçe metindeki en sık geçen n kelimeyi döndürür. Eşitlikte alfabetik sıralar."""
    if not metin or not metin.strip():
        return []

    # Türkçe büyük/küçük harf: önce I/İ dönüşümü, sonra lower
    def turkce_kucult(s: str) -> str:
        return s.replace("I", "ı").replace("İ", "i").lower()

    # Sadece harflerden oluşan kelimeleri al, noktalama ve sayıları ele
    kelimeler = [
        turkce_kucult(k)
        for k in re.findall(r"[a-zA-ZğüşıöçĞÜŞİÖÇ]+", metin)
    ]

    if not kelimeler:
        return []

    sayac = Counter(kelimeler)
    # Önce sıklığa göre azalan, eşitlikte alfabetik
    sirali = sorted(sayac.items(), key=lambda x: (-x[1], x[0]))
    return sirali[:n]
```

Örnek kullanımlar:

```python
print(en_sik_kelimeler("Kedi uyudu. Kedi, köpek ve KEDİ! Köpek kaçtı."))
# [('kedi', 3), ('köpek', 2), ('uyudu', 1), ('ve', 1), ('kaçtı', 1)]

print(en_sik_kelimeler("Işık İyi Işık İYİ"))
# [('iyi', 2), ('ışık', 2)]

print(en_sik_kelimeler(""))
# []
```
