# Resim konusu: inceleme notları

SVG dosyalarını Claude'a açtırıp incelettim. Claude karşılaştırdığım modellerden biri olduğu için bunu burada belirtiyorum. Bunlar puan değil, puanlarken kullanacağım notlar.

SVG dosyalarını modellerden geldiği gibi bıraktım, bu yüzden model sürümlerini buraya yazdım:

| Model | Sürüm |
|---|---|
| Claude | Claude Opus 5.6 (Orta) |
| ChatGPT | ChatGPT 6 Luna (Yüksek) |
| Gemini | Gemini Neon |
| DeepSeek | DeepSeek (Akıllı Arama ve Derin Düşünme) |
| Grok | Grok (27 Aralık'ta alındı) |

Eklenen 20 çizimin hepsi geçerli SVG ve hepsinde Güneş ile 8 gezegen doğru sırada.

## P0
- **Claude:** En gerçekçi çizim. Gezegen yüzeyleri Solar System Scope dokularından (CC BY 4.0) alınmış. Asteroit kuşağı Jüpiter'e değiyor. Dosya 15,6 MB.
- **ChatGPT:** Bilgi posteri gibi. Satürn'ün halkası yazıya değiyor.
- **Gemini:** Düzenli, kuşak doğru yerde. Yazılar çok küçük.
- **DeepSeek:** Gezegenler çok küçük, "MERKÜR" yazısı Güneş'in üstüne geliyor.
- **Grok:** Güneş ve 8 gezegen var, gezegenler yörüngelere oturmuyor, asteroit kuşağı çok seyrek, Dünya'da kıta yok.

## P1
- **Claude:** Yazı çakışması yok, Satürn'ün gölgesi doğru. Güneş'in dokusu kaba.
- **ChatGPT:** "Güneş" yazısı Güneş'in üstünde, Satürn'ün gölgesi yanlış, kuşaklar küçük parçalar halinde.
- **Gemini:** Yazı çakışması yok, gölge doğru. Kuşaklar fazla düzenli, kuyruklu yıldızın kuyruğu kesik.
- **DeepSeek:** Gölgeler zayıf, Uranüs'ün halkası kendi yazısının üstüne geliyor.
- **Grok:** Mesafeler, Plüton ve kuyruklu yıldız var. Güneş düz duruyor, Satürn'ün halkası gezegenin arkasından geçmiyor.

## P2
Dördü de promptun ölçülerine, en küçük yazı boyutuna ve teknik kurallarına uydu.
- **Claude:** Yüzey ayrıntısı yüksek. "Phobos" ve "Deimos" yazıları neredeyse bitişik.
- **ChatGPT:** Yazı düzeni temiz. Satürn'ün halkası eğik ama üzerindeki kuşaklar yatay.
- **Gemini:** Tablo ve ölçek çubuğu düzenli. "Çap: 1.392.700 km" yazısı Güneş'ten taşıyor.
- **DeepSeek:** Promptta istenen 26,7° eğimi Satürn'ün halkasına uygulamadı. Uranüs'ün halkası ortada kesiliyor.
- **Grok:** Veri tablosu ve ölçek var. Uydu adları üst üste biniyor, Satürn'ün halkası arkadan geçmiyor.

## P3
- **Claude:** İstenenlerin hepsi var, yazı çakışması yok, ışık yönü doğru. "Asteroit Kuşağı" yazısı Jüpiter'e yakın.
- **ChatGPT:** Gezegenleri kayasal, gaz ve buz devi diye gruplamış. "Büyük Kırmızı Leke" yazısının içinden çizgi geçiyor.
- **Gemini:** Yazı çakışması yok, ışık yönü doğru. Satürn'ün yanında halkadan taşan koyu bir gölge var.
- **DeepSeek:** Ay, "Dünya" etiketinin altında kaldığı için görünmüyor. "Ay" ve "Dünya" yazıları üst üste, gölgeler ters yönde.
- **Grok:** Sade ve temiz. Gezegenler yörünge çizgilerinin üstünde değil, asteroit kuşağı seyrek.

## Konu değişikliği
İlk resim konum bir sinir ağı şemasıydı. Çizimler çok basit kaldığı ve modeller arasındaki fark görülmediği için konuyu Güneş Sistemi olarak değiştirdim.
