Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

# Proje Planı: Duygu Analizi (Sentiment Analysis)

## 1. Kapsamı ve başarı ölçütünü belirle

* Hangi metinler analiz edilecek? (ürün yorumu, sosyal medya, öğrenci geri bildirimi)
* Sınıflar: olumlu / olumsuz. Gerekirse sonra “nötr” eklenir.
* Başarı ölçütü: F1 skoru, precision, recall ve karmaşıklık matrisi.
* Çıktı: Kısa problem tanımı ve başarı hedefi.

## 2. Veri topla

* Kaynaklar: açık veri setleri, anketler, yorumlar, sosyal medya paylaşımları.
* Etik ve gizlilik kurallarına dikkat et; kişisel verileri temizle.
* Çıktı: Ham metin verisi ve veri kaynağı listesi.

## 3. Veriyi etiketle

* Her metne “olumlu” veya “olumsuz” etiketi ver.
* Etiketleme kurallarını yaz; tutarlılık için örnek kontrol yap.
* Çıktı: Etiketli veri seti.

## 4. Veriyi ön işle

* Küçük harfe çevir, noktalama ve gereksiz kelimeleri temizle.
* Emoji, kısaltma ve yazım hatalarını ele al.
* Çıktı: Temizlenmiş metinler.

## 5. Özellik çıkar

* Başlangıç için TF-IDF veya kelime sayımı kullan.
* Daha iyi sonuç için Türkçe dil modeli/embedding dene.
* Çıktı: Modelin kullanacağı sayısal özellikler.

## 6. Model seç ve eğit

* Basit modeller: Lojistik regresyon, Naive Bayes, SVM.
* Güçlü model: Türkçe BERT tabanlı model.
* Veriyi eğitim/doğrulama/test olarak ayır.
* Çıktı: Eğitilmiş model ve deney sonuçları.

## 7. Değerlendir

* Accuracy, precision, recall, F1 ve karmaşıklık matrisine bak.
* Sınıf dengesizliğini kontrol et; yanlış örnekleri incele.
* Çıktı: En iyi model ve hata analizi raporu.

## 8. Yayınla ve izle

* Modeli bir API veya basit arayüze bağla.
* Kullanıcı geri bildirimiyle yeni veri topla.
* Düzenli olarak yeniden eğit ve performansı izle.
* Çıktı: Çalışan demo ve bakım planı.

## Önerilen süre

1. hafta: Kapsam + veri toplama
2. hafta: Etiketleme + ön işleme
3. hafta: Model eğitimi + değerlendirme
4. hafta: Demo + rapor

## İlk sürüm için minimum hedef

* Küçük ama temiz bir veri seti
* Basit bir model
* F1 skoru raporu
* Çalışan bir demo

Bu plan, projeyi hem öğrenci seviyesinde hem de gerçek bir ürün geliştirme mantığında ilerletmek için uygundur.
