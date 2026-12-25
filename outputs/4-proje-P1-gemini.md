Model ve sürüm: Gemini Neon

> Not: Gemini cevabın içinde kaynak düğmeleri de gösterdi (scikit-learn, Hugging Face, KVKK Rehberi). Bunlar metinden çıkarıldı.

Bu proje, Türkçe e-ticaret müşteri yorumlarını olumlu ve olumsuz olarak sınıflandırıp olumsuzları destek ekibine yönlendiren basit bir API geliştirmeyi hedefler. Altı hafta boyunca haftada 10 saatlik (toplam 60 saat) tek kişilik planla önce TF-IDF ve lojistik regresyonla hızlı bir temel model kurulacak, ardından ücretsiz Colab'de Türkçe önceden eğitilmiş bir Transformer modeli ince ayarlanıp karşılaştırılacaktır. Kazanan model güven skoru kalibrasyonu ve düşük güvenli tahmin akışıyla birlikte API olarak teslim edilecektir.

## Varsayımlar

- Veri yapısı: 20.000 yorum şirkete ait CSV dosyasındadır; metin ve 1–5 yıldız yanında tarih ile ürün kimliği içerdiği varsayılır.
- Sınıf dağılımı: 4–5 yıldızlı yorumların 1–2 yıldızlılardan belirgin şekilde fazla olduğu kabul edilir.
- Trafik ve yük: API başlangıçta günde birkaç yüz ila birkaç bin yorum işleyecek düşük hacimde çalışacaktır.
- Kısıtlı ekip desteği: Tek kişi çalışsa da 1. ve 4. haftada bir destek çalışanından toplam 2–3 saat etiket ve hata doğrulaması alınabilir.
- Güvenlik: Yorumlar ücretsiz Colab'e aktarılmadan önce kişisel verilerden (personally identifiable information) yerelde arındırılacaktır.

## 6 Haftalık Takvim

| Hafta | Yapılacak iş | Somut çıktı | Sonraki aşamaya geçme ölçütü |
|---|---|---|---|
| 1 | Veri keşfi, temizlik, tekilleştirme, kılavuz ve elle kontrol | Temiz veri, kılavuz ve 300 elle incelenmiş yorum | Kişisel veri yok, tekrarlar temiz, gürültü ölçüldü |
| 2 | Sızıntısız ayrım, TF-IDF + lojistik regresyon temel modeli (baseline) | Ayrılmış setler, temel skor, ilk hata raporu | Doğrulama metrikleri ve çıkarım hızı kayıtlı |
| 3 | Ücretsiz Colab'de Türkçe model ince ayarı (fine-tuning) ve kıyas | Model kontrol noktaları (checkpoint), kıyas tablosu | Geçiş ölçütü sağlandı veya temel model seçildi |
| 4 | Kalibrasyon, karar eşiği ayarı, hata analizi ve tek test ölçümü | Final model, eşik tablosu, test raporu | Test sonucu raporlandı, kaçırma riski kabul edilebilir |
| 5 | FastAPI servisi, kapsayıcılaştırma (containerization) ve düşük güven akışı | Çalışan API, istek-yanıt şeması, test çıktısı | API etiket, güven skoru ve yönlendirmeyi hatasız verir |
| 6 | Günlükleme (logging), izleme planı ve devir dokümanı | Kullanım kılavuzu, izleme şablonu, teslim paketi | API teslim edildi, geri bildirim döngüsü tanımlandı |

## 1. Problem Tanımı

Mutsuz müşteriyi kaçırmamak öncelik olduğundan problem, olumsuz sınıfın pozitif hedef sayıldığı ikili sınıflandırma (binary classification) olarak kurulur. Karışık yorumlarda ("kargo hızlı ama ürün bozuk") öneri doğrudan olumsuz etiketlemektir; çözülmeyen ürün sorunu övgüden çok daha maliyetlidir. Alaycı yorumlar da ("harika hizmet, iki haftada gelmedi") gerçek deneyimi yansıttığı için olumsuz sayılır. Nötr ya da 3 yıldızlı yorumlar eğitimden çıkarılmalıdır; 60 saatte üçüncü sınıfı öğrenmek veriyi böler ve belirsizliği büyütür. Üç yıldızlı metinler çalışma zamanında düşük güven bandına düşerek insan incelemesine aktarılır.

## 2. Veri

Harici veri seti e-ticaret dilinden sapma riski taşıdığından tek kaynak eldeki 20.000 yorumdur. 1–2 yıldız olumsuz, 4–5 yıldız olumlu etiketlenir ve 3 yıldızlılar ayrılır; ardından rastgele 300 yorum elle okunup etiket gürültüsü (label noise) ölçülür. 100 yorumluk alt küme bir destek çalışanıyla bağımsız etiketlenirse değerlendiriciler arası uyum (inter-annotator agreement) Cohen kappa skoruyla hesaplanır; 0,8 üzeri genellikle iyi uyum sayılır, düşük çıkarsa kılavuz revize edilir. İkinci kişi yoksa aynı 100 yorum bir hafta arayla tekrar etiketlenip tutarlılık ölçülür.

Sınıf dengesizliği (class imbalance) için veri silmek yerine sınıf ağırlıklandırma (class weighting) kullanılır; böylece azınlık olumsuz örneklerden bilgi kaybedilmez. Normalize edilmiş birebir yinelemeli metinler (duplicate texts) ayrımdan önce silinir. 6698 sayılı KVKK uyarınca ad, telefon, e-posta, adres ve sipariş numaraları yerel bilgisayarda maskelenmeden Colab'e yüklenmez; maskelemenin tam anonimleştirme anlamına gelmediği unutulmamalıdır.

## 3. Modelleme

İlk çözüm, Türkçe olumsuzluk eklerini ve kelime kalıplarını yakalayabilen kelime/karakter n-gram özellikli TF-IDF ve lojistik regresyondur. Dizüstü bilgisayarda hızla eğitilir ve düşük bellekle sunulur. İkinci aşamada ücretsiz Colab'de önceden eğitilmiş model (pretrained model) olarak dbmdz/distilbert-base-turkish-cased seçilmelidir; MIT lisanslı, ~68,1 milyon parametreli ve ~273 MB ağırlıklı bu model, daha büyük dbmdz/bert-base-turkish-cased (MIT) modelinden hızlı eğitilir ve ücretsiz GPU kesinti riskini azaltır. Çoğu yorum 1–3 cümle olduğundan düşük belirteç (token) sınırı eğitimi daha da hızlandırır. Kullanımdan önce iki modelin de Hugging Face üzerindeki güncel lisansı ve sürüm tarihi ayrıca kontrol edilmelidir. Karmaşık modele geçmek için doğrulama kümesinde olumsuz duyarlılık ve Macro-F1'de anlamlı iyileşme (başlangıç hedefi +0,04 puan), makul çıkarım gecikmesi (inference latency) ve dağıtım belleğine sığma koşulları birlikte aranır.

## 4. Değerlendirme

Dengesiz veride yalnızca doğruluk (accuracy) yanıltıcıdır; olumlular %85'se sürekli olumlu diyen model %85 doğruluk alır ama şikâyet yakalamaz. Olumsuz sınıf pozitif tanımlandığında yanlış negatif (false negative), mutsuz müşterinin desteğe ulaşmaması demektir; yanlış pozitif (false positive) ise destek ekibine ek inceleme yükü getirir. Bu nedenle olumsuz sınıf duyarlılığı (recall), Macro-F1 ve yanlış alarmları izlemek için olumsuz keskinlik (precision) esas alınır; net hedefler temel modelin ilk sonucuna göre belirlenir.

Veri sızıntısını (data leakage) önlemek için tekilleştirmeden sonra tarih varsa zamana göre (%70 eğitim, %15 doğrulama, %15 test), yoksa müşteri/ürün kimliğine göre grup bazlı katmanlı ayrım (stratified split) yapılır. TF-IDF, sınıf ağırlıkları ve karar eşiği (decision threshold) yalnızca eğitim-doğrulamada ayarlanır; teste tek kez bakılır. Ayrı hata analizi (error analysis) adımında doğrulama karışıklık matrisindeki (confusion matrix) en az 100 hata alaycılık, karışık cümle, yazım hatası ve hatalı yıldız etiketi olarak sınıflandırılır.

## 5. Kullanıma Alma

Model, doğrulama ve otomatik OpenAPI belgeleri sunan FastAPI ile Uvicorn üzerinden API olarak paketlenir. Güven skorunun (confidence score) gerçek olasılığı yansıtması için doğrulama kümesinde olasılık kalibrasyonu (probability calibration) uygulanır; temel model için sigmoid, Transformer için sıcaklık ölçekleme (temperature scaling) uygundur. API üçlü yönlendirme döndürür: yüksek güvenli olumsuzlar doğrudan desteğe, orta/düşük güven bandı insan incelemesine (human-in-the-loop), yüksek güvenli olumlular arşive gider. TF-IDF modeli Render ücretsiz katmanında (750 saat/ay, 512 MB RAM, 15 dk hareketsizlikte uyuma) denenebilir; Transformer ise bellek sınırı nedeniyle yerelde/şirket sunucusunda Docker'la çalıştırılır. Hugging Face Spaces'te CPU tabanlı Docker alanları artık ücretli plan ister. Veri kayması (data drift), haftalık güven dağılımı, belirsiz oranı ve destek ekibinin işaretlediği yanlış alarm artışlarıyla izlenir.

## 6. Riskler

| Risk | Erken belirti | Önlem |
|---|---|---|
| Etiket gürültüsü (yıldız–metin çelişkisi) | 1. haftada 1–2 yıldızlı övgü artışı | Kılavuzu netleştir, doğrulama/testi elle temizle |
| Colab kesintisi | GPU atanmaması, oturum kapanması | Her dönem sonunda Drive'a kayıt, küçük yığın boyutu (batch size) |
| Bellek/gecikme aşımı | Demo ortamında çökme veya yavaş yanıt | Önce TF-IDF yayınla, bellek ölçmeden geçme |
| Aşırı öğrenme (overfitting) | Eğitim skoru artarken doğrulamanın durması | Erken durdurma (early stopping), doğrulamada eşik ayarı |
| Alaycılık ve karışık metin kaçması | Yanlış negatiflerin bu grupta birikmesi | Hata oranını izle, düşük güven bandını geniş tut |

## Kapsam Dışı

- Boyut bazlı analiz (kargo, fiyat, ürün ayrı puanlama)
- Türkçe dışı diller, görsel veya sesli yorumlar
- Tam otomatik yeniden eğitim (MLOps) ve canlı pano
- Yüksek trafikli bulut ölçeklendirme ve CRM entegrasyonu
- Harici veri satın alma veya binlerce sıfırdan manuel etiket

## İlk 3 Gün

1. Gün: Proje klasörünü kurun; 20.000 yorumluk CSV'de sütun, boş satır, tarih ve yıldız dağılımını inceleyip 3 yıldızlıları ayırın.
2. Gün: Kişisel veri maskeleme ve yinelemeli metin temizliğini çalıştırın; rastgele 300 yorumu çıkarıp kısa kılavuzla elle denetlemeye başlayın.
3. Gün: Etiket gürültüsü oranını hesaplayın, sızıntısız eğitim/doğrulama/test ayrımını kilitleyip temel model dosyalarını dondurun.
