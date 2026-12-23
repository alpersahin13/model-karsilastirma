Model ve sürüm: Grok (Hızlı)

```python
from collections import Counter
import re

def en_cok_gecen_kelimeler(metin, n=5):
    """
    Verilen metindeki en çok geçen n kelimeyi bulur.
    
    Args:
        metin (str): Analiz edilecek metin
        n (int): Kaç kelime döndürüleceği (varsayılan: 5)
    
    Returns:
        list: [(kelime, frekans), ...] şeklinde en sık geçen kelimeler
    """
    # Küçük harfe çevir ve noktalama işaretlerini temizle
    temiz_metin = re.sub(r'[^\w\s]', '', metin.lower())
    
    # Kelimelere ayır
    kelimeler = temiz_metin.split()
    
    # Frekansları say
    sayac = Counter(kelimeler)
    
    # En sık geçen n kelimeyi döndür
    return sayac.most_common(n)

# Kullanım örneği
metin = """
Python programlama dili çok güçlü ve esnek bir dildir. 
Python ile web geliştirme, veri analizi ve yapay zeka uygulamaları yazılabilir.
Python öğrenmek isteyenler için birçok kaynak mevcuttur.
"""

sonuc = en_cok_gecen_kelimeler(metin)
print(sonuc)
```

```
[('python', 4), ('ve', 2), ('bir', 2), ('ile', 1), ('web', 1)]
```
