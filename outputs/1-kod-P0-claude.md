Model ve sürüm: Claude Opus 5.6 (Orta)

```python
import re
from collections import Counter


def en_sik_kelimeler(metin, adet=5, haric=()):
    """Metinde en çok geçen kelimeleri (kelime, sayı) listesi olarak döndürür."""
    # Python'un lower() metodu Türkçe I/İ harflerini doğru çevirmez
    metin = metin.replace("İ", "i").replace("I", "ı").lower()

    # Yalnızca harflerden oluşan kelimeler; kesme işaretli ekler kelimeyle kalır
    kelimeler = re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", metin)

    haric = set(haric)
    return Counter(k for k in kelimeler if k not in haric).most_common(adet)


if __name__ == "__main__":
    metin = input("Metni girin: ")
    for kelime, sayi in en_sik_kelimeler(metin):
        print(f"{kelime}: {sayi}")
```

Örneğin `"Kedi uyudu. Kedi ve köpek oynadı, köpek ve kedi yoruldu."` metni için çıktı şöyle olur:

```
kedi: 3
ve: 2
köpek: 2
uyudu: 1
oynadı: 1
```

* Büyük/küçük harf ve noktalama: "Kedi", "kedi" ve "KEDİ" aynı kelime sayılır; noktalama işaretleri ve rakamlar atlanır.
* Bağlaçları çıkarma: "ve", "bir" gibi kelimeleri saymak istemezseniz küçük harfle `haric` parametresine yazın: `en_sik_kelimeler(metin, haric={"ve", "bir", "bu", "da", "de"})`
* Ekler: "kedi" ile "kediler" ayrı kelimeler olarak sayılır.
* İngilizce metinler: `.replace("İ", "i").replace("I", "ı")` kısmını silin, yoksa "It" kelimesi "ıt" olur.
* Çok satırlı metinler: `input()` yalnızca tek satır okur. Uzun metni dosyadan okuyabilirsiniz: `metin = open("metin.txt", encoding="utf-8").read()`
