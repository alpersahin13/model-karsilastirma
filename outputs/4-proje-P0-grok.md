Model ve sürüm: Grok (Hızlı)

# Proje Planı: Metin Duygu Analizi (Olumlu / Olumsuz)

## 1. Problemi Netleştir

- Amaç: Bir metnin (yorum, tweet, inceleme vb.) olumlu veya olumsuz olduğunu otomatik olarak sınıflandırmak.
- Çıktı: İkili sınıflandırma (Positive / Negative).
- Başarı ölçütü: Doğruluk (Accuracy), Precision, Recall ve F1-Score.

## 2. Veri Toplama

- Hazır veri setleri kullan (hızlı başlangıç için):
  - Türkçe için: Turkish Sentiment Analysis Dataset, Türkçe Twitter Duygu Analizi veri setleri, Hepsiburada veya Trendyol yorumları.
  - İngilizce için: IMDB Movie Reviews, Amazon Reviews, Twitter Sentiment140.
- Kendi verini toplamak istersen:
  - Twitter, Instagram, e-ticaret sitelerinden yorum çek (API veya web scraping ile).
  - En az 5.000 – 10.000 etiketli örnek hedefle (dengeli olsun: yarısı olumlu, yarısı olumsuz).

## 3. Veri Ön İşleme (En Kritik Adım)

Metinleri modele hazır hale getir:

- Küçük harfe çevir
- Noktalama işaretlerini ve özel karakterleri temizle
- Stop-word’leri (gereksiz kelimeleri) çıkar
- Kelimeleri köklerine indir (stemming / lemmatization) — Türkçe için Zemberek veya Snowball kullanılabilir
- Tokenization yap (metni kelimelere ayır)
- Vektörleştirme yöntemlerinden birini seç:
  - TF-IDF
  - Bag of Words
  - Word Embeddings (Word2Vec, FastText – Türkçe için özellikle FastText iyi çalışır)
  - Daha ileri seviye: BERT tabanlı modeller (Türkçe için BERTurk)

## 4. Model Seçimi

Seviyene göre üç farklı yol:

| Seviye | Model Önerisi | Avantajı |
|---|---|---|
| Başlangıç | Logistic Regression + TF-IDF | Hızlı, anlaşılır, iyi sonuç verir |
| Orta | Random Forest / SVM / Naive Bayes | Daha güçlü klasik modeller |
| İleri | LSTM / BiLSTM veya BERTurk (Transformer) | En yüksek doğruluk |

Öneri: İlk projede Logistic Regression + TF-IDF ile başla. Sonra BERT’e geç.

## 5. Model Eğitimi

- Veriyi %80 eğitim – %20 test olarak ayır (veya Cross-Validation kullan).
- Eğitim sırasında:
  - Overfitting’i kontrol et
  - Class imbalance varsa (olumlu/olumsuz sayısı dengesizse) class weight veya oversampling uygula
- Hiperparametre ayarı yap (GridSearch veya Optuna ile).

## 6. Değerlendirme

Şu metrikleri mutlaka hesapla:

- Accuracy
- Precision / Recall / F1-Score (özellikle F1 önemli)
- Confusion Matrix
- ROC-AUC (mümkünse)

Hatalı tahminleri incele: Model hangi tür metinlerde yanılıyor? (alaycı yorumlar, karışık duygular vb.)

## 7. İyileştirme

- Daha fazla veri ekle
- Daha iyi ön işleme dene
- Ensemble modeller kullan (birkaç modeli birleştir)
- BERT gibi önceden eğitilmiş modelleri fine-tune et
- Emoji, argo ve yazım hatalarını daha iyi yakalayacak kurallar ekle

## 8. Kullanılabilir Hale Getirme (Opsiyonel ama Tavsiye Edilir)

- Basit bir web arayüzü yap (Streamlit veya Gradio ile çok kolay)
- Kullanıcı metin yazsın → model olumlu/olumsuz + güven skorunu göstersin
- API haline getir (FastAPI ile)

## Önerilen Teknoloji Yığını (Python)

- Veri işleme: Pandas, NumPy
- Metin işleme: NLTK, spaCy, Zemberek (Türkçe için)
- Klasik ML: Scikit-learn
- Derin öğrenme: TensorFlow / PyTorch veya Hugging Face Transformers
- Görselleştirme: Matplotlib, Seaborn
- Arayüz: Streamlit veya Gradio

## Gerçekçi Zaman Planı (Tek kişi)

| Aşama | Süre |
|---|---|
| Veri toplama + inceleme | 2–4 gün |
| Ön işleme | 2–3 gün |
| Model denemeleri | 3–5 gün |
| Değerlendirme + iyileştirme | 2–4 gün |
| Arayüz + raporlama | 2–3 gün |
| Toplam | 2–3 hafta |

İstersen bir sonraki adımda:

- Türkçe veri seti önerileri,
- Hazır kod iskeleti,
- veya BERT ile nasıl fine-tune edileceğini adım adım anlatabilirim.
