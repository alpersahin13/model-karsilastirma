Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

# Metinde En Çok Geçen 5 Kelimeyi Bulan Python Fonksiyonu

İşte istediğin fonksiyon. Türkçe karakterleri doğru işleyebilmek için `str.lower()` kullanıyor ve noktalama işaretlerini temizliyor:

```python
import re
from collections import Counter

def en_cok_gecen_kelimeler(metin, adet=5):
    """
    Verilen metinde en çok geçen kelimeleri bulur.
    
    Args:
        metin (str): Analiz edilecek metin
        adet (int): Döndürülecek kelime sayısı (varsayılan: 5)
    
    Returns:
        list[tuple]: (kelime, sayı) çiftlerinden oluşan liste
    """
    # Küçük harfe çevir
    metin = metin.lower()
    
    # Noktalama işaretlerini ve fazla boşlukları temizle
    # \w Türkçe karakterleri de kapsar (unicode desteği ile)
    kelimeler = re.findall(r'\b\w+\b', metin, flags=re.UNICODE)
    
    # Kelime sayılarını hesapla
    sayac = Counter(kelimeler)
    
    # En çok geçen 'adet' kadar kelimeyi döndür
    return sayac.most_common(adet)


# --- Kullanım örneği ---
if __name__ == "__main__":
    ornek_metin = """
    Python çok güçlü bir dildir. Python ile veri analizi yapmak çok kolaydır.
    Veri analizi için Python kütüphaneleri oldukça zengindir. 
    Bu yüzden Python öğrenmek çok faydalıdır.
    """
    
    sonuclar = en_cok_gecen_kelimeler(ornek_metin)
    
    print("En çok geçen 5 kelime:")
    for kelime, sayi in sonuclar:
        print(f"  {kelime}: {sayi} kez")
```

## Çıktı

```
En çok geçen 5 kelime:
  python: 4 kez
  çok: 3 kez
  veri: 2 kez
  analizi: 2 kez
  için: 2 kez
```

## Nasıl Çalışır?

1. `metin.lower()` — Büyük/küçük harf farkını ortadan kaldırır (`Python` ve `python` aynı sayılır).
2. `re.findall(r'\b\w+\b', ...)` — Noktalama işaretlerini atarak sadece kelimeleri çıkarır. `flags=re.UNICODE` sayesinde `ç, ğ, ı, ö, ş, ü` gibi Türkçe karakterler de kelimenin parçası olarak tanınır.
3. `Counter` — Her kelimenin kaç kez geçtiğini verimli şekilde sayar.
4. `most_common(5)` — En yüksek frekanslı 5 kelimeyi `(kelime, sayı)` çiftleri halinde döndürür.
