Model ve sürüm: ChatGPT 6 Luna (Yüksek)

## Veri

Olumlu ve olumsuz etiketleri bulunan yorumlar veya kısa metinlerle başla. Her metin için tek bir etiket kullan. Veriyi eğitim ve test kümelerine ayır; test kümesini model eğitiminde kullanma.

## Hazırlık

Metinleri küçük harfe çevir, gereksiz boşlukları ve HTML etiketlerini temizle. Noktalama işaretlerini ihtiyaca göre kaldır; ancak “değil” gibi anlamı tersine çevirebilen sözcükleri silme. Metni token’lara, yani sözcük parçalarına ayır. Ardından sözcükleri sayısal özelliklere dönüştürmek için TF-IDF kullan. Çok sık görülen ama ayırt edici olmayan sözcükleri azaltmaya yardımcı olur.

## Algoritma

Başlangıç için lojistik regresyon seç. TF-IDF ile oluşturulan metin özelliklerinde hızlı çalışır, kurulumu kolaydır ve olumlu/olumsuz sınıflandırmaya uygundur. Ayrıca hangi sözcüklerin tahmini hangi yönde etkilediğini inceleyebilirsin. Bu, ilk modelin davranışını anlamayı kolaylaştırır.

## Metrik

Önce doğruluğu (accuracy) ölç: tüm tahminlerin ne kadarının doğru olduğunu gösterir. Sınıflar dengesizse, yalnızca doğruluğa güvenme; olumlu ve olumsuz sınıflar için precision, recall ve F1 değerlerine de bak. Dört başlık tamam; yanıt 400 kelimenin altında.
