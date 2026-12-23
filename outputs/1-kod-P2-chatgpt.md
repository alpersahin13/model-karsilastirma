Model ve sürüm: ChatGPT 6 Luna (Yüksek)

## 1. Kurulum

```bash
pip install snowballstemmer
```

## 2. Tam kod

```python
import re
from collections import Counter
import snowballstemmer

# Sık kullanılan kelimeler, anlamlı kelimelerin sıralamasını gölgelemesin.
durak_kelimeler = {
    "ve", "bir", "bu", "şu", "o", "için", "ile", "de", "da", "çok",
    "gibi", "ama", "fakat", "ancak", "veya", "ya", "hem", "çünkü",
    "ise", "ki", "ne", "nasıl", "neden", "hangi", "ben", "sen",
    "biz", "siz", "onlar", "her", "hiç", "bazı", "daha", "en",
    "kadar", "sonra", "önce", "olarak", "var", "yok"
}


def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]:
    """Dosyadaki en sık geçen n kelimeyi köklerine göre sayar."""
    if n <= 0:
        return []

    kok_bulucu = snowballstemmer.stemmer("turkish")
    sayac = Counter()
    en_kisa_bicimler = {}

    # Dosyanın tamamını bellekte tutmak büyük dosyalarda gereksiz yük oluşturur.
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            # Türkçedeki noktalı ve noktasız harfler farklı kelimeler oluşturabilir.
            satir = satir.replace("I", "ı").replace("İ", "i").lower()
            satir = satir.replace("’", "'")

            # Sayılar ve noktalama işaretleri kelime sınırlarını bozmasın.
            kelimeler = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", satir)

            for kelime in kelimeler:
                # Özel isimlerin kesme işaretinden sonraki ekleri sayılmasın.
                kelime = kelime.split("'")[0]

                if not kelime.isalpha() or kelime in durak_kelimeler:
                    continue

                # Aynı kelimenin çekimli biçimleri ortak bir grupta toplansın.
                kok = kok_bulucu.stemWord(kelime)
                sayac[kok] += 1

                # Kök bulucu bazen fazla harf sildiği için görülen biçimi saklamak yararlıdır.
                if kok not in en_kisa_bicimler or len(kelime) < len(en_kisa_bicimler[kok]):
                    en_kisa_bicimler[kok] = kelime

    # Counter, eşit sıklıklarda ilk karşılaşma sırasını korur.
    return [
        (en_kisa_bicimler[kok], sayi)
        for kok, sayi in sayac.most_common(n)
    ]
```

## 3. Geçici dosyayla test

```python
from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as klasor:
    dosya = Path(klasor) / "ornek.txt"
    dosya.write_text(
        "Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü.",
        encoding="utf-8"
    )

    sonuc = en_sik_kelimeler(str(dosya), 2)
    print(sonuc)
    assert sonuc == [("kedi", 3), ("köpek", 2)]
```

Beklenen çıktı

```
[('kedi', 3), ('köpek', 2)]
```

## 4. Nasıl çalışır?

### Satır satır okuma
Dosyanın tamamını okumak, büyük metinlerde çok bellek tüketebilir. Satır satır okumada yalnızca o anki satır ve biriken sayım bilgileri bellekte tutulur.

### Counter
`Counter`, kelime köklerinin kaç kez görüldüğünü sayar. `most_common(n)` en sık geçen kökleri azalan sırada getirir ve eşitlikte ilk görülme sırasını korur.

### Kök bulma
Snowball, Türkçe ekleri belirli kurallarla inceleyerek kelimeleri ortak bir gövdeye indirger. Örneğin `kedi`, `kediler` ve `kediyi` aynı grupta sayılabilir. Sonuçta grubun metinde görülen en kısa biçimi gösterilir.

### Nerede yanılabilir?
Snowball gerçek bir sözlük kullanmadığı için farklı kelimeleri aynı grupta birleştirebilir veya aynı kelimenin bazı biçimlerini ayıramayabilir. Özellikle Türkçedeki yapım ekleri ve fiil çekimleri hatalara yol açabilir. [Snowball Türkçe algoritması](https://snowballstem.org/algorithms/turkish/stemmer.html)
