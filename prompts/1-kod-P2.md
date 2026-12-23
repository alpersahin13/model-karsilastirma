# 1-kod-P2

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Görev: Bir metinde en çok geçen 5 kelimeyi bulan Python fonksiyonu
Bu görev için en iyi promptu yazmadan önce bana 5 soru sor. Cevaplarımdan sonra promptu yaz.
```

## Sorduğu 5 soru ve cevaplarım

(eklenecek)

## Aldığım prompt

```
Python öğreniyorum ve bu bir ödev. Büyük bir Türkçe metin dosyasında en çok geçen 5 kelimeyi köklerine göre sayan bir fonksiyon yaz.

İmza:
def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]

Kurallar:
- Dosyayı UTF-8 olarak aç ve satır satır oku, tamamını belleğe yükleme.
- Küçük harfe çevirirken önce "I" → "ı" ve "İ" → "i" dönüşümünü yap, sonra lower() kullan.
- Noktalama işaretlerini ve sayıları sayma. Kesme işaretinden (' veya ’) sonraki eki at: "Ankara'da" → "ankara".
- Yaygın kelimeleri (ve, bir, bu, için, ile, de, da, çok, gibi...) sayma. Kodun başında yaklaşık 40 kelimelik bir küme tanımla ve bu elemeyi kök bulmadan önce yap.
- Kelimeleri köke göre grupla: snowballstemmer kütüphanesinin "turkish" kök bulucusunu kullan. Bunun dışında yalnızca standart kütüphaneyi kullan.
- Kök bulucu bazen kelimeyi fazla kısaltır ("ankara" → "ankar"). Bu yüzden sonuçta kökü değil, o kökün metinde geçen en kısa biçimini göster.
- Sıklığa göre azalan sırala. Eşitlikte metinde önce geçen önce gelsin.
- Dosya boşsa boş liste döndür. Dosya yoksa FileNotFoundError hatasını gizleme.

Örnek:
Dosya içeriği: "Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü."
en_sik_kelimeler("ornek.txt", 2) → [("kedi", 3), ("köpek", 2)]

Çıktı sırası:
1. Gerekli pip kurulum komutu.
2. Çalışır durumda tam kod. Yorumlar Türkçe olsun ve satırın ne yaptığını değil, neden gerektiğini anlatsın.
3. Yukarıdaki örneği geçici bir dosyayla sınayan kısa bir test.
4. Yeni başlayan birine göre açıklama: satır satır okuma neden bellek kazandırır, Counter ne yapar, kök bulma nasıl çalışır ve nerede yanılır. Her biri 2-3 cümle.
```
