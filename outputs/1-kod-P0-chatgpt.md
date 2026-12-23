Model ve sürüm: ChatGPT 6 Luna (Yüksek)

```python
import re
from collections import Counter

def en_cok_gecen_5_kelime(metin):
    # Türkçe büyük ve küçük harf dönüşümü
    metin = metin.replace("İ", "i").replace("I", "ı").lower()

    # Kelimeleri ayıkla
    kelimeler = re.findall(r"[^\W\d_]+", metin)

    # En sık geçen 5 kelimeyi döndür
    return Counter(kelimeler).most_common(5)


metin = input("Metni girin: ")

for kelime, sayi in en_cok_gecen_5_kelime(metin):
    print(f"{kelime}: {sayi}")
```
