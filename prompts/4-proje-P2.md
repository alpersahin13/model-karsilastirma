# 4-proje-P2

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Görev: Bir metnin olumlu mu olumsuz mu olduğunu bulan makine öğrenmesi projesi planı
Bu görev için en iyi promptu yazmadan önce bana 5 soru sor. Cevaplarımdan sonra promptu yaz.
```

## Sorduğu 5 soru ve cevaplarım

(eklenecek)

## Aldığım prompt

```
Türkçe ürün yorumlarının olumlu mu olumsuz mu olduğunu bulan bir makine öğrenmesi projesi için 4 haftalık, uygulanabilir bir plan yaz.

## Bağlam
- Amaç: Portfolyo projesi. İşe alım yapan bir teknik yönetici depoyu birkaç dakika incelediğinde yalnızca model eğitebildiğimi değil, veriyi ve sonuçları sorgulayabildiğimi de görmeli.
- Ekip: Tek kişi, haftada yaklaşık 12 saat.
- Deneyim: Derin öğrenme ve transformer modelleriyle çalıştım. Temel kavramları açıklama.
- Veri: Elimde veri yok, yorumları kendim toplayacağım.
- Donanım: Dizüstü bilgisayar ve ücretsiz bulut GPU'su.

## Planın vermesi gereken kararlar
1. Veri kaynağı: Yorumlar nereden ve nasıl toplanacak? Resmi API, yazılı izin veya kendi anketim gibi yolları, sitelerin kullanım koşullarını, robots.txt'yi ve KVKK'yı gözeterek değerlendir. Koşulların yasakladığı bir siteden veri kazımayı önerme. Kullanıcı adı gibi kişisel verilerin toplanmamasını sağla. Birinci haftanın sonuna, yeterli veri toplanamazsa devreye girecek somut bir B planı koy (ör. lisansı uygun, hazır bir veri seti).
2. Veri miktarı: Kaç yorum hedeflenmeli, alt sınır ne? Olumsuz yorumlar genellikle azınlıkta kalır; bu toplama aşamasında nasıl dengelenecek?
3. Etiketleme: Yıldız puanı etiket olarak kullanılacaksa gürültüsü nasıl ölçülecek? 3 yıldızlı, karışık ("ürün güzel ama kargo berbat") ve alaycı yorumlara ne olacak? Test setinin elle etiketlenmesini, boyutunu ve etiket tutarlılığının tek kişiyle nasıl ölçüleceğini planla.
4. Veri ayrımı: Aynı ürünün veya birbirinin kopyası olan yorumların hem eğitim hem test setine düşmesi nasıl önlenecek?
5. Modelleme: Temel model olarak TF-IDF + lojistik regresyon, ana model olarak ince ayarlı bir Türkçe BERT (ör. BERTurk). Türkçenin eklemeli yapısı, yazım hataları ve "ğ" yerine "g" gibi yazımlar için ne yapılacak? En fazla iki deney daha öner ve her birinin hangi soruyu yanıtladığını yaz.
6. Değerlendirme: Ana metrik ne, neden? Yalnızca doğruluğa (accuracy) dayanma. Hata analizini yorum türlerine göre planla: olumsuzluk ekleri, alaycılık, karışık yorumlar, çok kısa yorumlar. Modelin eğitimde görmediği bir ürün kategorisinde de sınanmasını ekle.
7. Sunum: README'de neyin hangi sırayla yer alacağı, basit bir canlı demo ve model kartı. Ham yorumları yeniden yayımlamanın uygun olup olmadığına nasıl karar verilecek, değilse proje nasıl tekrarlanabilir kalacak?

## Kurallar
- Her konuda tek bir öneri ver ve nedenini 1-2 cümleyle açıkla. Seçenekleri sıralayıp bırakma.
- Toplam iş yaklaşık 48 saate sığmalı. Sığmayanları "Kapsam dışı" başlığına koy.
- Var olduğundan emin olmadığın veri seti, model veya API adı verme. Verdiğin her ad için lisansın ve güncel durumun kontrol edilmesini plana ekle.
- Başarı oranı vaat etme. Hedefi temel modele göre tanımla ve ince ayarlı model belirgin bir fark yaratmazsa bunun nasıl sunulacağını yaz.
- Hukuki konularda kesin hüküm verme, neyin kontrol edilmesi gerektiğini belirt.

## Biçim
- Türkçe, Markdown, 1000-1300 kelime.
- Başta 3-4 cümlelik özet.
- Ardından takvim tablosu: hafta, işler, tahmini saat, somut çıktı, sonraki haftaya geçme ölçütü.
- Sonra yukarıdaki kararlar, her biri kısa bir başlık altında düz paragrafla.
- Ardından projeyi en çok tehdit eden 3 risk: erken belirtisi ve önlemi.
- En sonda "İlk 3 gün" başlığıyla hemen başlanabilecek adımlar.

Kod yazma, yalnızca planı ver.
```
