Model ve sürüm: Gemini Neon

```python
import re
from collections import Counter

_TR_KUCUK_HARF = str.maketrans({"İ": "i", "I": "ı"})
_TR_ALFABE = {harf: sira for sira, harf in enumerate("abcçdefgğhıijklmnoöprsştuüvyz")}


def _turkce_sira(kelime: str) -> list[int]:
    # Türkçe harflerin (ç, ğ, ı, ö, ş, ü) doğru alfabetik sırada gelmesini sağlar.
    return [_TR_ALFABE.get(harf, ord(harf) + 100) for harf in kelime]


def en_cok_gecen_kelimeler(metin: str, adet: int = 5) -> list[tuple[str, int]]:
    if not metin:
        return []

    # lower() öncesinde Türkçe İ ve I harflerini doğru karşılıklarına çevirir.
    temiz_metin = metin.translate(_TR_KUCUK_HARF).lower()

    # Noktalama işaretlerini ve sayıları dışlayarak yalnızca kelimeleri alır.
    kelimeler = re.findall(r"[^\W\d_]+", temiz_metin)
    if not kelimeler:
        return []

    sayac = Counter(kelimeler)

    # Önce sayıya göre azalan (-oge[1]), eşitlikte Türkçe alfabetik sıralar.
    sirali = sorted(
        sayac.items(),
        key=lambda oge: (-oge[1], _turkce_sira(oge[0])),
    )
    return sirali[:adet]


# Örnek 1: Türkçe İ/I harfleri, noktalama ve eşit sıklıkta alfabetik sıralama
ornek_1 = "Işık, İstanbul! IŞIK ve istanbul... Çay, elma, çay, elma."
print(en_cok_gecen_kelimeler(ornek_1))
# Çıktı: [('çay', 2), ('elma', 2), ('ışık', 2), ('istanbul', 2), ('ve', 1)]

# Örnek 2: 5'ten az farklı kelime içeren metin
ornek_2 = "Python güzeldir. Python kolaydır!"
print(en_cok_gecen_kelimeler(ornek_2))
# Çıktı: [('python', 2), ('güzeldir', 1), ('kolaydır', 1)]

# Örnek 3: Boş metin
print(en_cok_gecen_kelimeler(""))
# Çıktı: []
```
