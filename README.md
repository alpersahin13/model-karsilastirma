# model-karsilastirma

Aynı işi farklı yöntemlerle yazılmış promptlarla farklı yapay zeka modellerine yaptırıp kalite ve maliyeti karşılaştırdım.

## Konular

| # | Tür | Konu |
|---|---|---|
| 1 | Kod | Bir şifrenin güçlü mü zayıf mı olduğunu kurallara göre değerlendiren fonksiyon |
| 2 | Resim | Bir kahve dükkanı için logo (SVG formatında) |
| 3 | Ürün | Bir yapay zeka sohbet uygulaması için ilk kullanım rehberi |
| 4 | Proje | İngilizce kelime ezberi yapmak için terminalde çalışan quiz oyunu |

## Neden bu konular
Dört farklı türde yapılacak görev seçtim: kod, resim, ürün metni ve proje. Böylece modellerin hangi türde iyi, hangisinde zayıf olduğunu görebileceğim. Konuları çok detaylı seçmedim. Şifre fonksiyonunu herhangi bir API gerekmeden kendi kurallarımla doğrulayabileceğim için, logoyu modellerin görsel oluşturmada ne kadar farklı çıkacağını görmek için seçtim.


## Modeller

1. Claude 
2. ChatGPT
3. Gemini
4. Grok
5. DeepSeek2


## Prompt yöntemleri

- **P0:** Kendi yazdığım kısa prompt
- **P1:** Yapay zekadan "bunun için en iyi promptu yaz" diyerek istediğim prompt
- **P2:** Yapay zekanın önce bana 5 soru sorup cevaplarıma göre yazdığı prompt
- **P3:** Rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesi içeren prompt
