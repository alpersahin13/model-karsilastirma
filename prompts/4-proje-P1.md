# 4-proje-P1

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Verdiğim görev için en iyi promptu yaz.
Görev: Bir metnin olumlu mu olumsuz mu olduğunu bulan makine öğrenmesi projesi planı
```

**Not:** "Proje bilgileri" bölümündeki boş alanları Claude'un önerdiği hayali bilgilerle doldurdum.

## Aldığım prompt

```
Bir metnin olumlu mu olumsuz mu olduğunu bulan bir makine öğrenmesi projesi için uygulanabilir bir proje planı yaz.

## Proje bilgileri
- Amaç: müşteri yorumlarını olumlu ve olumsuz diye ayırıp olumsuzları destek ekibine iletmek
- Metin türü ve dili: Türkçe e-ticaret yorumları, çoğu 1-3 cümle
- Eldeki veri: 1-5 yıldız puanlı 20.000 yorum
- Ekip ve süre: temel Python ve scikit-learn bilen 1 kişi, 6 hafta, haftada 10 saat
- Donanım ve bütçe: dizüstü bilgisayar ve ücretsiz Colab
- Teslim edilecek şey: metni alıp etiket ve güven skoru döndüren basit bir API

Boş veya örnek halinde bırakılmış alanlar için makul bir varsayım yap ve planın başında "Varsayımlar" altında listele.

## Okuyucu
Projeyi bizzat yapacak kişi. Planı okuyunca ilk hafta ne yapacağını, hangi kararı ne zaman ve neye bakarak vereceğini bilmeli. Makine öğrenmesinin ne olduğunu anlatma.

## Planın yanıtlaması gereken sorular
1. Problem tanımı: Nötr, karışık ("kargo hızlı ama ürün bozuk") ve alaycı metinler nasıl etiketlenecek? Bir öneri seç ve gerekçelendir.
2. Veri: Veri nereden gelecek, nasıl etiketlenecek, etiket kalitesi nasıl ölçülecek? Sınıf dengesizliği, yinelenen metinler ve kişisel veriler nasıl ele alınacak?
3. Modelleme: Basit bir temel modelle başla (ör. TF-IDF + lojistik regresyon), sonra dile uygun önceden eğitilmiş bir modelin ince ayarına geç. Karmaşık modelin ek maliyetine değdiğine hangi ölçüte göre karar verilecek?
4. Değerlendirme: Hangi metrik, neden? Yalnızca doğruluğa (accuracy) dayanma; yanlış pozitif ve yanlış negatifin projenin amacı açısından bedelini tartış. Eğitim, doğrulama ve test ayrımını veri sızıntısını önleyecek biçimde tanımla. Hata analizini ayrı bir adım olarak planla.
5. Kullanıma alma: Model nasıl sunulacak, düşük güvenli tahminlere ne olacak, performans düşüşü nasıl fark edilecek?
6. Riskler: Bu projeye özgü en olası 3-5 risk, erken belirtisi ve önlemi.

## Kurallar
- Her önerini projenin süresine, ekibine ve bütçesine göre yap. Süreye sığmayan işleri "Kapsam dışı" başlığında belirt.
- Seçenekleri sıralayıp bırakma; birini öner ve nedenini bir iki cümleyle açıkla.
- Var olduğundan emin olmadığın veri seti veya model adı verme. Verdiğin her ad için lisansın ve güncelliğin kontrol edilmesi gerektiğini belirt.
- Başarı oranı vaat etme. Hedef metrikleri, temel modelin sonucuna göre netleşecek başlangıç hedefleri olarak yaz.

## Biçim
- Türkçe, Markdown, 900-1200 kelime. Teknik terimlerin İngilizcesini ilk geçişte parantez içinde ver.
- En başta 3-4 cümlelik özet: ne yapılacak, hangi yaklaşımla, ne kadar sürede.
- Takvimi tablo olarak ver: hafta, yapılacak iş, somut çıktı, sonraki aşamaya geçme ölçütü.
- Diğer bölümlerde gerekçeleri düz paragrafla anlat, maddeleri yalnızca gerçek listeler için kullan.
- En sonda "İlk 3 gün" başlığıyla hemen başlanabilecek adımları yaz.

Kod yazma; yalnızca planı ver.
```
