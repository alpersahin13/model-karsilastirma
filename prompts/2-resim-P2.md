# 2-resim-P2

## Yapay zekaya ne dedim

Kullandığım yapay zeka: Claude Opus 5.6

```
Görev: Güneş Sistemi'nin detaylı bir çizimi (SVG kodu olarak)
Bu görev için en iyi promptu yazmadan önce bana 5 soru sor. Cevaplarımdan sonra promptu yaz.
```

## Sorduğu 5 soru ve cevaplarım

1. Çizim nerede ve ne için kullanılacak? → Baskı / poster
2. Hangi görsel stili istiyorsun? → Teknik / bilimsel şema
3. Gezegenler nasıl yerleştirilsin? (Boyut ve uzaklık aynı anda gerçek ölçekte olursa gezegenler görünmeyecek kadar küçülür.) → Yan yana, boyutlar ölçekli
4. Güneş ve 8 gezegenin yanında neler yer alsın? → İsim ve bilgi etiketleri, başlıca uydular, asteroit ve Kuiper kuşakları
5. SVG hareketli veya etkileşimli olsun mu? → Tamamen statik

## Aldığım prompt

```
ROL
Bilimsel illüstrasyon ve elle SVG kodlama konusunda uzman bir tasarımcısın.

GÖREV
Güneş Sistemi'nin baskıya uygun, teknik/bilimsel şema tarzında, tamamen statik bir posterini tek bir SVG dosyası olarak kodla. Tüm metinler Türkçe olsun.

TUVAL
- A2 yatay: width="594mm" height="420mm" viewBox="0 0 5940 4200" (10 birim = 1 mm)
- Kenarlardan 200 birim güvenli boşluk bırak. Yalnızca arka plan ve Güneş bu alana girebilir.

ÖLÇEK
- Güneş, gezegenler ve halkalar için 1 birim = 150 km. Uzaklıklar temsilidir.
- Gezegen merkezleri y=1800 hizasında:

Gök cismi | cx    | r
Güneş     | -4142 | 4642 (yalnızca sağ kenarı yay olarak görünür)
Merkür    | 680   | 16
Venüs     | 880   | 40
Dünya     | 1110  | 43
Mars      | 1320  | 23
Jüpiter   | 2130  | 477
Satürn    | 3640  | 402 (ana halkaların dış yarıçapı 912)
Uranüs    | 4830  | 170
Neptün    | 5250  | 165

- Asteroit Kuşağı: x=1420–1560 arasında dikey bant
- Kuiper Kuşağı: x=5500–5740 arasında dikey bant
- Kuşakları farklı boyutlarda, düzensiz dağılmış küçük parçacıklarla çiz.

YERLEŞİM
- y=200–520: x=600'den başlayan başlık "GÜNEŞ SİSTEMİ" ve alt başlık "Boyutlar ölçekli, uzaklıklar temsilidir"
- y=1300–2300: gezegenler ve kuşaklar
- y=2450–2850: her gezegenin altında uyduları
- y=3000–3950: x=600'den başlayan veri tablosu, sağında ölçek çubuğu (50.000 km = 333 birim) ve lejant

UYDULAR (çapları birim olarak)
- Dünya: Ay 23
- Mars: Phobos ve Deimos (sembolik, 4)
- Jüpiter: Io 24, Europa 21, Ganymede 35, Callisto 32
- Satürn: Titan 34, Enceladus (sembolik, 4)
- Uranüs: Titania 10, Oberon 10
- Neptün: Triton 18
Sembolik boyutlu uyduları yıldızla işaretle ve lejantta açıkla.

VERİ TABLOSU (değerleri aynen kullan)
Gezegen | Çap (km) | Güneş'e uzaklık (AB) | Yörünge süresi | Dönme süresi | Eksen eğikliği
Merkür  | 4.879    | 0,39  | 88 gün     | 58,6 gün       | 0,03°
Venüs   | 12.104   | 0,72  | 224,7 gün  | 243 gün (ters) | 177,4°
Dünya   | 12.756   | 1,00  | 365,25 gün | 23,9 saat      | 23,4°
Mars    | 6.792    | 1,52  | 687 gün    | 24,6 saat      | 25,2°
Jüpiter | 142.984  | 5,20  | 11,9 yıl   | 9,9 saat       | 3,1°
Satürn  | 120.536  | 9,58  | 29,4 yıl   | 10,7 saat      | 26,7°
Uranüs  | 51.118   | 19,2  | 84 yıl     | 17,2 saat (ters) | 97,8°
Neptün  | 49.528   | 30,1  | 164,8 yıl  | 16,1 saat      | 28,3°

GÖRSEL STİL
- Kırık beyaz zemin (#F7F5EF), koyu lacivert çizgi ve metin (#1B2A41), çok soluk teknik ızgara
- Gezegenlerde gerçek renklerine yakın, sade tonlar ve ince kontur; hacim için hafif radyal gradyan
- Ayırt edici özellikler: Jüpiter'in bantları ve Büyük Kırmızı Leke'si, Satürn'ün Cassini Boşluğu, Dünya'nın kıtaları, Mars'ın kutup başlığı, Uranüs'ün dikeye yakın ince halkaları
- Büyük gezegenlerde eksen eğikliğini ince kesikli çizgiyle göster.
- Satürn'ün halkalarını 26,7° eğ; arka yarısı gezegenin arkasında, ön yarısı önünde kalsın.

ETİKETLER
- Gezegen ve kuşak adlarını ince kılavuz çizgileriyle bağla. Merkür, Venüs, Dünya ve Mars etiketlerini farklı yüksekliklere yerleştir ki çakışmasınlar.
- Yazı tipi: "Helvetica Neue", Arial, sans-serif. En küçük metin 34 birim (yaklaşık 10 pt).

TEKNİK KURALLAR
- Geçerli, bağımsız SVG: harici dosya, bitmap, script, animasyon, CSS filtresi veya foreignObject yok.
- Gradyan, desen ve clipPath tanımlarını <defs> içinde topla.
- Katmanları anlamlı id'li <g> gruplarına ayır: arka-plan, gunes, gezegenler, uydular, kusaklar, etiketler, tablo, lejant.
- <title> ve <desc> ekle; bölümleri kısa yorumlarla ayır.

TESLİMDEN ÖNCE KONTROL ET
- Yarıçaplar tabloyla aynı mı?
- Çakışan, taşan veya kesilen metin var mı?
- Türkçe karakterler doğru mu, XML hatasız mı?

ÇIKTI
Yalnızca eksiksiz SVG kodunu ver. Hiçbir bölümü "..." ile kısaltma, açıklama ekleme.
```
