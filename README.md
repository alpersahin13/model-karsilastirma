# **model-karsilastirma**

Aynı işleri farklı promptlarla 5 yapay zeka modeline yaptırıp kalite ve maliyetlerini karşılaştırdım.

## **Konular**

| # | Tür | Konu |
|---|---|---|
| 1 | Kod | Bir metinde en çok geçen 5 kelimeyi bulan Python fonksiyonu |
| 2 | Resim | Güneş Sistemi'nin detaylı bir çizimi (SVG formatında) |
| 3 | Ürün | Bir yapay zeka sohbet uygulaması için ilk kullanım rehberi |
| 4 | Proje | Bir metnin olumlu mu olumsuz mu olduğunu bulan makine öğrenmesi projesi planı |

## **Konuları Seçme Nedenlerim**

Birbirinden farklı dört türde iş seçtim. Amacım modellerin hangi türde iyi, hangi türde zayıf olduğunu gösterebilmek.
İşleri olabildiğince basit tuttum çünkü çıktıların hepsini tek tek puanlamam gerekiyordu.
Kelime sayma fonksiyonunu, sonucunu kısa bir metinle elle sayarak kolayca doğrulayabileceğim için seçtim.
Güneş Sistemi çizimini, modellerin hem doğru bilgiyi hem de görsel kaliteyi ne kadar iyi verdiğini test etmek için seçtim.
Kullanım rehberini modellerin hedef kitleye uygun, kısa ve anlaşılır yazıp yazamadığını görmek için seçtim.
Duygu analizi planını, modellerin bir makine öğrenmesi projesini ne kadar mantıklı planladığını ve algoritma seçimini nasıl gerekçelendirdiğini görmek için seçtim.

## **Kullanacağım 5 Model**

1. Claude
2. ChatGPT
3. Gemini
4. Grok
5. DeepSeek

Her biri farklı bir şirketin modeli. Hangi sürümü kullandığım `maliyet.md` dosyasında bulunuyor.

## **Prompt yöntemleri**

- **P0:** Kendi yazdığım kısa prompt
- **P1:** Yapay zekadan "Verdiğim görev için en iyi promptu yaz." diyerek istediğim prompt
- **P2:** Yapay zekanın önce bana 5 soru sorup cevaplarıma göre yazdığı prompt
- **P3:** Rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesi içeren prompt

**4 konu × 4 prompt × 5 model = 80 çıktı**

Bunların 76'sını topladım. Eksik olan 4 çıktı Grok'un Güneş Sistemi çizimleri: Grok'tan bu çizimleri alamadım.

## **Promptlar**

| Konu | P0 | P1 | P2 | P3 |
|---|---|---|---|---|
| Kod | [P0](prompts/1-kod-P0.md) | [P1](prompts/1-kod-P1.md) | [P2](prompts/1-kod-P2.md) | [P3](prompts/1-kod-P3.md) |
| Resim | [P0](prompts/2-resim-P0.md) | [P1](prompts/2-resim-P1.md) | [P2](prompts/2-resim-P2.md) | [P3](prompts/2-resim-P3.md) |
| Ürün | [P0](prompts/3-urun-P0.md) | [P1](prompts/3-urun-P1.md) | [P2](prompts/3-urun-P2.md) | [P3](prompts/3-urun-P3.md) |
| Proje | [P0](prompts/4-proje-P0.md) | [P1](prompts/4-proje-P1.md) | [P2](prompts/4-proje-P2.md) | [P3](prompts/4-proje-P3.md) |

## **Görseller**

Modellerin Güneş Sistemi çizimlerini yan yana görmek için: [gorseller.md](gorseller.md)

## Repo yapısı

- `prompts/`: 16 prompt
- `outputs/`: 76 çıktı
- `gorseller.md`: Resim konusunun çizimleri yan yana
- `notlar/`: Puanlarken kullandığım test ve inceleme notları
- `puanlama.md`: Kriterler ve puan tabloları
- `maliyet.md`: Model sürümleri, fiyat, limit, süre
- `benchmark.md`: Benchmark araştırması
- `SONUC.md`: Sonuçları analiz ettikten sonraki yorumum
- `ek-gorev-algoritma-secimi/`: Makine öğrenmesi ek görevi (karşılaştırmadan ayrı)
