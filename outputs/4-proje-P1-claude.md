Model ve sürüm: Claude Opus 5.6 (Orta)

# Türkçe Yorumlarda Olumsuzluk Tespiti: Proje Planı

Altı haftada (60 saat), yorum metnini alıp etiket ve güven skoru döndüren bir API hazırlanacak. Eğitimde yıldızlardan türetilen etiketler, ölçümde ise elle etiketlenen 1.500 yorum kullanılacak. Önce TF-IDF + lojistik regresyon kurulacak, ardından Türkçe BERT ince ayarı (fine-tuning) denenecek. Karmaşık model yalnızca önceden yazılmış ölçütü geçerse kullanılacak.

## Varsayımlar

- Yorumlarda tarih ve ürün kimliği var.
- Yorumlar şirkete ait ve bu amaçla kullanılabiliyor.
- API yalnızca metin alıyor; yıldız her kanalda bulunmuyor.
- Olumsuz oranı yaklaşık %15. İlk gün ölçülecek.
- Destek ekibinden bir kişi etiketleme için 1-2 saat ayırabiliyor ve ekip günde yaklaşık 30 belirsiz yorumu inceleyebiliyor.

## 1. Problem tanımı

Etiket sorusu şudur: "Bu yorumda destek ekibinin görmesi gereken bir şikâyet var mı?" Varsa olumsuz, yoksa olumlu. Amaç duyguyu ölçmek değil, şikâyeti kaçırmamaktır.

- Karışık: Olumsuz. "Kargo hızlı ama ürün bozuk" diyen müşterinin çözülecek bir sorunu vardır.
- Nötr: Şikâyet yoksa olumlu. Üçüncü bir sınıf, sınırlı etiketleme süresini böler ve yönlendirme kararını değiştirmez.
- Alaycı: Kastedilen anlama göre. "Harika, iki günde bozuldu" olumsuzdur.

Elle etiketlerken bu üç durumu ayrı bir sütunda işaretle; hata analizinde gerekecek.

## 2. Veri

Bölme: Yinelenenleri temizledikten sonra yorumları tarihe göre sırala. En yeni %10 test, önceki %10 doğrulama (validation), kalan %80 eğitim havuzudur. Bu düzen, modelin gelecekteki yorumlarla karşılaşmasını taklit eder. Tarih yoksa benzer metinleri aynı grupta tutarak rastgele böl.

Etiketleme: Eğitimde 1-2 yıldız olumsuz, 4-5 yıldız olumlu sayılır; belirsiz olan 3 yıldız dışarıda kalır. Yıldız gürültülü bir etikettir, bu yüzden ölçümde kullanılmaz. Doğrulama ve test havuzlarından, 3 yıldızlılar dahil, rastgele 750'şer yorum seç ve yıldızı görmeden etiketle. Yorum başına 15 saniyeyle bu iş yaklaşık 6-7 saat sürer.

Etiket kalitesi: Destek ekibinden biri 200 yorumu bağımsız etiketlesin; uyumu Cohen kappa ile ölç. Başlangıç eşiği 0,70'tir. Altında kalırsa uyuşmazlıkları konuşup kılavuzu düzelt ve etkilenen yorumları yeniden etiketle.

Dengesizlik: Sınıf ağırlığı (class weight) kullan; kopyalayarak çoğaltma yapma. Doğrulama ve test doğal dağılımda kalsın, yoksa destek ekibinin gerçek yükünü göremezsin.

Yinelenenler: Birebir aynı metinleri teke indir. Yakın kopyaları karakter benzerliğiyle bul ve doğrulama veya testte benzeri olanları eğitimden çıkar.

Kişisel veri: Telefon, e-posta, adres ve sipariş numaralarını maskele. Kurallar isimleri kaçırabilir; etiketlerken gördüklerini de maskele. Colab'a yüklemeden önce şirketin KVKK sorumlusundan yazılı onay al. Onay 3. haftanın sonuna kadar gelmezse ince ayarı bırak ve temel modelle devam et.

## 3. Modelleme

Temel model (baseline): Kelime ve karakter n-gramlarıyla TF-IDF + lojistik regresyon. Karakter n-gramları Türkçe eklere ve yazım hatalarına dayanıklıdır. "Değil", "yok" ve "ama" gibi sözcükleri atma; küçük harfe çevirirken I/ı ve İ/i dönüşümünü denetle.

Yıldız kuralı: "1-2 yıldızsa olumsuz" kuralını da elle etiketli doğrulama kümesinde ölç. Model bu kuralı geçemiyorsa değeri yıldızsız kanallarla sınırlıdır; bunu 3. haftada proje sahibine bildir.

İnce ayar: Aday, BERTurk'tür (dbmdz/bert-base-turkish-cased). Türkçe için eğitilmiştir ve boyutu ücretsiz Colab'a uygundur. Lisansını ve güncelliğini kullanmadan önce model sayfasından kontrol et. Sonucun şansa bağlı olmadığını görmek için üç farklı rastgele tohumla (seed) eğit.

Karar ölçütü: BERTurk'ü ancak doğrulama kümesinde şu üç koşul birlikte sağlanırsa seç:

1. Aynı kesinlik düzeyinde olumsuz duyarlılığı, üç tohumun ortalamasında en az 5 puan artmalı.
2. Farkın bootstrap güven aralığı sıfırın üzerinde kalmalı.
3. Dizüstü işlemcisinde yanıt süresi 500 ms'nin altında olmalı.

Aksi halde temel modeli kullan; bakımı ve açıklanması daha kolaydır.

## 4. Değerlendirme

Yorumların %15'i olumsuzsa her şeye "olumlu" diyen bir model %85 doğruluk alır ama hiçbir işe yaramaz. Burada yanlış negatif, şikâyetin görülmemesi ve müşterinin kaybedilmesi demektir. Yanlış pozitif ise bir çalışanın fazladan bir yorum okumasıdır. İlki daha pahalıdır, ancak çok sayıda yanlış alarm da ekibin sisteme güvenini bitirir.

Bu nedenle ana metrik, kesinlik (precision) en az 0,60 iken olumsuz sınıfın duyarlılığıdır (recall). Başlangıç hedefi 0,80 duyarlılıktır; iki sayı da temel modelin sonucuna göre 3. haftada netleşir. PR-AUC'yi yardımcı metrik olarak raporla.

Eşik, model ve ayar seçimlerini yalnızca doğrulama kümesinde yap. TF-IDF sözlüğünü yalnızca eğitim verisinden çıkar. Testi 5. haftada, her karar verildikten sonra bir kez aç. Testte yaklaşık 110 olumsuz yorum olacağından sonucu güven aralığıyla ver.

Hata analizi: 5. haftada doğrulama hatalarını (en fazla 150) tek tek oku ve nedenine göre sınıflandır: karışık, alaycı, olumsuzlama, yazım, yanlış etiket. En sık görülen, düzeltilebilir tek nedene müdahale et. İkinci bir tur bu süreye sığmaz.

## 5. Kullanıma alma

Modeli FastAPI ile tek uç noktalı bir servis olarak sun; Python bilgisi yeterlidir ve ücretsizdir. Yanıtta etiket, güven skoru, "inceleme gerekli" işareti ve model sürümü bulunsun. Güven skoru, doğrulama kümesinde kalibre edilmiş (calibration) olumsuzluk olasılığıdır.

Karar eşiğinin üstündekiler desteğe gider. Eşiğin hemen altındaki bant "inceleme gerekli" diye işaretlenir ve insana düşer. Bandın genişliğini günlük 30 yorumluk kapasiteye göre ayarla.

Performans düşüşü için haftada bir şunlara bak:

- Olumsuz tahmin oranı, son dört haftanın ortalamasından üçte birden fazla saptı mı?
- 1-2 yıldızlı yorumlarda "olumlu" tahmini artıyor mu?
- Destek ekibinin etiketlediği 50 yorumda (25 olumlu, 25 olumsuz tahmin) hata artıyor mu?

Sinyallerden biri iki hafta üst üste görülürse 200 yeni yorum etiketle, modeli yeniden ölç ve gerekiyorsa eğit.

## 6. Riskler

| Risk | Erken belirti | Önlem |
|---|---|---|
| Yıldızla metnin çelişmesi | Pilotta yıldız ile el etiketi %15'ten fazla ayrışıyor | Çelişkili eğitim örneklerini ayıkla |
| Etiketlemenin uzaması | 2. haftanın ortasında 700'den az etiket | Kümeleri 500'er yoruma indir, belirsizliği raporla |
| Colab kesintisi veya kotası | İlk eğitim yarıda kalıyor | Ara kayıt al, eğitim verisini küçült |
| Olumsuz örneğin az olması | İlk 200 etikette 20'den az olumsuz | Yalnızca doğrulama ve teste rastgele yorum ekle |
| Desteğin yanlış alarmdan bunalması | İletilen yorumlar açılmıyor | Eşiği yükselt, bandı daralt |

## Takvim

| Hafta | Yapılacak iş | Somut çıktı | Geçiş ölçütü |
|---|---|---|---|
| 1 | Temizlik, maskeleme, bölme, kılavuz, 200 yorumluk pilot | Üç havuz, 1 sayfalık kılavuz | Havuzlar arasında kopya yok; kılavuz üç zor durumu kapsıyor |
| 2 | 1.500 yorumu etiketleme, uyum ölçümü | Etiketli doğrulama ve test | Kappa ≥ 0,70 |
| 3 | Yıldız kuralı ve temel model | Karşılaştırma tablosu, net hedefler | Hedefler yazıldı; KVKK yanıtı geldi |
| 4 | BERTurk ince ayarı | Üç tohumun sonucu | Model, 3. bölümdeki ölçütle seçildi |
| 5 | Hata analizi, tek düzeltme, eşik, test | Hata raporu, test sonucu | Hedef tuttu veya sapma proje sahibince kabul edildi |
| 6 | API, izleme, devir | Çalışan API, kullanım notu | 50 örnek yorum API'den hatasız geçti |

## Kapsam dışı

- Konu bazlı duygu analizi (kargo, ürün, fiyat)
- Ayrı bir alay tespiti modeli
- Destek yazılımına entegrasyon ve otomatik müşteri yanıtı
- Otomatik yeniden eğitim ve yüksek trafik altyapısı
- Türkçe dışındaki diller

## İlk 3 gün

- Gün 1 (2 saat): Yıldız dağılımını, boş ve yinelenen yorum sayısını, tarih alanını kontrol et. KVKK onayını iste ve destek ekibinden etiketleyecek kişiyi belirle.
- Gün 2 (3 saat): Kişisel verileri maskele, kopyaları temizle, havuzları ayır. Test havuzunu ayrı bir dosyada kilitle.
- Gün 3 (3 saat): Kılavuzun ilk halini yaz ve eğitim havuzundan 200 yorumu yıldıza bakmadan etiketle. Yıldızla uyuşmayanları incele, kılavuzu düzelt ve yorum başına süreni ölçüp 2. haftanın planını doğrula.
