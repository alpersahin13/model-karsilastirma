Model ve sürüm: Gemini Neon

## Veri

Her satırda bir metin ve yanında etiketi (örneğin `1` olumlu, `0` olumsuz) bulunan ürün veya film yorumlarıyla başla. İki kurala dikkat et: sınıfların dengeli olması (örneğin %50 olumlu, %50 olumsuz) işini kolaylaştırır ve herhangi bir işlem yapmadan önce veriyi genelde %80 eğitim, %20 test olarak ayırmalısın. Test verisini sona saklamak, modelin ezberleyip ezberlemediğini görmeni sağlar.

## Hazırlık

Bilgisayar ham metni doğrudan anlamaz; bu yüzden veriyi sırayla işleyelim:

1. Metin temizleme: Tüm harfleri küçült; gereksiz HTML etiketlerini, bağlantıları (URL), fazla boşlukları ve anlam taşımayan noktalama işaretlerini sil. Türkçe çalışırken değil, yok, hiç gibi olumsuzluk kelimelerini silmekten kaçın; bunlar cümlenin duygusunu tersine çevirir.
2. Tokenizasyon: Temizlenmiş cümleleri token adı verilen küçük parçalara (çoğunlukla kelimelere) böl. Örneğin, "ürün harika değil" cümlesi `["ürün", "harika", "değil"]` listesine dönüşür. İstersen ve, ile, bir gibi dolgu kelimelerini çıkarabilirsin.
3. Sayılaştırma: Kelimeleri sayılara çevirmek için TF-IDF kullan; bu yöntem bir kelimenin metindeki sıklığını ve tüm veri setindeki ayırt ediciliğini ölçer. "harika değil" gibi kalıpları yakalamak için ikili kelime gruplarını (bigram) da ekleyebilirsin. Unutma, TF-IDF'i yalnızca eğitim verisinde öğrenip test verisine uygula; böylece veri sızıntısını önlersin.

## Algoritma

Başlangıç için Lojistik Regresyon seçmeni öneririm. Bunun dört net nedeni var:

* Güçlü başlangıç: TF-IDF ile birleştiğinde kısa metinlerde çoğu zaman şaşırtıcı derecede iyi sonuç verir.
* Yorumlanabilir: Hangi kelimenin olumlu, hangisinin olumsuz puana katkı yaptığını doğrudan görebilirsin; bu da hatayı anlamayı kolaylaştırır.
* Hızlı ve hafif: Derin öğrenme modelleri gibi büyük veri veya güçlü ekran kartı gerektirmez; standart bir bilgisayarda genellikle saniyeler içinde eğitilir.
* Öğretici: Temel kavramları sağlamlaştırır; ileride daha karmaşık modellere geçtiğinde kıyaslayabileceğin bir referans (baseline) sunar.

## Metrik

Sınıflar dengeliyse ilk olarak Doğruluk (Accuracy) oranına bak; yani doğru tahminlerin tüm tahminlere oranı. Sınıflar dengesizse doğruluk yanıltıcı olabilir; bu durumda F1-skoru (kesinlik ve duyarlılığın dengeli birleşimi) daha güvenilir bir ölçüdür.

Son olarak bir Karmaşıklık Matrisi çizdirip modelin hangi yorumlarda yanıldığını incele. Yanlış tahmin edilen birkaç örneği okumak, genellikle ironi veya olumsuzluk ekleri gibi veriyi nasıl geliştirebileceğini gösteren en hızlı öğretmendir.
