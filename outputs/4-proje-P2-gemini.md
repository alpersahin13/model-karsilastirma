Model ve sürüm: Gemini Neon

Bu plan, tek kişi ve haftada 12 saatlik tempoyla 48 saatte tamamlanacak bir Türkçe ikili ürün yorumu sınıflandırma portfolyo projesini tanımlar. Teknik bir yöneticinin birkaç dakikada görebilmesi için ağırlık yalnızca model eğitimine değil; veri kaynağı denetimine, etiket gürültüsüne, sızıntı önlemeye ve hata analizine verilir. Hedef sabit bir yüzde vaat etmek değil, ince ayarlı BERTurk modelinin temel modele göre anlamlı bir fark yaratıp yaratmadığını dürüstçe ortaya koymaktır. Lisans ve hukuk başlıklarında kesin hüküm verilmez; güncel koşullar proje başında doğrulanır.

| Hafta | İşler | Tahmini saat | Somut çıktı | Sonraki haftaya geçme ölçütü |
|---|---|---|---|---|
| 1 | Kullanım koşulları, robots.txt ve KVKK kontrolü; model ve B planı lisans doğrulaması; anonim Google Forms anketinin kurulup paylaşılması; hafta sonu kota kontrolü | 12 | docs/DATA_DECISIONS.md, ham veri kopyası, sınıf dağılımı | En az 2.000 dengeli, kişisel veriden arındırılmış ve kaynağı doğrulanmış yorum |
| 2 | Serbest metin gizlilik taraması; 200 rastgele eğitim örneğinde yıldız gürültüsü ölçümü; 400 test yorumunun elle etiketlenmesi; 72 saat sonra 100 örnekte kör tekrar etiketleme; grup ayrımı | 12 | docs/ANNOTATION_GUIDE.md, gürültü ve Cohen's kappa raporu, dondurulmuş bölünmeler | Cohen's kappa değerinin 0,80 üzeri olması ve bölmeler arası sıfır ürün veya kopya çakışması |
| 3 | TF-IDF + lojistik regresyon; ücretsiz bulut GPU'sunda BERTurk ince ayarı; ASCII ablasyonu ve DistilBERTurk deneyi; doğrulama eşik ve süre ölçümleri | 12 | 4 deney kaydı, doğrulama Macro-F1 ve çıkarım süresi tablosu, model ağırlıkları | Tüm koşuların aynı bölünmede tekrarlanabilir tamamlanması; test setine dokunulmamış olması |
| 4 | Test ve alan dışı kategori değerlendirmesi; 4 hata dilimi incelemesi; README.md, MODEL_CARD.md ve canlı demo kurulumu; yeniden yayımlama kontrolü | 12 | GitHub deposu, canlı demo bağlantısı, model kartı, hata raporu | Temiz ortam kurulumunun çalışması, sıfır kişisel veri ve erişilebilir demo |

## Teknik ve metodolojik kararlar

### 1. Veri kaynağı

Tek önerim, ad, e-posta veya kullanıcı adı istemeyen anonim bir Google Forms anketiyle ürün kategorisi, yıldız puanı ve yorum metni toplamaktır. Büyük pazaryeri API'leri çoğunlukla satıcı katalog ve sipariş entegrasyonuna yöneliktir, sitelerin kullanım koşulları otomatik tarama ve veri madenciliğini kısıtlayabilir, küçük işletmelerden yazılı izin almak ise bir haftaya sığmaz. Formdaki serbest metne yanlışlıkla kişisel bilgi yazılmasını önleyecek uyarı eklenmeli; 6698 sayılı KVKK kapsamında aydınlatma (Madde 10) ve anonimleştirme şartlarının kendi kurgun için geçerliliği kontrol edilmelidir. Birinci hafta sonunda alt sınıra ulaşılamazsa B planı olarak Hugging Face üzerindeki fthbrmnby/turkish_product_reviews veri setine (235.165 satır, ikili etiket, kartta CC-BY-SA-4.0 kayıtlı) geçilir; kullanmadan önce güncel lisans, kart koşulları ve orijinal kaynak izni doğrulanmalıdır.

### 2. Veri miktarı

Hedef 6.000 yorum (3.000 olumlu, 3.000 olumsuz), alt sınır 2.000 yorumdur (1.000 olumlu, 1.000 olumsuz). Alt sınırın altı BERTurk ince ayarında aşırı öğrenme ve hata analizinde yetersiz örnek riski yaratırken, 6.000 yorum ücretsiz bulut GPU sınırlarına sığar. Olumsuz yorumlar azınlıkta kaldığından ankette memnun kalınan ve kalınmayan ürünler için ayrı, dengeli kotalar kur; B planına geçilirse çoğunluk sınıfı alt örneklemeyle eşitle.

### 3. Etiketleme

Yıldız puanını yalnızca eğitim setinde zayıf etiket (1–2 olumsuz, 4–5 olumlu) say ve eğitimden rastgele seçilen 200 örneği yıldızsız elle etiketleyerek gürültüyü ölç. Üç yıldızlı yorumları sınıf sınırını bulandırdığı için çıkar; karışık yorumları ("ürün güzel ama kargo berbat") ana ürün deneyimine göre etiketleyip ayrı bir karışık bayrağıyla izle; alaycı yorumları gerçek niyete göre olumsuz etiketle. Test setini tamamen elle etiketlenmiş 400 yorum (200 olumlu, 200 olumsuz) yap; tek kişi olduğun için 100 örneği 72 saat sonra kör biçimde yeniden etiketleyip Cohen's kappa skorunu raporla ve 0,80 altındaysa yönergeyi netleştir.

### 4. Veri ayrımı

Rastgele bölme yerine ürün kimliği veya adı üzerinden gruplanmış StratifiedGroupKFold ile %70 eğitim, %15 doğrulama ve %15 test ayrımı kur; B planında ürün kimliği yoksa metin benzerliği kümelerini grup kimliği yap. Öncesinde normalleştirilmiş özetle birebir kopyaları sil, karakter n-gram Jaccard benzerliği yüksek (ör. 0,85 üzeri) yakın kopyaları aynı grupta tut. Böylece şablon yorumların veya aynı ürünün tekrarlı ifadelerinin test metriğini yapay şişirmesi önlenir.

### 5. Modelleme

Temel model olarak kelime (1, 2) ve karakter (3, 5) n-gramlı TF-IDF + lojistik regresyon, ana model olarak MIT lisanslı dbmdz/bert-base-turkish-cased (BERTurk, 32 bin sözlük, 110M parametre; güncel kart ve lisansı kontrol et) ince ayarını seç. Eklemeli yapıyı TF-IDF'te karakter n-gramları, BERTurk'te alt-kelime (WordPiece) parçalayıcısı yakalar. Yazım hataları ve ğ yerine g gibi yazımlar için ağır düzeltme yerine TF-IDF'te Türkçe duyarlı küçük harf, BERTurk'te ise harf duyarlılığını koruyarak yalnızca URL, HTML ve boşluk temizliği uygula. En fazla iki ek deney yap: Türkçe harfleri ASCII'ye çevirmeyi ham metinle kıyaslayan ablasyon ("Normalizasyon standart dışı yazımlarda dayanıklılık mı artırır, yoksa harf kaybı performansı mı düşürür?") ve MIT lisanslı 6 katmanlı dbmdz/distilbert-base-turkish-cased (lisans ve kartı kontrol et) karşılaştırması ("Hafif model, CPU hızına karşılık kabul edilebilir bir Macro-F1 kaybı sunuyor mu?").

### 6. Değerlendirme

Ana metrik Macro-F1'dir; sınıf dengesinin kaydığı dilimlerde doğruluk yanıltıcı olur, Macro-F1 ise iki sınıfın hatalarını eşit ağırlıklandırır (destek olarak PR-AUC, karışıklık matrisi ve bootstrap güven aralığı ver). Hedefi sabit bir oranla değil, BERTurk'ün temel modeli anlamlı farkla geçmesiyle tanımla; güven aralıkları çakışırsa hız, bellek ve yorumlanabilirlik nedeniyle "basit model daha uygun" bulgusu olarak sun. Hata analizinde olumsuzluk ekleri, alaycılık, karışık yorumlar ve beş kelimeden kısa yorumlar dilimlerinden örnekler göster; eğitimde hiç yer almayan bir ürün kategorisini (ör. elektronik veya kozmetik) alan dışı test olarak raporla.

### 7. Sunum ve tekrarlanabilirlik

README.md sırası şöyle olsun: problem ve sonuç özeti tablosu, mimari ve tekrarlanabilirlik adımları, veri kaynağı ile KVKK/etiketleme kararları, iki deneyin bulguları, dilimlenmiş hata analizi ile alan dışı test ve canlı demo bağlantısı. Demoyu herkese açık GitHub deposundan ücretsiz çalışan Streamlit Community Cloud'da (güncel kota ve ~12 saat uyku kuralını yayından önce doğrula) tek yorum tahmini ve olasılık skorlarıyla yayımla. Mitchell vd. (2019) yapısında ayrı bir MODEL_CARD.md (amaçlanan ve kapsam dışı kullanım, veri özeti, dilimlenmiş skorlar, kısıtlar) ekle. Ham yorumları yeniden yayımlamaya kaynak koşulları, lisans yükümlülükleri (CC-BY-SA-4.0 atıfı gibi) ve KVKK anonimliği doğrulanarak karar ver; uygun değilse ham metni depoya koyma, yalnızca kod, bölme tohumları, izinli indirme betiği ve toplu istatistikleri paylaş.

## Kapsam dışı

Üç veya daha fazla sınıflı (nötr, 5 yıldız) sınıflandırma, özellik bazlı duygu ayrıştırma, model topluluğu veya geniş hiperparametre araması, büyük dil modeli kıyaslamaları, sürekli veri toplama hattı, FastAPI/Docker mikroservis kurulumu ve ticari hukuki uygunluk danışmanlığı 48 saat sınırını aştığından kapsam dışıdır.

## Projeyi en çok tehdit eden 3 risk

- **Yetersiz anket verisi:** Erken belirtisi 4. günde 500 yorumun altında kalınması ya da olumsuzların %20'den az gelmesidir. Önlem olarak olumsuz deneyim çağrısını öne çıkarıp yeni topluluklara yay; 7. günde alt sınıra erişilmezse fthbrmnby/turkish_product_reviews B planına geç.
- **Veri sızıntısı ve etiket gürültüsü:** Erken belirtisi temel modelin aşırı yüksek doğrulama skoru veya 200 örneklik denetimde %10 üzeri uyuşmazlıktır. Önlem olarak grup ve benzerlik kesişim kontrolünü zorunlu tut; test setini elle etiketli 400 örneğe kilitle.
- **Bulut GPU kesintisi:** Erken belirtisi 3. haftanın ortasında Colab GPU sınırları yüzünden BERTurk eğitiminin yarım kalmasıdır. Önlem olarak her epoch sonunda kontrol noktasını kalıcı depolamaya kaydet; tıkanırsa DistilBERTurk ile tamamla.

## İlk 3 gün

1. gün (2 saat): GitHub deposu iskeletini aç; dbmdz/bert-base-turkish-cased, dbmdz/distilbert-base-turkish-cased ve fthbrmnby/turkish_product_reviews kartlarındaki lisans ile kaynak bilgilerini doğrulayıp docs/DATA_DECISIONS.md dosyasına işle.
2. gün (2 saat): Kişisel veri alanı olmayan, kategori, ürün adı, yıldız puanı ve dengeli olumlu/olumsuz deneyim alanlı Google Forms anketi ile aydınlatma notunu hazırla; beş kişiyle pilot test yap.
3. gün (2 saat): Anketi hedef topluluklarda paylaş, ilk 30 yanıtta serbest metne sızan kişisel veri kontrolünü yap ve 1. hafta sonu için günlük toplam ile sınıf dengesi sayacını başlat.
