# Puanlama

Her çıktıya 5 üzerinden puan verdim. Puanları ben verdim. Kodları test ederken ve cevaplardaki kusurları bulurken Claude'dan yardım aldım, Claude'dan puan önerisi de istedim. Claude karşılaştırdığım modellerden biri, bu yüzden puanlara bakarken bunu hesaba katmak gerekir.

## Kriterler

| Kriter | Baktığım şey |
|---|---|
| Çalışıyor mu | Kod çalışıyor mu, bilgi doğru mu? |
| İsteğe uyuyor mu | Promptta istenenlerin hepsi var mı? |
| Tasarım / dil kalitesi | Okuması ya da bakması güzel mi? |
| Hata sayısı | Kaç hata ya da kusur var? |
| Düzeltme ihtiyacı | Olduğu gibi kullanılabilir mi? |

Bu beş kritere birlikte bakıp tek puan verdim: **5** hatasız, **4** küçük kusurlu, **3** birkaç kusurlu, **2** önemli hatalı, **0-1** büyük ölçüde işe yaramaz.

## 1. Kod: en çok geçen 5 kelimeyi bulan Python fonksiyonu

| Model | P0 | P1 | P2 | P3 | Toplam (20) |
|---|---|---|---|---|---|
| Claude | 5 | 5 | 5 | 5 | **20** |
| ChatGPT | 5 | 5 | 4 | 5 | **19** |
| Gemini | 5 | 4 | 4 | 5 | **18** |
| Grok | 3 | 4 | 4 | 3 | **14** |
| DeepSeek | 4 | 5 | 4 | 4 | **17** |

Notlar: [kod-testleri.md](notlar/kod-testleri.md)

## 2. Resim: Güneş Sistemi çizimi (SVG)

| Model | P0 | P1 | P2 | P3 | Toplam (20) |
|---|---|---|---|---|---|
| Claude | 5 | 5 | 5 | 5 | **20** |
| ChatGPT | 3 | 4 | 4 | 4 | **15** |
| Gemini | 4 | 5 | 3 | 5 | **17** |
| Grok | – | – | – | – | – |
| DeepSeek | 2 | 4 | 2 | 3 | **11** |

Notlar: [resim-notlari.md](notlar/resim-notlari.md)

## 3. Ürün: ilk kullanım rehberi

| Model | P0 | P1 | P2 | P3 | Toplam (20) |
|---|---|---|---|---|---|
| Claude | 4 | 5 | 4 | 5 | **18** |
| ChatGPT | 5 | 4 | 4 | 3 | **16** |
| Gemini | 4 | 4 | 4 | 5 | **17** |
| Grok | 3 | 3 | 2 | 4 | **12** |
| DeepSeek | 3 | 2 | 3 | 3 | **11** |

Notlar: [urun-notlari.md](notlar/urun-notlari.md)

## 4. Proje: olumlu/olumsuz metin projesi planı

| Model | P0 | P1 | P2 | P3 | Toplam (20) |
|---|---|---|---|---|---|
| Claude | 4 | 5 | 5 | 4 | **18** |
| ChatGPT | 3 | 5 | 4 | 4 | **16** |
| Gemini | 5 | 5 | 4 | 5 | **19** |
| Grok | 4 | 2 | 3 | 3 | **12** |
| DeepSeek | 3 | 4 | 2 | 4 | **13** |

Notlar: [proje-notlari.md](notlar/proje-notlari.md)

## Genel toplam

Dört konuyu da tamamlayan modeller, 80 üzerinden:

| Model | Kod | Resim | Ürün | Proje | Toplam (80) |
|---|---|---|---|---|---|
| Claude | 20 | 20 | 18 | 18 | **76** |
| Gemini | 18 | 17 | 17 | 19 | **71** |
| ChatGPT | 19 | 15 | 16 | 16 | **66** |
| DeepSeek | 17 | 11 | 11 | 13 | **52** |

Grok'un Resim çizimlerini alamadığım için 80 üzerinden toplama girmedi. Resim hariç, beş model 60 üzerinden:

| Model | Kod | Ürün | Proje | Toplam (60) |
|---|---|---|---|---|
| Claude | 20 | 18 | 18 | **56** |
| Gemini | 18 | 17 | 19 | **54** |
| ChatGPT | 19 | 16 | 16 | **51** |
| DeepSeek | 17 | 11 | 13 | **41** |
| Grok | 14 | 12 | 12 | **38** |

## Hangi prompt daha iyi sonuç verdi?

Dört konuyu da tamamlayan 4 modelin puan ortalaması:

| Konu | P0 | P1 | P2 | P3 |
|---|---|---|---|---|
| Kod | 4,75 | 4,75 | 4,25 | 4,75 |
| Resim | 3,50 | 4,50 | 3,50 | 4,25 |
| Ürün | 4,00 | 3,75 | 3,75 | 4,00 |
| Proje | 3,75 | 4,75 | 3,75 | 4,25 |
| **Hepsi** | **4,00** | **4,44** | **3,81** | **4,31** |
