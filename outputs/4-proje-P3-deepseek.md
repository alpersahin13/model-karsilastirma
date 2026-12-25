Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

## Veri

* Olumlu/olumsuz etiketli Türkçe metin topla; mümkünse birkaç bin örnek ve dengeli sınıflar kullan. Kaynak olarak ürün yorumları, tweet’ler veya açık veri setleri uygun.
* Etiket gürültüsünü azalt; veriyi stratified olarak train/validation/test (%70/15/15) ayır. Test setini en sona sakla.

## Hazırlık

* Temizleme: HTML, URL, kullanıcı adı ve fazla boşlukları kaldır; küçük harfe çevir (Türkçe İ/ı dönüşümüne dikkat). Noktalama ve sayıları sadeleştir. Emoji anlam taşıyorsa sözcüğe çevir.
* Stopword kullanırken dikkatli ol: “değil”, “yok” gibi olumsuzluk bildiren kelimeler silinmemeli.
* Tokenizasyon: Metni kelime veya alt kelime birimlerine ayır; başlangıçta basit kelime tokenizer yeterli. İsteğe bağlı kök bulma/lemmatizasyon uygula.
* TF-IDF ile vektöre çevir; unigram+bigram kullan. Vectorizer yalnızca train verisinde fit edilmeli.

## Algoritma

* Başlangıç için TF-IDF + Lojistik Regresyon seçerim. Gerekçe: hızlıdır, az ayar gerektirir, yüksek boyutlu seyrek metinlerde iyi çalışır, olasılık çıktısı verir ve katsayıları yorumlanabilir.
* Naive Bayes hızlı bir alternatiftir; BERT gibi modeller veri ve donanım hazır olunca denenebilir. Sınıf dengesizse `class_weight='balanced'` kullan.

## Metrik

* Doğruluk tek başına yeterli değildir. Precision, recall, F1 ve karmaşıklık matrisini raporla; dengesizlik varsa makro-F1’e bak.
* 5 katlı çapraz doğrulama ile model seç, test setinde son değerlendirmeyi yap. Hatalı örnekleri inceleyerek temizleme ve özellikleri iyileştir.
