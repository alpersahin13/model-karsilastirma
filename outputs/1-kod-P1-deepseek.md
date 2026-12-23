Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

```python
import re
from collections import Counter

def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]:
    """Metinde en sık geçen n kelimeyi (kelime, sıklık) olarak döndürür."""
    if n <= 0 or not metin:
        return []

    # Türkçe I/İ dönüşümü lower()'dan önce yapılmalı
    metin = metin.translate(str.maketrans({"I": "ı", "İ": "i"})).lower()
    metin = metin.replace("’", "'")

    kelimeler = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", metin, flags=re.UNICODE)
    if not kelimeler:
        return []

    sayac = Counter(kelimeler)
    ilk_gecis = {}
    for i, kelime in enumerate(kelimeler):
        if kelime not in ilk_gecis:
            ilk_gecis[kelime] = i

    sirali = sorted(sayac.items(), key=lambda kv: (-kv[1], ilk_gecis[kv[0]]))
    return sirali[:n]
```

```python
assert en_sik_kelimeler("IŞIK İstanbul ışık istanbul", 2) == [("ışık", 2), ("istanbul", 2)]
assert en_sik_kelimeler("b a b a", 2) == [("b", 2), ("a", 2)]
assert en_sik_kelimeler("") == []
assert en_sik_kelimeler("123 !!! ...") == []
```

Türkçe `I/İ` dönüşümü `lower()` öncesinde `translate` ile yapılır; eşitlik durumunda ilk geçiş sırası korunur.
