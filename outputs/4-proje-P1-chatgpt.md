Model ve sürüm: ChatGPT 6 Luna (Yüksek)

## Özet

20.000 Türkçe e-ticaret yorumundan, destek ekibine iletilmesi gereken olumsuz yorumları belirleyen bir sınıflandırıcı geliştirilecek. Önce yıldız puanlarını dikkatle kullanıp TF-IDF ve lojistik regresyonla temel model kurulacak; yeterli zaman kalırsa Türkçe metin için önceden eğitilmiş bir model ince ayar yapılarak karşılaştırılacak. Altı hafta boyunca haftada 10 saat çalışılarak değerlendirilmiş bir model ve metin, etiket, güven skoru döndüren basit bir API hazırlanacak. Başarı, yanlış olumsuzları ve destek ekibine düşen iş yükünü de hesaba katan ölçütlerle belirlenecek.

## Varsayımlar

- Yorum metinleri ve yıldız puanları kullanılabilir; varsa yorum tarihleri de alınabilir. Kimlik, sipariş numarası gibi alanlar model girdisi olmayacak.
- Destek ekibinin kapasitesi henüz bilinmediğinden, başlangıçta olumsuz tahminlerde en az %70 kesinlik ve olumsuzların en az %85’ini yakalama hedefi varsayımsal başlangıç noktalarıdır. Temel modelin sonuçları ve ekibin inceleyebileceği yorum hacmi görüldükten sonra bu hedefler güncellenecek.
- Bir kişilik ekipte etiketleme için ikinci bir uzman bulunmadığı varsayılmıştır. Bu nedenle etiket kılavuzu, tekrar etiketleme ve hata incelemesiyle tutarlılık takip edilecek.
- Üç yıldızlı yorumlar otomatik olarak olumlu ya da olumsuz kabul edilmeyecek; eğitim ve değerlendirme için ayrıca etiketlenecek.

## Problem tanımı ve etiketleme

Modelin hedefi, “olumlu” ve “olumsuz” ayrımından çok destek ekibine yönlendirme kararını tutarlı biçimde vermektir. İkili etiketleri operasyonel tanımlayın: olumsuz, yorumda ürün, teslimat, iade veya hizmetle ilgili açık bir sorun ya da memnuniyetsizlik varsa; olumlu, böyle bir sorun yoksa. Böylece nötr yorumlar “olumlu” sınıfına girer; API etiketi “olumlu” olsa bile bu, yorumun övgü içerdiğini iddia etmez.

Karışık yorumlarda (“kargo hızlı ama ürün bozuk”) somut ve destek gerektiren şikâyet varsa olumsuz etiket verin. Alaycı yorumlarda kelimelerin tek başına görünüşünü değil, yorumun ima ettiği memnuniyetsizliği esas alın; “harika, ürün ilk günde bozuldu” olumsuzdur. İlk hafta kısa bir etiketleme kılavuzu ve her kural için örnekler hazırlayın. Tereddütlü yorumlar için “kararsız” notu tutun; bunları gelişigüzel etiketlemek yerine ikinci gözle gözden geçirin.

## Veri ve etiket kalitesi

Veriyi mevcut 20.000 yorumdan alın; önce boş, bozuk kodlamalı ve yinelenen kayıtları belirleyin. Birbirinin aynısı veya çok benzer yorumları tekilleştirin ya da aynı grupta tutun. Aynı metnin eğitimde ve testte bulunması, modelin yeni yorumları anladığından daha iyi görünmesine yol açabilir. Yıldız puanlarını başlangıç etiketi olarak kullanın: 1–2 yıldız olumsuz, 4–5 yıldız olumlu. Bu etiketleri kesin doğru saymayın; puanla metin çelişebilir. Üç yıldızlıları ve çelişkili görünen örnekleri elle etiketleyin.

Zaman uygunsa puan gruplarına ve metin türlerine yayılmış yaklaşık 1.000 yorumdan oluşan elle gözden geçirilmiş bir küme hazırlayın; bunun bir bölümünü doğrulama ve testte kullanın. Tek kişi etiketlediği için kalite ölçümünde rastgele seçilmiş örneklerin %10’unu birkaç gün sonra, önceki etiketi görmeden yeniden etiketleyin. Bu iki etiket arasındaki uyumu kaydedin; uyumsuzluklar özellikle karışık, alaycı ve nötr örneklerde yoğunlaşıyorsa kılavuzu düzeltin ve ilgili örnekleri tekrar değerlendirin.

Sınıf dağılımını önce yıldız gruplarında, sonra elle etiketlenen örneklerde sayın. Azınlık sınıfı küçükse eğitim verisinde sınıf ağırlığı kullanın; test kümesinin doğal dağılımını koruyun. Kişisel veri olabilecek ad, telefon, adres ve sipariş numaralarını model girdisinden önce maskeleyin. Saklama ve erişim kurallarını veri sahibi kurumla doğrulayın; bu kurallar belli değilse kişisel bilgi içeren kayıtları çalışma kopyasına almayın.

## Modelleme ve değerlendirme

Temel model olarak TF-IDF (terim sıklığı–ters belge sıklığı) özellikleriyle lojistik regresyon kullanın. Bu yaklaşım hızlı, dizüstü bilgisayarda çalışabilir ve hangi kelimelerin tahminleri etkilediğini incelemeye elverişlidir. Özellik ayarlarını ve sınıf ağırlıklarını doğrulama kümesinde karşılaştırın; test kümesine bakarak ayar seçmeyin.

Ardından, ücretsiz Colab’da Türkçe metin için uygun, önceden eğitilmiş bir modelin ince ayarını deneyin. Model veya veri seti adı seçmeden önce lisansını, ticari kullanım koşullarını ve güncelliğini kontrol edin. İnce ayar, temel modele göre olumsuzları daha iyi yakalıyor ve aynı yakalama oranında destek ekibine giden yanlış alarmları azaltıyorsa ek maliyete değer. Karşılaştırmayı doğrulama kümesinde yapın: örneğin başlangıç hedefi, aynı kesinlik düzeyinde olumsuz yakalamada en az 3 yüzde puan artış ya da aynı yakalama düzeyinde belirgin daha az yanlış alarm olabilir. İşletim ve gecikme maliyeti de bu kazanımı haklı çıkarmalıdır.

Veriyi yinelenen metin gruplarını bölmeden, yaklaşık %70 eğitim, %15 doğrulama ve %15 test olarak ayırın; tarih bilgisi varsa son dönemi test için ayırmak gerçek kullanım değişimini daha iyi yansıtır. Ön işleme ve özellik seçimini yalnızca eğitim verisinde öğrenin. Birincil ölçüt olumsuz sınıfın duyarlılığı (recall) olsun; çünkü kaçırılan şikâyet destek ekibine ulaşmaz. Kesinliği (precision) de izleyin; düşük kesinlik ekibin gereksiz yorumları incelemesine neden olur. Kesinlik-duyarlılık eğrisi (precision-recall curve) üzerinden doğrulama kümesinde eşik seçin. Doğruluk (accuracy) tek başına yanıltıcıdır: sınıflar dengesizse çoğunluk sınıfını tahmin eden model başarılı görünebilir. Hedef eşikleri temel model sonucuna ve destek kapasitesine göre netleştirin; garanti olarak sunmayın.

Test kümesini yalnızca seçilen son model ve eşik için bir kez kullanın. Ayrı hata analizinde yanlış negatifleri ve yanlış pozitifleri örnekleyip nedenlerini nötr/karışık anlatım, alay, yazım hatası, ürün türü ve puan-metnin çelişmesi gibi başlıklarda inceleyin. Bu incelemeden çıkan düzeltmeleri test kümesine göre değil, sonraki eğitim sürümüne uygulayın.

## Kullanıma alma ve riskler

API, metin alıp etiket, olumsuz olasılığı ve güven skoru döndürsün. Güven skoru, modelin kendi tahminindeki eminlik derecesidir; doğruluk garantisi değildir. Doğrulamada belirlenen düşük güven eşiğinin altındaki yorumları otomatik kapatmak yerine “manuel inceleme” kuyruğuna verin. Model sürümünü ve eşik değerini kaydedin; kişisel metni loglarda tutmayın. Haftalık olarak örneklenen tahminleri insan kararıyla karşılaştırın, olumsuz oranı ve düşük güven oranındaki değişimleri izleyin. Yanlış negatifler veya sınıf dağılımı belirgin biçimde artarsa eşiği ve yeni yorumlardaki örnek etiketleri gözden geçirin.

| Hafta | Yapılacak iş | Somut çıktı | Sonraki aşamaya geçme ölçütü |
|---|---|---|---|
| 1 | Veri envanteri, etiket tanımları, gizlilik kontrolü; 100 örnekle kılavuzu deneme | Veri özeti ve etiketleme kılavuzu | Nötr, karışık ve alaycı örnekler için uygulanabilir karar kuralları |
| 2 | Veriyi temizleme, tekilleştirme, puan etiketlerini çıkarma; örnek elle etiketleme | Temiz veri ve etiketli alt küme | Sınıf dağılımı ve tekrar etiketleme uyumu raporlanmış |
| 3 | Grup veya tarih gözeten veri ayrımı; TF-IDF ve lojistik regresyon temel modeli | Temel model ve doğrulama ölçümleri | Test kümesi kilitli; eşik seçimi doğrulama verisinde yapılabilir |
| 4 | Hata analizi; eşik ve sınıf ağırlığı ayarı | Hata örnekleri ve aday temel model | Yanlış negatif/pozitiflerin başlıca nedenleri belirlenmiş |
| 5 | Uygun lisanslı Türkçe model seçimi ve ince ayar denemesi; maliyet-kazanç karşılaştırması | Karşılaştırma tablosu ve seçilen model kararı | Temel modele göre ölçülebilir kazanım varsa ince ayarlı model seçilmiş |
| 6 | API, düşük güven yönlendirmesi, loglama ve kullanım notu | Çalışır API ve kısa devreye alma belgesi | Girdi-çıktı, hata yanıtı ve manuel inceleme yolu belirlenmiş |

En olası riskler şunlardır: puanların metinle uyuşmaması, çelişkili tahminlerin erken işaretidir; örnekleri elle etiketleyip puanları yalnızca başlangıç etiketi olarak kullanın. Yinelenen yorumların veri ayrımını bozması, test sonuçlarının beklenmedik biçimde çok iyi çıkmasıyla fark edilebilir; bölmeden önce benzer metinleri gruplayın. Alay ve karma şikâyetlerde etiket tutarsızlığı, tekrar etiketleme uyumunun düşük olmasıyla görünür; kılavuza örnek ekleyin. Kişisel verilerin taşınması, metinlerde kimlik veya iletişim bilgileri bulunmasıyla anlaşılır; maskeleme ve erişim kısıtlaması uygulayın. Zamanın ince ayar ve API’ye yetmemesi, dördüncü hafta sonunda temel model ve hata analizinin tamamlanmamış olmasıyla belirginleşir; önce temel model ve API kapsamını bitirin, ince ayarı yalnızca takvim elverirse tamamlayın.

## Kapsam dışı

Altı haftada sürekli model yeniden eğitimi, çok dilli destek, gelişmiş alay tespiti, insan geri bildirimini otomatik eğitim hattına bağlama ve yüksek erişilebilirlikli üretim altyapısı hedeflenmeyecek. Bunlar için daha fazla bakım zamanı ve operasyonel kaynak gerekir.

## İlk 3 gün

1. Gün: 20.000 kaydın alanlarını, yıldız dağılımını, tarih olup olmadığını ve kişisel veri risklerini çıkarın.
2. Gün: Olumlu/olumsuz karar kılavuzunu yazın; her sınır durum için birkaç örnek belirleyin.
3. Gün: Farklı puanlardan 100 yorumu elle etiketleyin, belirsiz örnekleri işaretleyin ve kılavuzu gözden geçirin.
