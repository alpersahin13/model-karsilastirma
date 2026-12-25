Model ve sürüm: Claude Opus 5.6 (Orta)

# Veri

* Kaynak: Türkçe için etiketli ürün veya film yorumları uygundur. Kaggle ve Hugging Face'te hazır setler bulabilirsin.
* Miktar: Birkaç bin örnek başlangıç için yeterlidir.
* Etiket: 1 = olumlu, 0 = olumsuz. Yıldızlı yorumlarda 4-5'i olumlu, 1-2'yi olumsuz say, 3'ü çıkar.
* Denge: Sınıf oranına bak. Yorumların %90'ı olumluysa model hep "olumlu" demeye yönelebilir.
* Bölme: %80 eğitim, %20 test ayır (`stratify=y` ile). Test setine en sona kadar dokunma.

# Hazırlık

## Temizleme

1. Boş ve yinelenen yorumları bölmeden önce sil.
2. HTML etiketlerini ve bağlantıları kaldır.
3. Küçük harfe çevir. Python'da `"I".lower()` sonucu `i` olur, bu yüzden önce `I→ı`, `İ→i` değişimini yap.
4. "değil", "yok", "hiç" gibi kelimeleri silme. "İyi değil" ifadesinden "değil" çıkarsa anlam tersine döner.

## Tokenizasyon

Metni modelin işleyeceği parçalara ayırmaktır: "kargo çok hızlı" → `["kargo", "çok", "hızlı"]`. Ardından TF-IDF bu parçaları sayıya çevirir. Bir yorumda sık, genelde seyrek geçen kelimeler yüksek ağırlık alır.

`ngram_range=(1,2)` kullan. Böylece "iyi değil" gibi ikililer de tek özellik olur. TF-IDF'i yalnızca eğitim verisine uydur, yoksa test bilgisi modele sızar. Aşağıdaki pipeline bunu kendiliğinden yapar.

# Algoritma

Seçim: Lojistik Regresyon

* Veriye uygun: TF-IDF binlerce seyrek sütun üretir, doğrusal modeller bu yapıda iyi çalışır.
* Hızlı: Sıradan bir bilgisayarda genellikle saniyeler içinde eğitilir, bol deneme yaparsın.
* Açıklanabilir: Hangi kelimenin sonucu ne yöne çektiğini katsayılardan görürsün.

Naive Bayes de iyi bir başlangıçtır, ancak kelimeleri birbirinden bağımsız varsayar. BERT genellikle daha başarılıdır, fakat daha çok donanım ve bilgi ister. Onu ikinci aşamaya bırak. Bu modelin zayıf noktası ise ironi ve uzun bağlamdır.

```python
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), min_df=2),
    LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)
```

# Metrik

Ana metrik: Makro F1. İki sınıfa eşit ağırlık verir, bu yüzden dengesiz veride doğruluktan daha güvenilirdir.

* Kesinlik: "Olumsuz" dediklerimin kaçı gerçekten olumsuz?
* Duyarlılık: Gerçek olumsuzların kaçını yakaladım?

`classification_report` hepsini tek tabloda verir. Sonucu, hep çoğunluk sınıfını söyleyen `DummyClassifier` ile karşılaştır. Sonra yanlış tahminlerden 20 tanesini oku, sonraki iyileştirmeyi genellikle orada bulursun.
