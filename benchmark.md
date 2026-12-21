# **model-karsilastirma**

Aynı işleri farklı promptlarla 5 yapay zeka modeline yaptırıp kalite ve maliyetlerini karşılaştırdım.

## **Konular**

| # | Tür | Konu |
|---|---|---|
| 1 | Kod | Bir şifrenin güçlü mü zayıf mı olduğunu kurallara göre değerlendiren Python fonksiyonu |
| 2 | Resim | Bir kahve dükkanı için logo (SVG formatında) |
| 3 | Ürün | Bir yapay zeka sohbet uygulaması için ilk kullanım rehberi |
| 4 | Proje | İngilizce-Türkçe Kelime ezberi yapmak için terminalde çalışan bir quiz oyunu |

## **Neden bu konular**

Birbirinden farklı dört türde iş seçtim. Amacım modellerin hangi türde iyi, hangi türde zayıf olduğunu gösterebilmek.
İşleri olabildiğince basit tuttum çünkü toplamda 80 çıktıyı okuyup puanlayacağım. Şifre fonksiyonunu sonucu kolay doğrulanacağından seçtim.
Logoyu modellerin görsel oluşturmada ne kadar farklı çıkacağını test edebilmek için seçtim.

## **Modeller**

1. Claude
2. ChatGPT
3. Gemini
4. Grok
5. DeepSeek

Her biri farklı bir şirketin modeli. Hangi sürümü kullandığım `maliyet.md` dosyasında bulunuyor.

## **Prompt yöntemleri**

- **P0:** Kendi yazdığım kısa prompt
- **P1:** Yapay zekadan "Verdiğim görev için en iyi promptu yaz" diyerek istediğim prompt
- **P2:** Yapay zekanın önce bana 5 soru sorup cevaplarıma göre yazdığı prompt
- **P3:** Rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesi içeren prompt

**4 konu × 4 prompt × 5 model = 80 çıktı**

## **Repo yapısı**

- `prompts/`: 16 Prompt
- `outputs/`: 80 Çıktı
- `puanlama.md`: Kriterler ve Puan Tabloları
- `maliyet.md`: Fiyat, Limit, Süre
- `benchmark.md`: Benchmark Araştırması
- `SONUC.md`: Sonuçları Analiz Ettikten Sonraki Yorumum
