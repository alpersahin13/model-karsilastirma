Model ve sürüm: Claude Opus 5.6 (Orta)

# Duygu Analizi Projesi Planı

**Varsayımlarım:** Metinler Türkçe, sonuç iki sınıflı (olumlu/olumsuz), proje de öğrenme ya da küçük bir ürün için.

## 1. Hedefi netleştir
- Hangi metinler incelenecek: ürün yorumu, tweet, anket yanıtı?
- Nötr veya karışık metinler ne olacak? Başlangıçta bunları dışarıda bırakmak işi kolaylaştırır, ama gerçek kullanımda üçüncü bir sınıf gerekebilir.
- Başarı ölçütünü baştan belirle, örneğin "test verisinde makro F1 en az 0,85".

## 2. Veriyi topla
- Hazır, etiketli bir Türkçe yorum veri setiyle başla (Hugging Face ve Kaggle'da var). Lisansını kontrol et.
- Yıldızlı yorumları etikete çevirebilirsin: 1-2 yıldız olumsuz, 4-5 yıldız olumlu.
- Birkaç bin örnek ilk model için yeterlidir.
- Rastgele 100-200 örneği elle okuyup etiketlerin doğruluğuna bak.

## 3. Veriyi hazırla
- Tekrarlanan ve boş metinleri sil.
- Veriyi eğitim, doğrulama ve test olarak ayır (%80/10/10), sınıf oranlarını koru.
- "Değil", "yok" gibi kelimeleri ve emojileri silme, çünkü anlamı belirlerler.
- Küçük harfe çevirirken Türkçedeki I/ı ve İ/i farkına dikkat et.

## 4. Basit bir modelle başla
TF-IDF ve lojistik regresyon kullan. Hızlı eğitilir, yorumlaması kolaydır ve sonraki modeller için karşılaştırma noktası olur.

## 5. Daha güçlü bir model dene
BERTurk gibi Türkçe bir dil modelini kendi verinle eğit (ince ayar). Bunun için GPU gerekir; Google Colab başlangıç için yeterlidir. Basit modele göre belirgin bir kazanç yoksa basit olanda kal.

## 6. Değerlendir
- Yalnızca doğruluğa bakma. Sınıflar dengesizse F1 ve karışıklık matrisi daha güvenilirdir.
- Yanlış tahminlerden 50 tanesini oku. Hatalar genellikle ironi, olumsuzluk ekleri ve karışık yorumlarda toplanır.
- Test setini yalnızca en sonda, bir kez kullan.

## 7. Yayına al ve izle
- Modeli Streamlit veya Gradio ile küçük bir demoya dönüştür. Başka bir sisteme bağlanacaksa FastAPI kullan.
- Düzenli aralıklarla yeni metinlerden örnek alıp başarıyı kontrol et, düşerse yeniden eğit.

## Örnek takvim (yarı zamanlı, tek kişi)

| Hafta | İş | Çıktı |
|---|---|---|
| 1 | Hedef ve veri | Temiz, bölünmüş veri seti |
| 2 | Basit model | İlk F1 skoru |
| 3 | BERTurk ve hata analizi | Model karşılaştırması |
| 4 | Demo ve rapor | Çalışan uygulama |

**Araçlar:** Python, pandas, scikit-learn, Hugging Face Transformers, Gradio

Hangi tür metinlerle çalışacaksın? Söylersen planı ona göre uyarlayıp 4. adımın başlangıç kodunu yazabilirim.
