Model ve sürüm: Grok (Hızlı)

## Veri

Hazır bir veri seti kullan. Türkçe için “Turkish Sentiment” veya “Hepsiburada yorumları” gibi etiketli veri setlerini tercih et. En az 5.000 örnek olsun ve olumlu-olumsuz sayıları mümkün olduğunca dengeli olsun. Veriyi %80 eğitim, %20 test olarak ayır.

## Hazırlık

Metinleri temizle: Tüm harfleri küçült, noktalama işaretlerini ve sayıları sil, gereksiz kelimeleri (stop-word) çıkar. Türkçe için kök bulma (stemming) uygula. Sonra tokenizasyon yap: Metni kelimelere ayır. Bu kelimeleri sayılara çevirmek için TF-IDF yöntemini kullan. TF-IDF, her kelimenin metindeki önemini sayısal olarak gösterir ve yeni başlayanlar için yeterince güçlüdür.

## Algoritma

Lojistik Regresyon seç. Neden? Yeni başlayanlar için en uygun modeldir. Anlaması ve eğitmesi kolaydır, hızlı çalışır, az veri ile bile iyi sonuç verir ve hangi kelimelerin olumlu veya olumsuz etkiye sahip olduğunu gösterir. Karmaşık modeller (derin öğrenme) daha fazla veri, zaman ve bilgi ister. Bu yüzden ilk projede Lojistik Regresyon + TF-IDF kombinasyonu en mantıklı tercihtir.

## Metrik

Modeli değerlendirirken sadece doğruluk (accuracy) yetmez. Precision, Recall ve özellikle F1-Score’a bak. F1-Score, dengesiz veri durumunda daha güvenilir bilgi verir. Ayrıca karışıklık matrisini (confusion matrix) inceleyerek modelin hangi tür hatalar yaptığını gör.
