# 2-resim-P1

## Yapay zekaya ne dedim

Kullandığım yapay zeka: Claude Opus 5.6

```
Verdiğim görev için en iyi promptu yaz.
Görev: Güneş Sistemi'nin detaylı bir çizimi (SVG kodu olarak)
```

## Aldığım prompt

```
Güneş Sistemi'nin detaylı bir illüstrasyonunu tek bir SVG dosyası olarak kodla. Çizim, bir bilim dergisinin çift sayfa posteri gibi görünmeli: derin uzay atmosferi, hacimli gezegenler, okunaklı Türkçe etiketler. Meraklı bir yetişkin her gezegeni etikete bakmadan tanıyabilmeli.

KOMPOZİSYON
- viewBox="0 0 1920 1080", yatay düzen.
- Güneş solda ve kısmen kadraj dışında: merkez (-120, 540), yarıçap 300.
- Gezegenler soldan sağa gerçek sırasıyla dizilsin. Yörüngeler, Güneş'in merkezini paylaşan ince ve yarı saydam çember yayları olsun.
- Her gezegenin merkezi tam olarak kendi yörünge yayının üzerinde olsun: x = -120 + R·cos(θ), y = 540 + R·sin(θ). Tek düz çizgi gibi durmamaları için θ değerlerini hafifçe değiştir.
- Boyutlar ve uzaklıklar gerçek ölçekte değil, ama büyüklük sıralaması doğru olsun.

Yaklaşık x konumu / yarıçap (px):
Merkür 250/10, Venüs 325/18, Dünya 415/20, Mars 505/14, asteroit kuşağı 570–640, Jüpiter 770/80, Satürn 1090/66 (halkaların dış yarıçapı 150), Uranüs 1400/36, Neptün 1580/34, Kuiper kuşağı 1680–1900, Plüton 1760/6.

GÖK CİSİMLERİNİN AYIRT EDİCİ ÖZELLİKLERİ
- Güneş: granüllü yüzey, birkaç güneş lekesi, kenarda plazma püskürmeleri, yumuşak korona parıltısı.
- Merkür: gri-kahverengi, kraterli.
- Venüs: krem-sarı, girdaplı kalın bulutlar.
- Dünya: okyanuslar, tanınabilir kıtalar, bulutlar, ince mavi atmosfer; yanında Ay.
- Mars: pas kırmızısı, koyu bölgeler, beyaz kutup başlığı.
- Jüpiter: krem ve kahverengi yatay kuşaklar, güney yarımkürede Büyük Kırmızı Leke; yanında 4 Galilei uydusu.
- Satürn: soluk altın kuşaklar, Cassini Boşluğu görünen eğik halkalar. Halkaların arka yarısı gezegenin arkasından, ön yarısı önünden geçsin; gezegenin gölgesi halkalara düşsün.
- Uranüs: pürüzsüz, soluk camgöbeği, dike yakın ince halka.
- Neptün: koyu mavi, koyu bir leke ve ince beyaz bulut çizgileri.
- Plüton: bej, kalp biçimli açık renkli bölge; "cüce gezegen" olarak etiketli.
- Ek olarak kuyruğu Güneş'in tersi yönüne uzanan bir kuyruklu yıldız.

IŞIK VE DOKU
- Tek ışık kaynağı Güneş. Her gezegenin Güneş'e bakan tarafı aydınlık, karşı tarafı gölgede olsun; gölge yönünü gezegenin konumuna göre ayarla.
- Hacim için radialGradient, yüzey dokusu için feTurbulence ve clipPath, parıltı için feGaussianBlur kullan. Yüzey detayları gezegen dairesinin dışına taşmasın.
- Arka plan: lacivertten siyaha geçiş, farklı boyut ve parlaklıkta en az 150 yıldız, çok hafif bir nebula. Arka plan gezegenlerin önüne geçmesin.

ETİKETLER
- Üstte "GÜNEŞ SİSTEMİ" başlığı.
- Her gezegenin altında adı, onun altında küçük puntoyla Güneş'e ortalama uzaklığı (AB): Merkür 0,39 · Venüs 0,72 · Dünya 1 · Mars 1,52 · Jüpiter 5,2 · Satürn 9,5 · Uranüs 19,2 · Neptün 30,1 · Plüton 39,5.
- Asteroit ve Kuiper kuşakları da etiketli olsun.
- Sans-serif yazı tipi, en küçük punto 14, koyu zeminde yüksek kontrast. Dar aralıkta kalan etiketleri farklı yüksekliklere al, gerekirse ince kılavuz çizgisi kullan.
- Alt köşede küçük not: "Boyutlar ve uzaklıklar ölçekli değildir."

TEKNİK KURALLAR
- Bağımsız ve geçerli SVG: xmlns tanımlı; harici görsel, font, CSS veya JavaScript yok.
- Tanımlar <defs> içinde, her gök cismi anlamlı id'li ayrı bir <g> içinde (ör. id="jupiter").
- Asteroitleri ve yıldızları tek tek yaz; "buraya devamı gelecek" gibi yer tutucu bırakma.
- Erişilebilirlik için <title> ve <desc> ekle.

TESLİMDEN ÖNCE KONTROL ET
Etiketler birbiriyle veya gezegenlerle çakışmıyor; her gezegen kendi yörüngesinde; Satürn'ün halkaları doğru katmanlanmış; gölgeler Güneş'in ters yönünde; tüm url(#id) referansları tanımlı; bütün etiketler kapatılmış. Hata bulursan düzelt.

ÇIKTI
Yalnızca eksiksiz SVG kodunu tek bir kod bloğunda ver. Açıklama ekleme.
```
