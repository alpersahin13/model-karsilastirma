Model ve sürüm: Grok (Hızlı)

## Özet

Bu plan, 20.000 Türkçe e-ticaret yorumunu olumlu/olumsuz olarak ayırıp olumsuzları destek ekibine iletecek bir sınıflandırıcı geliştirmeyi hedefler. Önce yıldız puanlarından türetilmiş etiketlerle TF-IDF + lojistik regresyon temel modeli kurulacak, ardından gerekirse Türkçe destekleyen açık kaynaklı bir dönüştürücü modele ince ayar yapılacaktır. Çalışma tek kişiyle, haftada 10 saat, toplam 6 haftada tamamlanacak ve metin alıp etiket + güven skoru döndüren basit bir API teslim edilecektir. Tüm kararlar veri kalitesi, temel model sonucu ve zaman kısıtına göre verilecektir.

## Varsayımlar

- 1-2 yıldız olumsuz, 4-5 yıldız olumlu kabul edilecek; 3 yıldızlı yorumlar ilk aşamada eğitimden çıkarılacak.
- Yorumların büyük kısmı zaten temiz metin; ağır kişisel veri (TC kimlik, tam adres vb.) seyrek.
- Colab ücretsiz kotası yeterli olacak; gerekirse yerel dizüstü ile devam edilecek.
- API için FastAPI veya Flask gibi hafif bir çerçeve kullanılacak.
- Kullanılacak açık kaynak modellerin ve kütüphanelerin lisansları proje başında kontrol edilecek.

## 1. Problem Tanımı

Nötr, karışık ve alaycı metinler için şu kural uygulanacak: 3 yıldızlılar tamamen dışarıda bırakılacak. Karışık yorumlar (“kargo hızlı ama ürün bozuk”) olumsuz sayılacak; çünkü projenin amacı olumsuzları destek ekibine ulaştırmaktır ve bir şikâyet içeren metnin kaçırılması, gereksiz olumlu etiketlemeden daha maliyetlidir. Alaycı metinler yıldız puanına göre etiketlenecek; düşük yıldızlı alay genellikle şikâyet barındırır. Bu seçim, destek ekibinin kaçırılan şikâyet riskini azaltır ve etiketlemeyi hızlı tutar.

## 2. Veri

Veri elimizdeki 20.000 puanlı yorumdan gelecek. Etiketler yıldızlardan otomatik türetilip, rastgele 300-400 örnek elle kontrol edilerek kalite ölçülecek (anlaşma oranı %85’in altındaysa kurallar gözden geçirilecek). Sınıf dengesizliği muhtemeldir (olumlular fazla); eğitimde class_weight veya basit oversampling uygulanacak. Yinelenen metinler kaldırılacak. Kişisel veriler için basit regex ile telefon, e-posta ve uzun sayı dizileri maskelenecek; tam anonimleştirme kapsam dışı bırakılacak çünkü süre yetmez.

## 3. Modelleme

İlk olarak TF-IDF + lojistik regresyon (logistic regression) temel modeli kurulacak. Bu kombinasyon hızlıdır, az kaynak ister ve Türkçe kısa yorumlarda genelde güçlü başlangıç performansı verir. Temel modelin doğrulama setindeki olumsuz sınıf F1 skoru (F1-score) 0,75’in altında kalırsa, Türkçe destekleyen açık kaynaklı bir dönüştürücü modele (transformer) ince ayar (fine-tuning) yapılacak. Geçiş ölçütü nettir: temel modelin olumsuz F1 değeri ve hata analizinde görülen sistematik eksikler. İnce ayar Colab’da 1-2 epoch ile sınırlı tutulacak; daha uzun eğitim veya büyük modeller kapsam dışı.

## 4. Değerlendirme

Ana metrik olumsuz sınıfın F1 skorudur. Çünkü yanlış negatif (olumsuzu olumlu saymak) şikâyetin destek ekibine hiç ulaşmaması demektir ve projenin amacına doğrudan zarar verir. Yanlış pozitif ise ekibe gereksiz iş yükü bindirir ama daha az kritiktir. Accuracy tek başına kullanılmayacak. Veri %70 eğitim, %15 doğrulama, %15 test olarak ayrılacak; ayrım yorum düzeyinde ve rastgele yapılacak, böylece aynı kullanıcının yorumları farklı parçalara sızmayacak. Hata analizi ayrı bir adım olarak planlandı: test setindeki yanlış tahminler elle incelenecek, sık hata kalıpları (karışık cümle, alay, ürün adı kafa karışıklığı) not edilecek ve gerekirse kural veya ek özellik eklenecek.

## 5. Kullanıma Alma

Model, metin alıp etiket ve güven skoru (probability) döndüren basit bir REST API olarak sunulacak. Güven skoru 0,65’in altındaki tahminler “düşük güven” olarak işaretlenip destek ekibine ayrı kuyruğa düşecek. Performans düşüşü için haftalık olarak yeni gelen 50-100 yorumdan örnek alınıp elle kontrol edilecek; olumsuz F1’de belirgin düşüş görülürse model yeniden eğitme kararı alınacak. Otomatik drift tespiti kapsam dışı.

## 6. Riskler

- Yıldız etiketlerinin gürültülü olması: Erken belirti elle kontrolde düşük anlaşma. Önlem: 3 yıldızlıları çıkarmak ve örneklemeyi artırmak.
- Sınıf dengesizliği: Erken belirti yüksek accuracy ama düşük olumsuz recall. Önlem: class_weight ve eşik ayarı.
- Alay ve karışık ifadelerin kaçması: Erken belirti hata analizinde sık görülmesi. Önlem: olumsuz sınıf ağırlığını artırmak, gerekirse basit kural eklemek.
- Zaman aşımı: Erken belirti 3. hafta sonunda temel modelin hâlâ zayıf olması. Önlem: ince ayarı 1 haftayla sınırlamak, gerekirse temel modelle teslim etmek.
- Colab kotası bitmesi: Yerel eğitime geçiş planı hazır tutulacak.

## Kapsam Dışı

Aktif öğrenme, çok sınıflı (nötr dahil) model, gerçek zamanlı veri akışı, otomatik yeniden eğitim, kapsamlı kişisel veri anonimleştirme, mobil uygulama veya karmaşık ön yüz.

## Takvim

| Hafta | Yapılacak iş | Somut çıktı | Sonraki aşamaya geçme ölçütü |
|---|---|---|---|
| 1 | Veri inceleme, etiket türetme, temizleme, train/val/test ayrımı | Temizlenmiş veri seti + etiket dağılımı raporu | Elle kontrol edilen örneklerde anlaşma ≥ %80 |
| 2 | TF-IDF + lojistik regresyon temel model, hiperparametre araması | Temel model ve doğrulama metrikleri | Olumsuz F1 hesaplanmış olsun |
| 3 | Hata analizi + gerekirse basit iyileştirmeler | Hata kalıpları listesi + güncellenmiş model | Karar: ince ayara geçilsin mi? |
| 4 | (Gerekirse) dönüştürücü model ince ayarı | İnce ayarlı model veya “temel model yeterli” kararı | Colab’da eğitim tamamlanmış olsun |
| 5 | API geliştirme, düşük güven kuralı, basit test | Çalışan API uç noktası | Yerel veya Colab’da istek-cevap testleri geçsin |
| 6 | Son hata kontrolü, dokümantasyon, teslim | API + kısa kullanım notu + metrik özeti | Teslim paketinin eksiksiz olması |

Hedef metrikler temel model sonucuna göre netleşecektir. Başlangıç hedefi olarak doğrulama setinde olumsuz F1 ≥ 0,75 ve genel F1 ≥ 0,80 aranacak; bu değerlerin altına düşülürse kapsam daraltılacaktır.

## İlk 3 gün

1. 20.000 yorumu yükle, yıldız dağılımını ve ortalama uzunluğu çıkar.
2. 1-2 yıldızı olumsuz, 4-5’i olumlu etiketle; 3 yıldızlıları ayrı bir dosyaya al.
3. Rastgele 100 örnek seçip kendi etiketlerinle karşılaştır; anlaşma oranını not et.
4. Yinelenen satırları ve çok kısa (3 kelimeden az) yorumları temizle.

Bu dört iş bitince veri hazırlık aşamasının temeli atılmış olur.
