Model ve sürüm: Gemini Neon

```python
import re
from collections import Counter

_TR_CEVIRI = str.maketrans({"I": "ı", "İ": "i", "’": "'"})
_KELIME_DESENI = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*")


def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Metindeki en sık geçen n kelimeyi (kelime, sıklık) listesi olarak döndürür."""
    if not metin or n <= 0:
        return []

    temiz_metin = metin.translate(_TR_CEVIRI).lower()
    kelimeler = _KELIME_DESENI.findall(temiz_metin)
    return Counter(kelimeler).most_common(n)


assert en_sik_kelimeler("Kedi uyudu. Kedi, köpek ve KEDİ! Köpek kaçtı.", 2) == [("kedi", 3), ("köpek", 2)]
assert en_sik_kelimeler("Işık ve IŞIK, İstanbul'da istanbul’da parladı!", 3) == [("ışık", 2), ("istanbul'da", 2), ("ve", 1)]
assert en_sik_kelimeler("elma armut 123 muz armut elma", 2) == [("elma", 2), ("armut", 2)]
assert en_sik_kelimeler("") == [] and en_sik_kelimeler("12345 !?., '") == []
```

Fonksiyon, `.lower()` öncesinde `I` → `ı`, `İ` → `i` ve kıvrık kesme (`’`) → düz kesme (`'`) dönüşümünü yaparak Türkçe büyük/küçük harf ve kesme işareti tutarlılığını sağlar. Düzenli ifade yalnızca harflerden ve kelime içi kesme işaretlerinden oluşan parçaları ayıklarken, `Counter.most_common(n)` sıklığa göre azalan sıralar ve eşitlikte metinde ilk geçen kelimeyi önde tutar.
