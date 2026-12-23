# 2-resim-P2

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Görev: Bir sinir ağı şeması (SVG kodu olarak)
Bu görev için en iyi promptu yazmadan önce bana 5 soru sor. Cevaplarımdan sonra promptu yaz.
```

## Sorduğu 5 soru ve cevaplarım

1. Şemada hangi tür sinir ağı gösterilsin? → (cevap eklenecek)
2. Şema nerede kullanılacak ve kime hitap edecek? → (cevap eklenecek)
3. Ağın yapısı nasıl olsun? → (cevap eklenecek)
4. Şemada hangi ayrıntılar yer alsın? → (cevap eklenecek)
5. Görsel stil nasıl olsun? → (cevap eklenecek)

**Not:** İlk denemede Transformer şeması çıktı. Diğer promptlarla aynı tür olsun diye soruları baştan cevaplayıp basit bir sinir ağı istedim.

## Aldığım prompt

```
Bir derste slayta yerleştireceğim, ileri beslemeli bir sinir ağı (MLP) şeması
çiz ve SVG kodu olarak ver. İzleyenler konuyu yeni öğrenen öğrenciler. Şemaya
bakan biri, verinin soldan sağa katman katman ilerlediğini ve her nöronun bir
sonraki katmandaki tüm nöronlara bağlandığını hemen anlamalı.

Ağın yapısı:
- Giriş katmanı: 3 nöron
- Gizli katman: 4 nöron
- Çıkış katmanı: 2 nöron
- Katmanlar arası tam bağlantı: 3×4 + 4×2 = toplam 20 bağlantı

Yerleşim:
- 16:9 oran, viewBox="0 0 1600 900".
- Katmanlar soldan sağa eşit aralıklı üç sütun olsun. Her sütun aynı yatay
  eksene göre dikeyde ortalansın, nöronların boyutu ve dikey aralığı her
  katmanda aynı olsun.
- Her sütunun üstünde adı yazsın: "Giriş Katmanı", "Gizli Katman",
  "Çıkış Katmanı". Üç ad aynı hizada dursun.

Veri akışı:
- Her bağlantı, ucunda küçük bir ok bulunan ince bir çizgi olsun. Oklar hedef
  nöronun kenarında bitsin, dairenin altında kalmasın. Bir nörona birden çok ok
  geldiği için ok uçları, üst üste binip leke oluşturmayacak kadar küçük olsun.
- Giriş nöronlarına soldan giren ve çıkış nöronlarından sağa çıkan kısa birer
  ok ekle. Bunlar 20 bağlantıya dahil değil.

Stil:
- Her katmanın kendi rengi olsun. Üç renk, projeksiyonda ve renk körlüğü olan
  izleyiciler için de kolayca ayırt edilsin.
- Bağlantılar nötr bir gri olsun ki nöronlar öne çıksın.
- Zemin beyaz, yazılar koyu renk ve sans-serif olsun. Arka sıradan okunabilmesi
  için yazı boyutu en az 36 birim olsun.
- Ağırlık ve bias sembolleri, aktivasyon fonksiyonları, formüller ve ana başlık
  ekleme. Bunları derste ayrıca anlatacağım.

Teknik:
- Tek başına çalışan, geçerli bir SVG olsun: xmlns tanımlı, harici font, görsel
  veya script yok.
- PowerPoint gibi programlarda da düzgün görünmesi için renkleri <style> bloğu
  yerine doğrudan öğelerin özniteliklerinde ver.
- Katmanları ve bağlantıları adlandırılmış <g> gruplarına ayır ki sonradan
  kolayca düzenleyebileyim.

Kodu vermeden önce 9 nöron ve 20 bağlantı olduğunu, hiçbir yazının başka bir
öğeyle çakışmadığını ve her şeyin viewBox içinde kaldığını kontrol et.

Yanıt olarak yalnızca SVG kodunu tek bir kod bloğunda ver.
```
