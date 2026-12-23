# 1-kod-P1

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Verdiğim görev için en iyi promptu yaz.
Görev: Bir metinde en çok geçen 5 kelimeyi bulan Python fonksiyonu
```

## Aldığım prompt

```
Bir metinde en çok geçen 5 kelimeyi bulan bir Python fonksiyonu yaz.

İmza:
def en_sik_kelimeler(metin: str, n: int = 5) -> list[tuple[str, int]]

Kurallar:
- Büyük/küçük harf ayrımı yapma. Metin Türkçe olabilir: "I" → "ı" ve "İ" → "i" dönüşümünü doğru yap (Python'un lower() metodu bunu tek başına doğru yapmaz).
- Noktalama işaretlerini kelimeye dahil etme. Kelime içindeki kesme işaretini koru: "Ankara'da" tek kelimedir. Düz (') ve kıvrık (’) kesme işaretlerini aynı say.
- Sayıları kelime sayma.
- "ve", "bir", "the" gibi yaygın kelimeleri filtreleme, hepsini say.
- Sonucu sıklığa göre azalan sırala. Eşitlikte metinde önce geçen kelime önce gelsin.
- Metin boşsa veya hiç kelime içermiyorsa boş liste döndür. n'den az farklı kelime varsa olanların hepsini döndür.
- Yalnızca standart kütüphaneyi kullan.

Örnek:
en_sik_kelimeler("Kedi uyudu. Kedi, köpek ve KEDİ! Köpek kaçtı.", 2)
→ [("kedi", 3), ("köpek", 2)]

Çıktı: Önce kısa bir docstring içeren fonksiyonu tek kod bloğunda ver. Ardından Türkçe harfleri, eşitlik durumunu ve boş metni sınayan 3-4 assert ekle. Kodun dışında en fazla 2-3 cümlelik açıklama yaz.
```
