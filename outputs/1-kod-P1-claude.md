Model ve sürüm: Claude Opus 5.6 (Orta)

```python
import re
import unicodedata
from collections import Counter


def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Metinde en sık geçen n kelimeyi (kelime, sıklık) olarak döndürür.

    Eşit sıklıkta, metinde önce geçen kelime önce gelir.
    """
    metin = unicodedata.normalize("NFC", metin).replace("’", "'")
    metin = metin.replace("İ", "i").replace("I", "ı").lower()

    # Harf/rakam dizileri; kesme işareti yalnızca kelime içindeyse korunur.
    adaylar = re.findall(r"[^\W_]+(?:'[^\W_]+)*", metin)

    # Sayıları ve ek almış sayıları (ör. 2024'te) ele.
    kelimeler = (k for k in adaylar if not k.split("'")[0].isnumeric())

    # most_common, eşitlikte ilk görülme sırasını korur.
    return Counter(kelimeler).most_common(n)
```

```python
# Örnek ve noktalama
assert en_sik_kelimeler("Kedi uyudu. Kedi, köpek ve KEDİ! Köpek kaçtı.", 2) == [("kedi", 3), ("köpek", 2)]
# Türkçe harfler ve iki tür kesme işareti
assert en_sik_kelimeler("IŞIK ışık İzmir izmir Ankara'da ANKARA’DA") == [("ışık", 2), ("izmir", 2), ("ankara'da", 2)]
# Eşitlikte metindeki sıra, n sınırı
assert en_sik_kelimeler("zebra armut zebra armut elma", 2) == [("zebra", 2), ("armut", 2)]
# Boş metin ve kelime içermeyen metin
assert en_sik_kelimeler("") == [] and en_sik_kelimeler("123, 45! 2024'te") == []
```

"2024'te" gibi ek almış sayıları da sayı kabul edip eledim; "3D" veya "covid19" gibi harf ve rakam karışımları ise kelime sayılır. Türkçe dönüşüm bütün metne uygulandığından, İngilizce metindeki büyük "I" da "ı" olur (ör. "IT" → "ıt").
