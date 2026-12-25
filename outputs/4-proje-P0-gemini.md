Model ve sürüm: Gemini Neon

> Not: Cevapta bir şema görseli de vardı, burada yalnızca metin var.

Bir metnin olumlu mu olumsuz mu olduğunu belirleyen ikili duygu analizi (binary sentiment analysis) projesini, hızlı çalışan bir referans modelden başlayıp bağlamı anlayan bir Transformer modeline ve canlı demoya taşıyan 6 aşamalı bir iş akışıyla kurabilirsin.

Aşağıdaki görsel bu sürecin genel çerçevesini beş ana adımda (Veri Toplama, Veri Ön İşleme, Metin Analizi, Duygu Puanı Hesaplaması ve Sonuç Görselleştirme) özetliyor. Mühendislik pratiğinde bu akışı veri sızıntısını önleyen erken bölme, model karşılaştırma, hata analizi ve dağıtım adımlarıyla tamamlayacağız.

## 1. Problem Tanımını ve Veri Setini Netleştir

*Öncelikle alan (film, e-ticaret, sosyal medya) seç.*

Modelin hangi tür metinlerde çalışacağını baştan sabitle; çünkü ürün yorumunda eğitilen bir model haber başlıklarında veya tweet'lerde genellikle performans kaybeder.

Türkçe ikili sınıflandırma için kullanabileceğin hazır kaynaklar:
- **winvoker/turkish-sentiment-analysis-dataset (Hugging Face):** Toplam 492.782 etiketli cümle ve 3 sınıf (Positive, Negative, Notr) içerir; %10'u test için ayrılmıştır. İkili proje için Notr sınıfını filtrele; 3 sınıflı çalışacaksan Notr örneklerinin Türkçe Wikipedia ve rastgele metinlerden (Lorem ipsum gibi) alındığını unutma — bu durum gerçek nötr yorumlarda alan kaymasına (domain shift) yol açar.
- **mkeskin/turkish_movie_sentiment (Hugging Face):** 0–5 arası puanlanmış Türkçe film yorumlarından oluşur (comment, film_name, point alanları, CC0 lisansı). Hazır eğitim/test ayrımı yoktur; genelde 4 ve üzeri puanları olumlu, 2 ve altını olumsuz olarak etiketleyip aradaki kararsız puanları ayıklamak temiz bir ikili veri seti verir.
- **burhanbilenn/duygu-analizi-icin-urun-yorumlari (Kaggle):** Olumlu, olumsuz ve tarafsız Türkçe müşteri/ürün yorumlarını barındırır.

## 2. Veriyi Keşfet, Böl ve Dile Özgü Temizle

*Veri sızıntısını önlemek için vektörleştirmeden önce böl.*

- **Keşif (EDA):** Sınıf dağılımı (dengesizse class_weight veya macro-F1 planla), tekrar eden (duplicate) yorumlar, boş/aşırı kısa satırlar ve karakter/kelime uzunluğu dağılımına bak.
- **Stratified bölme:** Tekrar eden satırları temizledikten hemen sonra veriyi train / validation / test olarak sınıf oranlarını koruyacak şekilde ayır. Vektörleştirici ve ölçeklendirme işlemlerini yalnızca train üzerinde fit et.
- **Türkçe küçük harf tuzağı:** Python'da doğrudan .lower() çağrısı İ harfini birleşik noktalı iki karaktere çevirip kelime eşleşmesini bozabilir. Klasik modellerde metni şu şekilde normalize et: text.replace("İ", "i").replace("I", "ı").lower().
- **Gereksiz temizlikten kaçın:** Klasik modellerde bile "değil", "hiç", "yok", "ama" gibi anlamı tersine çeviren kelimeleri stop-word listesiyle silme. Transformer (BERTurk) aşamasında ise ham cümle yapısını, noktalama işaretlerini ve büyük/küçük harfi olduğu gibi bırak (cased model için). Klasik modelde kök bulma (lemmatization) denemek istersen jpype1 üzerinden Zemberek'i (zemberek-full.jar) çağırabilirsin, ancak olumsuz ekleri (-me/-ma) kaybetmemeye dikkat et.

## 3. Hızlı Referans Model (Baseline) Kur

*Karmaşık modellere geçmeden önce ölçülebilir eşik belirle.*

Tüm veriyi ve değerlendirme hattını doğrulamak için scikit-learn ile tek bir Pipeline içinde çalışan hızlı bir temel model kur:
- **Kelime + karakter n-gram temsili:** TfidfVectorizer içinde kelime bazlı ngram_range=(1, 2) yapısı "hiç beğenmedim" gibi ikili kalıpları yakalar. Türkçe sondan eklemeli bir dil olduğu ve kullanıcı yorumlarında yazım hatası sık görüldüğü için ikinci bir deneyde analyzer="char_wb" ile karakter n-gram'ları test et.
- **Hızlı sınıflandırıcı:** Metin gibi yüksek boyutlu seyrek (sparse) matrislerde LinearSVC (C düzenlileştirme parametresi ayarlanarak, dual="auto" ile) veya LogisticRegression çoğu zaman ağaç tabanlı modellere kıyasla hem daha hızlı hem daha güçlü sonuç verir.
- **Akıl sağlığı kontrolü:** LinearSVC veya LogisticRegression modelinin coef_ ağırlıklarına bakarak en yüksek pozitif ve negatif etkiye sahip kelimeleri yazdır. Listenin başında alakasız marka adları veya HTML artıkları varsa veri temizliğine geri dön.

## 4. Transformer Tabanlı İleri Modele Geç (Fine-Tuning)

*RTX 5060 (8 GB VRAM) ile yerel eğitim yapılabilir.*

Referans skoru aldıktan sonra bağlamı, sıralamayı ve olumsuzlama yapısını daha iyi kavrayan bir dil modeline geç:
- **Sıfır eğitim kıyaslaması:** Kendi fine-tuning modelini test etmek için dbmdz/bert-base-turkish-cased üzerine Beyazperde film yorumları, ürün yorumları ve tweet'lerle önceden eğitilmiş savasy/bert-base-turkish-sentiment-cased modelini doğrudan bir dış referans olarak değerlendir.
- **Kendi fine-tuning sürecin:** Hugging Face üzerinden dbmdz/bert-base-turkish-cased (BERTurk — yaklaşık 35 GB Türkçe OSCAR, Wikipedia ve OPUS derlemiyle eğitilmiş cased model) omurgasını AutoModelForSequenceClassification ile iki çıkışlı olarak yükle.
- **Donanım ve eğitim ayarları:** RTX 5060 (8 GB VRAM) gibi bir GPU'da yerel eğitim rahatça yürütülebilir. Trainer ve TrainingArguments içinde eval_strategy="epoch", bellek kullanımını azaltıp eğitimi hızlandırmak için fp16=True ve gerekirse daha büyük efektif batch boyutu için gradient accumulation aç. Uzun yorumlarda max_length değerini EDA'daki 95. yüzdelik dilime göre seç (örn. 128 veya 256).

## 5. Derinlemesine Değerlendirme ve Hata Analizi Yap

*Tek başına Accuracy yanıltıcı olabilir.*

- **Metrik seti:** Özellikle sınıf dengesizliği varsa Macro-F1, Precision, Recall (özellikle olumsuz sınıfı kaçırmamak önemliyse olumsuz sınıfın Recall değeri), ROC-AUC ve Confusion Matrix raporla.
- **Hata dilimleme (Error Analysis):** Yanlış tahmin edilen ve modelin en yüksek güvenle yanıldığı ilk 30–50 örneği manuel incele. Hataları şu başlıklara ayır:
  - **Olumsuzlama kalıpları:** "fena değil", "kötü sayılmaz", "beklediğim kadar iyi değil"
  - **Karma duygu:** "ürün kaliteli ama kargo beş günde geldi"
  - **İroni / alay:** "harika, iki günde bozuldu!"
  - **Aşırı kısa veya yazım hatalı metinler:** Veri artırma, eşik ayarı (threshold tuning) veya farklı bir veri kaynağıyla geliştirme gerekip gerekmediğine bu listeye göre karar ver.

## 6. Modeli Paketle ve Canlı Demo Olarak Yayınla

*GitHub portföyü ve uçtan uca sunum için.*

- **Ön yüz seçimi:** Tek bir metin kutusundan tahmin ve olumlu/olumsuz güven skoru gösteren sade bir model demosu için Gradio en hızlı yoldur ve Hugging Face Spaces üzerinde doğrudan yayınlanabilir. Kullanıcıların CSV yükleyip toplu yorum analizi, duygu dağılım grafiği ve filtreleme yapacağı bir veri paneli istiyorsan Streamlit (Streamlit Community Cloud) daha uygundur.
- **Tekrar üretilebilirlik:** Veri yolu, rastgelelik tohumu (random_state), hiperparametreler ve elde edilen karşılaştırma metriklerini README içine temiz bir tablo olarak ekle.

## Hangi Modeli Ne Zaman Seçmelisin?

| Aşama | Yaklaşım | Avantajı | Sınırlılığı |
|---|---|---|---|
| 1. Baseline | TfidfVectorizer + LinearSVC / LogisticRegression | Saniyeler içinde eğitilir, coef_ ile kolay yorumlanır, düşük gecikme | Bağlamı ve karmaşık ironiyi/olumsuzlamayı kaçırabilir |
| 2. Hazır Kıyaslama | savasy/bert-base-turkish-sentiment-cased | Eğitim maliyeti olmadan güçlü Türkçe referans skor verir | Kendi özel alanındaki (ör. finans, teknik destek) jargona uyum sağlamayabilir |
| 3. Özel Fine-Tune | dbmdz/bert-base-turkish-cased (BERTurk) + Trainer | Kendi alanının diline ve olumsuzlama kalıplarına yüksek uyum | GPU belleği ve hiperparametre ayarı gerektirir |

## Önerilen Proje Klasör Yapısı

Plaintext

```
turkce-duygu-analizi/
├── data/                  # Ham ve temizlenmiş bölünmüş veri (gitignore)
├── notebooks/
│   └── 01_eda.ipynb       # Sınıf dengesi, uzunluk analizi, örnek inceleme
├── src/
│   ├── preprocess.py      # Türkçe karakter normalizasyonu ve bölme
│   ├── train_baseline.py  # TF-IDF + LinearSVC Pipeline ve değerlendirme
│   ├── train_berturk.py   # Hugging Face Trainer + fp16 fine-tuning
│   └── error_analysis.py  # Confusion matrix ve yanlış tahmin raporu
├── app.py                 # Gradio veya Streamlit demo arayüzü
├── requirements.txt
└── README.md              # Problem tanımı, veri kaynağı, metrik tablosu
```
