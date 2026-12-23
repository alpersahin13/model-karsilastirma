Model ve sürüm: ChatGPT 6 Luna (Yüksek)

```python
from collections import Counter


def en_sik_kelimeler(metin: str) -> list[tuple[str, int]]:
    """Metindeki en sık geçen 5 kelimeyi ve sayılarını döndürür."""

    # Türkçe büyük harfleri doğru küçültmek için özel dönüşüm gerekir.
    metin = metin.replace("İ", "i").replace("I", "ı").lower()

    kelimeler = []
    kelime = ""

    for harf in metin:
        if harf.isalpha():
            kelime += harf
        elif kelime:
            # Noktalama ve boşluklar kelime sınırı oluşturur.
            kelimeler.append(kelime)
            kelime = ""

    # Metin bir harfle bitiyorsa son kelimeyi de kaybetmemeliyiz.
    if kelime:
        kelimeler.append(kelime)

    sayac = Counter(kelimeler)

    # Türkçe alfabetik sıralama için harflerin sırasını tanımlarız.
    alfabe = "abcçdefgğhıijklmnoöprsştuüvyz"
    sira = {harf: i for i, harf in enumerate(alfabe)}

    def alfabetik_anahtar(kelime):
        return tuple(sira.get(harf, 1000 + ord(harf)) for harf in kelime)

    # Önce sıklık, eşitlikte Türkçe alfabetik sıra kullanılır.
    sonuc = sorted(
        sayac.items(),
        key=lambda oge: (-oge[1], alfabetik_anahtar(oge[0]))
    )

    return sonuc[:5]
```

## 3 örnek kullanım

1. Tekrarlanan kelimeler
`en_sik_kelimeler("Kedi, köpek! Kedi ve köpek.")`
Sonuç → `[('kedi', 2), ('köpek', 2), ('ve', 1)]`

2. Türkçe harfler
`en_sik_kelimeler("IŞIK ışık İNCİR incir")`
Sonuç → `[('ışık', 2), ('incir', 2)]`

3. Boş metin
`en_sik_kelimeler("")`
Sonuç → `[]`

Kod Python ile çalıştırılarak test edildi. Beşten az farklı kelime varsa mevcut kelimelerin tamamını döndürür.
