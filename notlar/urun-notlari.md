# Ürün konusu: inceleme notları

Rehberleri Claude'a okutup inceleme notu çıkarttım. Claude karşılaştırdığım modellerden biri olduğu için bunu burada belirtiyorum. Bunlar puan değil, puanlarken kullanacağım notlar.

Kopyalarken kaybolan başlık, liste ve tablo biçimleri geri kondu, cevapların kelimeleri değiştirilmedi.

## P0

| Model | Yaklaşık uzunluk |
|---|---|
| Claude | 1.100 kelime |
| ChatGPT | 1.100 kelime |
| Gemini | 1.600 kelime |
| DeepSeek | 700 kelime |

- **Claude:** Adım adım, belirsiz ve iyi istek tablosu var, gizlilik ve sık sorunlar bölümleri güçlü. Art arda çok tablo ve liste var. Cevabı belge olarak verdi.
- **ChatGPT:** Çok sayıda hazır örnek mesaj var, dosya, görsel ve ses kullanımını ayrıca anlatıyor. 12 bölümle uzun, zayıf ve iyi isteği yan yana göstermiyor.
- **Gemini:** Fotoğraflı ve şemalı bir web sayfası hazırladı. Arama motorundan farkını tabloyla anlatıyor. En uzun cevap, hesap açma ve sorun çözme bölümü yok. Repoda sayfanın metni var.
- **DeepSeek:** En kısa cevap, 7 günlük alıştırma planı var. Önce güncel haberleri bilemeyeceğini, sonra bazı modellerin güncel bilgiye erişebildiğini söylüyor. "5 hobisi önerir misin" ifadesinde yazım hatası var.
- **Grok:** Ücretsiz limit dolduğu için henüz eklenmedi.

## P1

Prompt 500-700 kelime, uydurma bilgi vermeme ve "prompt", "model", "token" gibi terimleri kullanmama şartı koyuyordu.

- **Claude:** 583 kelime. Uydurma bilgi yok, eksikleri [EKLENECEK] diye bıraktı, yasak terimleri kullanmadı.
- **ChatGPT:** 517 kelime. Zayıf ve güçlü isteği tabloda gösterdi. "Model eğitiminde" diyerek yasak terim kullandı, bir eksik alanı istenen kalıbın dışında yazdı.
- **Gemini:** Eksik alan listesi hariç yaklaşık 700 kelime, listeyle birlikte sınırı geçiyor. Örnekleri gerçekçi. "[EKLENECEK] bilgisinden görebilirsin" gibi cümleler alan doldurulunca bozulur.
- **DeepSeek:** Yaklaşık 450 kelime, alt sınırın altında. Aynı kombi örneğini 3 kez kullandı, bilginin neden doğrulanması gerektiğini açıklamadı.
