Model ve sürüm: Gemini Neon

```python
import re
from collections import Counter


def en_cok_gecen_kelimeler(metin: str, adet: int = 5) -> list[tuple[str, int]]:
    # Türkçe İ ve I harflerini doğru küçük harf karşılıklarına çevir
    ceviri = str.maketrans({"İ": "i", "I": "ı"})
    temiz_metin = metin.translate(ceviri).lower()

    # Noktalama işaretlerini ve sayıları dışlayarak yalnızca kelimeleri al
    kelimeler = re.findall(r"[^\W\d_]+", temiz_metin)

    return Counter(kelimeler).most_common(adet)


# Örnek kullanım
if __name__ == "__main__":
    kullanici_metni = input("Analiz edilecek metni girin: ")
    sonuc = en_cok_gecen_kelimeler(kullanici_metni)

    for kelime, sayi in sonuc:
        print(f"{kelime}: {sayi} kez")
```

Nasıl çalışır?

* Türkçe harf uyumu: Python'ın standart `.lower()` metodu büyük `I` harfini `i`, `İ` harfini ise bozuk bir karakter dizisine çevirir; `str.maketrans` adımı bunu önceden düzeltir.
* Temiz kelime ayrımı: `re.findall(r"[^\W\d_]+", ...)` ifadesi noktalama işaretlerini, boşlukları ve sayıları ayıklayıp yalnızca harflerden oluşan kelimeleri toplar.
* Sıralama: `Counter.most_common(5)` kelimeleri sayıp en yüksek frekanstan başlayarak ilk 5 tanesini `(kelime, adet)` demetleri halinde döndürür.
