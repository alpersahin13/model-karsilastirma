Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

## Özet

Bu plan, tek kişinin haftada 12 saat çalışarak 4 haftada (toplam ~48 saat) Türkçe ürün yorumlarında duygu sınıflandırması yapabileceği bir portfolyo projesini tanımlar. Öncelik, veri toplama ve etiketleme sürecinin hukuki ve etik sınırlar içinde yürütülmesi, ardından TF-IDF + lojistik regresyon temel modeli ile ince ayarlı BERTurk modelinin karşılaştırılmasıdır. Değerlendirme, sınıf dengesizliğini gözeten makro F1 üzerinden yapılacak; hata analizi ve görülmemiş kategori testi ile modelin sınırları şeffaf biçimde gösterilecektir. İşe alım yapan bir teknik yöneticinin depoyu incelediğinde veri toplama kararlarını, etiket gürültüsünü ve model yorumlamasını sorgulayabildiğini görmesi hedeflenir.

## Takvim Tablosu

| Hafta | İşler | Tahmini Saat | Somut Çıktı | Sonraki Haftaya Geçme Ölçütü |
|---|---|---|---|---|
| 1. Hafta | Veri kaynağı seçimi ve yasal/etik kontrol; kullanım koşulları ve robots.txt incelemesi; veri toplama scripti (yalnızca anonim metin ve yıldız puanı); B planı veri setinin indirilmesi ve lisans kontrolü | 12 | Kaynak kayıt defteri (hangi siteden, hangi koşulla, ne kadar veri); en az 1.500 ham yorum veya B planı veri seti | En az 1.500 yorum toplanmış veya B planı veri seti çalışır durumda |
| 2. Hafta | Veri temizleme (PII ayıklama, kopya tespiti); yıldız puanı–metin tutarlılık analizi; 3 yıldızlı ve karışık yorumlar için etiketleme kuralı; test setinin manuel etiketlenmesi (200 örnek) | 12 | Temizlenmiş veri seti (~2.000–3.000 yorum); etiketleme kılavuzu; test seti (200 etiketli yorum) | Test setinde etiket tutarlılığı (Cohen’s κ) ≥ 0,70 |
| 3. Hafta | TF-IDF + lojistik regresyon temel modeli; BERTurk ince ayarı (ücretsiz GPU); iki ek deney (BERTurk varyant karşılaştırması; veri artırma etkisi); hata analizi | 12 | Temel model ve BERTurk için makro F1, sınıf bazlı metrikler; hata analizi tablosu | BERTurk, temel modele göre makro F1’de en az 3 puan iyileşme sağlamış veya fark yoksa bu durum belgelenmiş |
| 4. Hafta | Görülmemiş kategori testi; README ve model kartı yazımı; basit canlı demo (Gradio/Streamlit); tekrarlanabilirlik paketi | 12 | GitHub deposu: kod, README, model kartı, demo bağlantısı; nihai rapor | Teknik yönetici 5 dakikada depoyu inceleyip ana bulguları anlayabiliyor |

## Kararlar

### Veri Kaynağı

Yorumlar, kullanım koşullarında otomatik erişime izin veren ve robots.txt dosyası kazımaya açık olan bir e-ticaret platformundan, yalnızca anonim metin ve yıldız puanı toplanarak elde edilecektir. Kullanıcı adı, IP, ürün kimliği gibi kişisel veriler toplanmayacak; KVKK kapsamında anonim hale getirme ilkeleri gözetilecektir. Eğer 1. hafta sonunda yeterli veri toplanamazsa veya kaynak koşulları belirsizse, MIT lisanslı bir Türkçe duygu analizi veri seti (ör. HuggingFace’teki Hanzdee/turkce-duygu-analizi demo sürümü) B planı olarak devreye alınacaktır; lisans ve güncellik kontrolü indirme öncesinde yapılacaktır. Hiçbir siteden, kullanım koşullarını ihlal edecek şekilde veri kazınmayacaktır; giriş gerektiren veya CAPTCHA ile korunan kaynaklardan kaçınılacaktır.

### Veri Miktarı

Hedef 3.000 yorum, alt sınır 1.500 yorum olarak belirlenmiştir. Olumsuz yorumlar genellikle azınlıkta kalacağından, toplama aşamasında olumsuz yıldız puanlı (1–2 yıldız) yorumlara öncelik verilecek; ancak sınıf dengesi yapay olarak zorlanmayacak, dengesizlik modelleme ve değerlendirmede ağırlıklandırma ile ele alınacaktır. 1.500 yorumun altında kalınırsa B planı veri seti kullanılacak; 1.500–3.000 arasında kalınırsa sonuçlar sınırlamalar bölümünde açıkça belirtilecektir.

### Etiketleme

Yıldız puanı başlangıç etiketi olarak kullanılacak; ancak gürültüyü ölçmek için rastgele seçilen 200 yorumda yıldız puanı ile metin duyarlılığı karşılaştırılacak ve tutarsızlık oranı raporlanacaktır. 3 yıldızlı yorumlar “nötr” sınıfına atanacak; eğer nötr sınıfı modelde ayrı bir kategori olarak ele alınacaksa bu karar README’de gerekçelendirilecektir. Karışık yorumlar (“ürün güzel ama kargo berbat”) için cümle düzeyinde değil, yorum düzeyinde baskın duygu esas alınacak; baskınlık belirsizse yorum eğitim setinden çıkarılacaktır. Test seti 200 yorumdan oluşacak ve elle etiketlenecektir; tek kişiyle etiket tutarlılığı, test setinin 50 yorumluk alt kümesinin iki kez (bir hafta arayla) etiketlenmesi ve Cohen’s κ hesaplanmasıyla ölçülecektir. Hedef κ ≥ 0,70’tir; altında kalınırsa etiketleme kılavuzu revize edilecektir. Alaycı yorumlar ayrı bir hata analizi kategorisi olarak işaretlenecek, ancak eğitim etiketlemesinde özel bir sınıf açılmayacaktır.

### Veri Ayrımı

Aynı ürünün veya birbirinin kopyası olan yorumların hem eğitim hem test setine düşmesini önlemek için ürün kimliğine göre gruplu ayırma (GroupShuffleSplit) kullanılacaktır. Kopya yorumlar, metin benzerliği (ör. TF-IDF kosinüs benzerliği > 0,90) ile tespit edilip yalnızca bir kümede tutulacaktır. Eğitim/doğrulama/test oranı 70/15/15 olarak planlanmıştır; test seti stratifiye edilerek sınıf dağılımı korunacaktır.

### Modelleme

Temel model TF-IDF + lojistik regresyon olacaktır; bu model hızlı, yorumlanabilir ve düşük donanım gereksinimi ile temel bir referans sağlar. Ana model, BERTurk (ör. dbmdz/bert-base-turkish-cased veya 128k varyantı) üzerinde ince ayar yapılarak elde edilecektir; BERTurk’ün Türkçenin eklemeli yapısında güçlü sonuçlar verdiği bağımsız çalışmalarda raporlanmıştır. Yazım hataları ve “ğ” yerine “g” gibi yaygın hatalar için basit bir normalizasyon katmanı (karakter düzeltme sözlüğü) uygulanacak; eklemeli yapı için BERTurk’ün alt kelime tokenizasyonu yeterli görüldüğünden ek morfolojik analiz yapılmayacaktır. En fazla iki ek deney önerilir: (1) BERTurk 32k ile 128k varyantının karşılaştırılması—hangisi sınırlı veriyle daha iyi genelleme yapıyor sorusunu yanıtlar; (2) eşanlamlı değiştirme tabanlı veri artırmanın etkisi—düşük kaynaklı senaryoda veri çoğaltmanın F1’e katkısını ölçer. İnce ayarlı model belirgin bir fark yaratmazsa, bu durum “temel model yeterli olabilir; BERTurk’ün avantajı veri hacmiyle ortaya çıkıyor olabilir” şeklinde dürüstçe sunulacak ve hata analiziyle desteklenecektir.

### Değerlendirme

Ana metrik makro F1’dir; çünkü olumsuz sınıf azınlıkta kalabileceğinden doğruluk (accuracy) yanıltıcı olur. Sınıf bazlı kesinlik, duyarlılık ve F1 de raporlanacaktır. Hata analizi dört kırılımda yapılacaktır: (i) olumsuzluk ekleri (“-siz”, “-mez” gibi) içeren yorumlar; (ii) alaycı yorumlar; (iii) karışık duygulu yorumlar; (iv) çok kısa yorumlar (≤ 3 kelime). Ayrıca modelin eğitimde görmediği bir ürün kategorisinde (ör. eğitim kategorisi elektronikse, test kategorisi kozmetik) sınanması için ayrı bir “kategori dışı test seti” (100 yorum) oluşturulacak ve performans düşüşü raporlanacaktır.

### Sunum

README sırası: Problem tanımı → Veri toplama ve etik/KVKK notları → Keşifsel veri analizi → Etiketleme ve veri ayrımı → Temel model sonuçları → BERTurk sonuçları → Hata analizi → Kategori dışı test → Sınırlamalar → Tekrarlanabilirlik. Canlı demo, Gradio veya Streamlit ile tek bir metin kutusu ve tahmin çıktısı sunan basit bir arayüz olacaktır. Model kartı, HuggingFace model kartı formatında (eğitim verisi, metrikler, sınırlamalar, etik notlar) yazılacaktır. Ham yorumların yeniden yayımlanması, KVKK ve telif hakları nedeniyle yapılmayacak; bunun yerine anonimleştirilmiş örnekler, istatistiksel özetler ve kod paylaşılacaktır. Tekrarlanabilirlik, tohum sabitleme, ortam dosyası (requirements.txt) ve veri seti lisansı uygunsa indirme bağlantısı ile sağlanacaktır.

## Projeyi En Çok Tehdit Eden 3 Risk

| Risk | Erken Belirti | Önlem |
|---|---|---|
| Veri toplama yasal/etik engelle karşılaşması | Kaynak sitenin robots.txt dosyasının kazımayı yasaklaması veya kullanım koşullarının belirsiz olması | 1. haftada yalnızca açıkça izin veren kaynaklarla ilerlemek; B planı veri setini hazırda tutmak; hukuki danışmanlık gerektiren durumlarda projeyi lisanslı veri setiyle sınırlamak |
| Etiket gürültüsünün model performansını gölgelemesi | Test setinde Cohen’s κ’nın 0,70’in altında kalması; yıldız–metin tutarsızlığının %20’yi aşması | Etiketleme kılavuzunu netleştirmek; 3 yıldızlı ve karışık yorumları ayrı kurallarla ele almak; test setini büyütmek yerine etiket kalitesini önceliklendirmek |
| Modelin görülmemiş kategoriye genelleşememesi | Kategori dışı test setinde makro F1’in eğitim içi testin 10 puan altında kalması | Bu düşüşü bir “bulgu” olarak sunmak; hata analizinde kategoriye özgü dil kalıplarını göstermek; README’de modelin kapsamını net çizmek |

## İlk 3 Gün

Gün 1: En az üç e-ticaret/platform adayının kullanım koşullarını ve robots.txt dosyasını incele; otomatik erişime izin veren kaynağı seç ve kaynak kayıt defterine işle. B planı veri setinin lisansını ve güncelliğini kontrol et.

Gün 2: Seçilen kaynaktan yalnızca anonim metin ve yıldız puanı toplayan basit bir toplama scripti yaz; ilk 200 yorumu çekerek PII içerip içermediğini kontrol et (kullanıcı adı, e-posta, telefon vb. varsa ayıkla).

Gün 3: Toplanan 200 yorum üzerinde yıldız puanı–metin duyarlılığı tutarlılığını gözle; 3 yıldızlı ve karışık yorum örneklerini inceleyerek etiketleme kılavuzunun ilk taslağını çıkar. B planı veri setini indirip formatını doğrula.

Kapsam dışı: Derin öğrenme tabanlı özel mimariler (LSTM, CNN), çok dilli modeller, gerçek zamanlı API dağıtımı, kullanıcı arayüzü için kimlik doğrulama, ham yorumların yeniden yayımlanması.
