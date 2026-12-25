Model ve sürüm: ChatGPT 6 Luna (Yüksek)

# Türkçe ürün yorumları duygu sınıflandırması: 4 haftalık plan

Bu proje, açık izinli ve anonimleştirilmiş bir anketle toplanan ürün yorumlarında olumlu/olumsuz ayrımını inceleyecek. Başarı ölçütü önceden sabit bir skor değil; ürün bazında ayrılmış testte TF‑IDF + lojistik regresyona göre BERTurk’ün macro‑F1 farkı ve hata türlerindeki davranışı olacak. Haftada 12 saatle kapsamı küçük tutup veri kaynağı, etiket belirsizliği ve genellenebilirliği depoda görünür kılacağız. İlk hafta yeterli veri çıkmazsa, lisansını ve şemasını yeniden doğruladıktan sonra UCI’deki Türkçe ürün yorumlarını elle etiketleyerek devam edeceğiz.

| Hafta | İşler | Tahmini saat | Somut çıktı | Sonraki haftaya geçme ölçütü |
|---|---|---|---|---|
| 1 | Veri toplama formu ve kısa aydınlatma/izin metni; kategori ve yıldız soruları; 100 yorumluk pilot; toplama ve lisans kontrol günlüğü | 12 | Form, veri şeması, pilot CSV, kaynak kararı | 100 kullanılabilir anonim yanıt veya B planına geçiş kararı |
| 2 | Toplamayı sürdürme; PII temizliği; kurallı etiketleme; kopya/ürün gruplama; test kümesini elle etiketleme | 12 | Sürüm numaralı temiz veri, etiket yönergesi, sabit test seti | Hedef veri sayısı veya yedek veriyle alt sınırın sağlanması |
| 3 | TF‑IDF taban çizgisi; BERTurk ince ayarı; en fazla iki kontrollü ek deney; ölçüm ve hata dökümü | 12 | Tekrarlanabilir eğitim/değerlendirme komutları, metrik tablosu | Test kümesi bir kez değerlendirilmiş; hata örnekleri türlenmiş |
| 4 | Görülmemiş kategori testi; README, model kartı ve basit demo; veri yayınlama kararı | 12 | İncelenebilir depo, demo, model kartı | Lisans/mahremiyet kararı belgeli; başka biri adımları çalıştırabiliyor |

## 1. Veri kaynağı ve yedek plan

Ana kaynak, gönüllülerin kendi yazdığı anket yorumları olacak. Katılımcıdan satın aldığı bir ürünü kendi sözcükleriyle değerlendirmesini, kategoriyi ve isteğe bağlı 1–5 yıldızı seçmesini iste; platformdan kopyalanmış yorum isteme. Bu yol kullanım koşullarını ihlal eden otomatik toplamayı önler ve kaynak izinlerini açık tutar. Formda veri amacı, saklama süresi, paylaşım biçimi ve geri çekilme yöntemi anlaşılır biçimde yazılmalı; aydınlatma ile gerekiyorsa belirli amaçlı açık rızayı ayrı ele al. KVKK’nın açık rızayı belirli konuya bağlı ve bilgilendirilmiş iradeyle ilişkilendirdiği dikkate alınmalı; metin ve uygulama için güncel kurallar ayrıca kontrol edilmeli. KVKK açık rıza rehberi

B planı, UCI “Turkish User Reviews” veri setinden yorum metinlerini alıp kendin etiketlemek. UCI sayfası 37.056 Türkçe ürün yorumu ve CC BY 4.0 lisansı bildiriyor; yine de ilk hafta sonunda sayfayı, alan şemasını, atıf şartını ve lisansın güncel halini kontrol et. Veri setinin yıldız veya sentiment etiketi sunduğunu varsayma: etiket yoksa 1.200–1.500 yorumu elle etiketle, yoksa ikili etiket alanı kullanılabilir mi diye incele. UCI veri seti

Kullanım koşulları filtresi: Trendyol, Hepsiburada veya başka bir siteden kazıma yapılmayacak. İleride resmi API ya da yazılı izinli bir kaynak düşünülürse önce API sözleşmesi/izin kapsamı, kullanım koşulları, robots.txt ve yeniden dağıtım şartları kontrol edilir; robots.txt tek başına kullanım izni sayılmaz. Hukuki sonuç çıkarmak yerine, belirsizlikte veri alınmaz ve gerekiyorsa uzman görüşü istenir.

## 2. Miktar ve denge

Hedef 2.000, alt sınır 1.200 kullanılabilir yorum olsun. Hedef, eğitim, doğrulama, test ve kategori dışı sınamaya örnek bırakır; alt sınırda kapsamı daraltıp belirsiz örnekleri daha az inceleyerek çalış. Olumsuz azınlıkta kalırsa anketi özellikle olumsuz deneyim yaşamış alıcılara ulaştır; her sınıfta en az 600 etiketli örnek hedefle. Veri toplamayı buna göre sürdür, fakat test kümesindeki gerçek sınıf oranını koru ve eğitimde sınıf ağırlığı kullan; testte yapay dengeleme yapma.

## 3. Etiketleme ve test kümesi

Etiket, yorumun genel ürün deneyimini anlatan elle denetlenmiş ikili sentiment olsun. Yıldızları yalnızca aday etiket ve gürültü analizi için kullan: örneğin 1–2 negatif, 4–5 pozitif, 3 karışık/kararsız. 3 yıldızları otomatik olarak iki sınıftan birine zorlamayıp ana ikili eğitimden çıkar; yıldız ile metin uyuşmazlıklarını ayrıca say ve örnekle. Böylece yıldız etiketinin ne kadar hatalı olabileceği, elle doğrulanmış bir örneklemde gözlenir.

Test için 300 yorumu elle etiketle ve dondur. Her yorumda olumlu/olumsuz/karışık/karar verilemez yönergesini uygula; karışık veya alaycı metinde açık genel yargı yoksa karar verilemez de. Tek kişi tutarlılığını ölçmek için bu 300 örneğin rastgele 60’ını en az bir hafta sonra kimliksiz biçimde yeniden etiketle; yüzde uyum ve Cohen’s kappa’yı raporla. Teste ayrılan örnekleri etiketleme yönergesi netleşince seç, model sonuçlarını gördükten sonra etiketleri değiştirme.

## 4. Veri ayrımı ve sızıntı

Bölmeyi ürün grubu üzerinden yap. Aynı ürünün yorumlarını tek grupta tut; metinleri küçük harfe çevirip boşluk/noktalama normalize ettikten sonra tam ve yaklaşık kopyaları bul, kopya gruplarını da birlikte böl. Train/validation/test oranını yaklaşık 70/15/15 tut; nadir kategoriler için oranı belgeleyerek ayarla. Ayrım listesi ve grup kimlikleri depoda tekrar üretilebilir olsun.

## 5. Modelleme ve Türkçe yazım

Taban çizgisi TF‑IDF + lojistik regresyon; ana model ince ayarlı BERTurk olsun. Başta dbmdz/bert-base-turkish-cased model kartı, lisansı ve güncel erişimi kontrol edilsin; sayfa MIT lisansı bildiriyor. BERTurk model kartı Türkçe eklemeler için BERTurk’ün alt kelime tokenizasyonunu koru; kök bulma/ek silme uygulama. Yazım hatalarını ve “ğ/g”, “ş/s” gibi varyantları agresif biçimde tekleştirme; önce orijinal metni kullan, yalnızca boşluk, HTML ve görünür PII temizliği yap.

Yalnızca iki ek deney: (1) eğitim verisinde sınıf ağırlıklı kayıp ve ağırlıksız kayıp karşılaştırması, azınlık sınıfı geri çağırımının dengesini sorar; (2) yalnızca eğitimde kontrollü yazım varyantı artırımı, g/ğ ve s/ş varyantlarına dayanıklılık getirip getirmediğini sorar. İkisi de aynı sabit bölmede, aynı ana metrikle kıyaslanmalı.

## 6. Değerlendirme ve hata analizi

Ana metrik macro‑F1 olsun. Sınıf frekansını eşit ağırlıklandırdığı için olumsuz yorum azlığında accuracy’nin gizleyebileceği zayıf sınıf performansını görünür kılar. Macro‑F1 yanında sınıf bazlı precision/recall, karışıklık matrisi ve accuracy raporla; farkları test belirsizliğiyle birlikte sun, başarı garantisi verme.

Hata analizi dört grupta yapılmalı: olumsuzluk ekleri (“güzel değil”), alaycılık, karışık yorumlar ve çok kısa yorumlar. Her gruptan en az 20 örnek varsa örnek sayısını ve yanlış pozitif/negatifleri ayrı göster; az örnek varsa sayıyı bildir. Eğitimde hiç görülmeyen bir ürün kategorisini baştan test grubu olarak ayır; bu kategorideki sonuçları ana test başarısı gibi sunma, alan kayması sınaması olarak adlandır.

## 7. Sunum ve tekrar üretilebilirlik

README sırası: proje amacı ve kapsam; veri kaynağı/izin ve lisans; veri sözlüğü ve etiket yönergesi; kurulum ve tek komutla eğitim; veri bölme ve sızıntı kontrolleri; taban çizgisi ile BERTurk sonuçları; hata analizi ve kategori dışı test; demo; sınırlamalar ve atıf. Basit demo, tek metin girildiğinde sınıf ve kalibre edilmemiş skor gösteren yerel bir arayüz olsun; kullanıcı girdisini kaydetmesin.

Model kartı, amaçlanan kullanım, kapsam dışı kullanım, veri kökeni, etiketleme, metrikler, hata türleri, bilinen sınırlamalar ve lisansları kapsasın. Ham yorumları yayımlamadan önce katılımcı izni, lisans ve kişisel veri riski değerlendirilsin; paylaşım hakkı net değilse yayımlama. Tekrar üretilebilirlik için veri şeması, anonim örnekler/özet istatistikler, kaynak sürüm/erişim tarihi, hash’ler, bölme kimlikleri ve eğitim kodu yayımlanabilir; ham metin depoda bulunmadan da eğitim yeniden üretme adımları açıklanır. BERTurk farkı belirsizlik aralığında küçükse bunu “belirgin üstünlük gözlenmedi” diye yaz; TF‑IDF’i daha basit ve yeterli seçenek olarak koru.

## En büyük üç risk

1. Yetersiz veya tek taraflı yanıt: İlk belirtisi haftanın sonunda 100 yorumun ya da olumsuz sınıfın yarısının bile olmaması. Hedefli katılımcı çağrısı yap; 1. hafta sonunda UCI yedek planına geç.
2. Etiket gürültüsü: Yıldız-metnin çelişkisi veya tekrar etiketlemede düşük uyum. Belirsiz örnekleri ayır, yönergeyi düzelt ve kappa/uyumu açıkça raporla.
3. Ürün sızıntısı ve aşırı iyimser sonuç: Kopya veya ürün benzerliği iki kümeye dağılmış görünür. Ürün/kopya gruplarını ayırmadan eğitim yapma; kategori dışı sonucu ayrıca göster.

## İlk 3 gün

1. Gün: Veri şemasını ve dört etiketli karar yönergesini yaz; UCI sayfasında güncel lisans, alanlar ve atıfı kontrol et.
2. Gün: Anket metnini hazırla; e-posta, kullanıcı adı, sipariş numarası ve serbest kimlik bilgisini isteme; ham yorumların paylaşım şartını açıkla.
3. Gün: 20 kişilik pilot çağrısı yap; 10–20 örneği etiketle, kararsızlıkları yönergeye ekle ve pilot sonrası formu sabitle.
