Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

```python
import re
from collections import Counter


def en_cok_gecen_kelimeler(metin: str, adet: int = 5) -> list[tuple[str, int]]:
    """
    Verilen metinde en çok geçen kelimeleri (kelime, sayı) çiftleri hâlinde döndürür.
    Sıralama: önce sayıya göre azalan, eşitlikte alfabetik.
    """
    # Boş ya da sadece boşluk içeren metin → sonuç yok
    if not metin or not metin.strip():
        return []

    # Türkçe küçültme: lower() tek başına "I"yı "i" yapar; biz "ı" istiyoruz.
    # Bu yüzden I/İ dönüşümünü lower()'dan ÖNCE yapıyoruz.
    metin = metin.translate(str.maketrans({"I": "ı", "İ": "i"})).lower()

    # [^\W\d_]+ = rakam ve alt çizgi dışındaki tüm harfler.
    # flags=re.UNICODE sayesinde ç, ğ, ı, ö, ş, ü de "harf" sayılır.
    kelimeler = re.findall(r"[^\W\d_]+", metin, flags=re.UNICODE)

    # Hiç kelime yoksa (ör. metin sadece "123 !!!") → sonuç yok
    if not kelimeler:
        return []

    sayac = Counter(kelimeler)

    # Anahtar: (-sayı, kelime) → sayıya göre azalan, eşitlikte alfabetik
    sirali = sorted(sayac.items(), key=lambda kv: (-kv[1], kv[0]))

    # n'den az farklı kelime varsa dilimleme zaten hepsini döndürür
    return sirali[:adet]
```

**Örnek 1 — Eşitlikte alfabetik sıralama:**
`en_cok_gecen_kelimeler("b a b a")` → `[("a", 2), ("b", 2)]`
(`a` ve `b` ikisi de 2 kez geçiyor; alfabetik olarak `a` önce gelir.)

**Örnek 2 — Boş metin:**
`en_cok_gecen_kelimeler("")` → `[]`

**Örnek 3 — Türkçe `İ/I` küçültme ve 5'ten az kelime:**
`en_cok_gecen_kelimeler("İSTANBUL istanbul IŞIK ışık")` → `[("istanbul", 2), ("ışık", 2)]`
(`İ` → `i` ve `I` → `ı` dönüşümü sayesinde büyük/küçük harfli biçimler aynı kelime sayılır; sadece 2 farklı kelime olduğu için 5 değil 2 sonuç döner.)
