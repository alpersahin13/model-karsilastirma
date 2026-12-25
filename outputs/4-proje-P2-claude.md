Model ve sürüm: Claude Opus 5.6 (Orta)

# Türkçe Ürün Yorumlarında Duygu Sınıflandırma: 4 Haftalık Plan

## Özet

Ana veri kaynağı anonim bir anket. Bir haftada yeterli yoruma ulaşmak zor olduğundan, B planı ilk günden hazırlanır. B planına geçilirse anket yorumları, modelin görmediği kategorilerdeki test seti olur. Projenin ayırt edici yanı, etiket gürültüsünün ölçülmesi, sızıntısız veri ayrımı ve dürüst hata analizidir.

## Takvim

| Hafta | İşler (saat) | Somut çıktı | Geçiş ölçütü |
|---|---|---|---|
| 1 | Koşul, lisans ve KVKK kontrolü (2); anket ve pilot (3); dağıtım (3); B planı verisini inceleme (2); etiket kılavuzu ve 50 deneme (2) | Anket verisi, kaynak karar notu, kılavuz | 1.200 geçerli yorum varsa A, yoksa B |
| 2 | Temizlik, maskeleme, veri ayrımı (4); elle etiketleme (4,5); yıldız gürültüsü (1); temel model (2,5) | Dondurulmuş test seti, gürültü raporu, temel sonuç | Bölümler arasında ortak ürün veya kopya yok |
| 3 | BERTurk, 3 rastgele tohum (4,5); iki deney (4); 100 yorumu yeniden etiketleme (1); geliştirme setinde hata inceleme (2,5) | Deney tablosu, tutarlılık skoru | Nihai model yalnızca geliştirme setiyle seçildi |
| 4 | Nihai test (2); hata analizi (3,5); demo (2,5); README ve model kartı (3); sıfırdan çalıştırma (1) | Yayımlanmış depo ve demo | Temiz ortamda sonuçlar yeniden üretiliyor |

Her hafta 12, toplam 48 saattir.

## Kararlar

### 1. Veri kaynağı

Ana kaynak anket. Kullanım hakkını ve sınıf dengesini baştan belirleyebilirsin. Yazılı izin başkasının takvimine bağlıdır. Resmi API'ler ise satıcı hesabı gerektirebilir veya model eğitimini kısıtlayabilir. robots.txt'nin erişime izin vermesi, kullanım koşullarının da izin verdiği anlamına gelmez; bu yüzden kazıma yapma.

Ankette ürün adı, kategori, yıldız ve yorum iste. Ad, e-posta ve kullanıcı adı toplama, formun e-posta kaydını kapat. Katılımcıdan kendi cümleleriyle yazmasını, kişisel bilgi ve sağlık bilgisi vermemesini iste. Aydınlatma metnini, yayımlama iznini ve form hizmetinin veriyi yurt dışında saklayıp saklamadığını KVKK açısından kontrol et.

B planı: turkish-nlp-suite/vitamins-supplements-reviews. Ürün adı ve yıldız içerdiği için ürün bazında ayrım yapılabilir. Veri kartında CC BY-SA 4.0 lisansı ve yaklaşık 239 bin satır görünüyor, ancak içerik bir takviye mağazasından kazınmış. Lisans etiketi, mağazanın izin verdiğini kanıtlamaz. Lisansı, güncel durumu, mağazanın koşullarını ve yorumlardaki sağlık bilgilerini 1. haftada kontrol et. Sorun çıkarsa eldeki anket verisiyle küçük ölçekli bir çalışma yap ve kapsamı README'de açıkla. [huggingface.co](https://huggingface.co/datasets/turkish-nlp-suite/vitamins-supplements-reviews)

### 2. Veri miktarı

A planında hedef 1.500, alt sınır 1.200 yorum. Alt sınırda 400 test, 150 geliştirme ve 150 görülmemiş kategori yorumu ayrılınca eğitime yaklaşık 500 yorum kalır. Her katılımcıdan memnun kaldığı iki, kalmadığı iki ürün istenirse denge toplama sırasında kurulur; 1.200 yorum için yaklaşık 300 katılımcı gerekir. B planında eğitim için sınıf başına 6.000 yorum hedefle, alt sınır 2.000 olsun. Olumsuzlar bunun altında kalırsa tümünü al ve sınıf ağırlığı kullan.

### 3. Etiketleme

Eğitimde 1-2 yıldız olumsuz, 4-5 yıldız olumlu sayılır; 3 yıldız çıkarılır. Üç yıldızın yönü belirsizdir ve eğitime gürültü katar. Test setindeki 400 yorumu yıldızı görmeden elle etiketle: 160'ı 1-2, 80'i 3, 160'ı 4-5 yıldızlı olsun. 3 yıldızlılar yetmezse kalanı diğer iki gruba eşit dağıt.

Etiket, ürüne yönelik görüşü gösterir. "Ürün güzel ama kargo berbat" bu nedenle olumludur ve ayrıca "karışık" işareti alır. Ürünün kendisi hakkında dengeli övgü ve yergi varsa etiket "kararsız" olur; ikili metriğe girmez, ayrı raporlanır. Alaycı yorum, kastedilen anlama göre etiketlenir ve işaretlenir.

Gürültüyü, yıldız ile elle verilen etiketin uyuşmama oranı olarak her yıldız grubu için ayrı hesapla. Oran bir grupta %10'u aşarsa eğitimde yalnızca 1 ve 5 yıldızı kullan. Tutarlılık için en az 7 gün sonra 100 yorumu, eski etiketleri görmeden yeniden etiketle ve Cohen kappa hesapla. Değer 0,80'in altındaysa kılavuzu düzeltip sorunlu türleri yeniden etiketle. Bunun doğruluğu değil, yalnızca kendi tutarlılığını ölçtüğünü README'de belirt.

### 4. Veri ayrımı

Ayrımı yorum değil, grup düzeyinde yap. Böylece model ürünü veya yazarı ezberleyerek puan kazanamaz. Ürün adlarını normalleştir, boy ve aroma çeşitlerini birleştir. Birebir kopyaları sil, karakter n-gram benzerliğiyle bulunan yakın kopyaları aynı gruba koy. Benzerlik eşiğini 50 çifte bakarak seç. Ankette aynı katılımcının yorumları da rastgele bir numarayla aynı grupta kalsın.

### 5. Modelleme

Temel model, kelime ve 3-5 karakterlik n-gram'larla TF-IDF + lojistik regresyon. Karakter parçaları ekleri ve yazım hatalarını kısmen yakalar, bu da temel modeli ciddi bir rakip yapar. Ana model dbmdz/bert-base-turkish-cased. Model sayfasında MIT lisansı yazıyor; kullanmadan önce lisansı ve güncel durumu yine kontrol et. [huggingface.co](https://huggingface.co/dbmdz/bert-base-turkish-cased)

Kök bulma, otomatik yazım düzeltme ve etkisiz kelime silme uygulama; "değil" ve "-me/-ma" gibi sinyaller kaybolabilir. Yalnızca Unicode'u normalleştir, TF-IDF için I/İ dönüşümünü Türkçeye uygun yap, emojileri koru.

- Deney 1, bozulmuş yazım: Eğitim yorumlarının %25'ine "ğ→g" gibi dönüşümler ve yazım hataları ekle. Soru: Model, temiz metindeki başarısını kaybetmeden bozuk yazıma dayanıklı hale geliyor mu?
- Deney 2, öğrenme eğrisi: İki modeli verinin %10, %30 ve %100'üyle eğit. Soru: BERTurk'ün maliyeti hangi veri miktarında karşılığını veriyor?

### 6. Değerlendirme

Ana metrik makro-F1'dir, çünkü azınlıktaki olumsuz sınıfa eşit ağırlık verir. Yanında olumsuz sınıfın kesinliğini, duyarlılığını ve karışıklık matrisini raporla. Test seti dengeli örneklendiği için, B planında sonuçları veri setindeki yıldız dağılımına göre ağırlıklandırarak da ver.

Hedef, BERTurk'ün temel modeli makro-F1'de geçmesidir. Farkın %95 güven aralığını grup bazlı bootstrap ile hesapla. Aralık sıfırı içeriyorsa veya fark 2 puanın altındaysa "belirgin üstünlük gösterilemedi" yaz. Bu durumda hız ve boyut karşılaştırmasıyla temel modeli öner; bu da geçerli bir mühendislik sonucudur.

Hata analizinde olumsuzluk eki, alaycılık, karışık yorum ve çok kısa yorum (en fazla 3 kelime) gruplarını ayrı incele. Örnek sayısı 30'un altındaysa oran yerine hata sayısı ve örnek ver. Olumsuzluk için "beğendim/beğenmedim" gibi 40 karşıt çift yaz ve bunları ana skora katma.

Görülmemiş kategori testinde A planında bir anket kategorisini tamamen dışarıda tut. B planında takviye dışındaki yaklaşık 150 anket yorumunu elle etiketleyip kullan. B'de yazım ortamı da değiştiği için düşüşü yalnızca kategoriye bağlama.

### 7. Sunum

README sırası: sonuç ve demo bağlantısı, karşılaştırma tablosu, üç önemli hata örneği, veri ve etiket kalitesi, ayrım yöntemi, sınırlılıklar, çalıştırma adımları. Yönetici ilk ekranda hem sonucu hem de ona ne kadar güvenebileceğini görür.

Demo için Hugging Face Spaces üzerinde Gradio kullan; iki modelin tahminini yan yana göster, girilen metni kaydetme. Ücretsiz kullanım koşullarını önceden kontrol et. Model kartında amaç, veri, metrikler, zayıf türler ve uygun olmayan kullanımlar bulunsun.

Ham yorumları varsayılan olarak yayımlama. Ancak katılımcı izni veya lisans, kaynak sitenin koşulları ve kişisel veri taraması birlikte sorunsuzsa yayımla. Aksi halde veri seti bağlantısını ve sürümünü, indirme betiğini, satır kimlikleriyle ayrım ve etiket dosyalarını, uydurma örnekleri paylaş. Anket verisi yayımlanamıyorsa bu bölümün dışarıdan tekrarlanamayacağını açıkça yaz. Etiketlerin ve model ağırlıklarının lisansını da kontrol et.

## Kapsam dışı

- Yön bazlı duygu analizi (kargo, fiyat, kalite)
- Büyük dil modelleriyle karşılaştırma
- İkinci etiketleyici
- Kapsamlı hiperparametre araması
- Üretim ortamı izleme

## En büyük 3 risk

1. Anketin yetersiz kalması. Erken belirti: 4. günün sonunda 400'den az yorum. Önlem: B planını hemen hazırla, anketi 150 yorumluk kategori testine yönelt.
2. B planı verisinin kullanıma uygun çıkmaması. Erken belirti: Lisans ile kaynak sitenin koşullarının çelişmesi. Önlem: Kontrolü ilk gün yap, gerekirse veri sahibine yaz, belirsizlik sürerse küçük anket çalışmasına geç.
3. Test setinin güvenilmez olması. Erken belirti: Deneme etiketlerinde sık kararsızlık veya beklenmedik derecede yüksek skor. Önlem: Kılavuzu netleştir, kopya kontrolünü yinele, testi yalnızca nihai modellerle çalıştır.

## İlk 3 gün

1. gün (2 saat): B planı veri setinin ve BERTurk'ün lisansını, güncel durumunu ve kaynak koşullarını kontrol et. Bulguları tarihli bir karar notuna yaz.
2. gün (3 saat): Anketi ve aydınlatma metnini hazırla, 5 kişiyle dene, anlaşılmayan soruları düzelt.
3. gün (2 saat): Anketi dağıtmaya başla. Etiket kılavuzunun ilk sürümünü yaz, pilot yorumlarla sına ve belirsiz örnekleri kılavuza ekle.
