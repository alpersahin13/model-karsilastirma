Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

## Özet

Altı haftada, mevcut 20.000 Türkçe e-ticaret yorumundan yıldız puanlarını zayıf etiket olarak kullanıp önce TF-IDF (terim sıklığı–ters doküman sıklığı) + lojistik regresyon (logistic regression) temel modelini kuracağım. Doğrulama sonuçlarına göre gerekirse Türkçe için uygun, lisansı ve güncelliği kontrol edilmiş önceden eğitilmiş bir transformer modelini ince ayar (fine-tuning) ile karşılaştıracağım. Çıktı, etiket ve güven skoru döndüren, düşük güvenli tahminleri insan incelemesine yönlendiren basit bir HTTP API (uygulama programlama arayüzü) olacak.

## Varsayımlar

- 20.000 yorumun metin ve 1–5 yıldız alanları mevcut; yıldız dağılımı bilinmiyor, 1–2 ve 4–5 yıldızların model için yeterli olduğu varsayılıyor.
- Yorumlarda sipariş numarası, ad, telefon, e-posta gibi kişisel veriler olabilir; bunlar kullanılmadan önce maskelenecek.
- Destek ekibi için “olumsuz”un anlamı: ürün, kargo, iade veya hizmetle ilgili eyleme dönük bir şikâyet içermesi.
- Kalıcı bulut sunucusu bütçesi yok; API dizüstünde çalıştırılabilir teslim edilecek, üretim ortamına taşıma kapsam dışı.
- Model adı seçilmeden önce her adayın lisansı ve güncelliği kontrol edilecek; bu planda belirli veri seti veya model adı taahhüt edilmiyor.

## Takvim

| Hafta | Yapılacak iş | Somut çıktı | Sonraki aşamaya geçme ölçütü |
|---|---|---|---|
| 1 | Veri envanteri, kişisel veri maskeleme, yinelenen metinleri bulma, etiket politikası ve manuel denetim örneklemi | Veri sözlüğü, temizlenmiş veri, yinelenen gruplar, 300 yorumluk denetim seti | Yinelenenler gruplanmış; denetim seti etiketlenmiş; eğitim/doğrulama/test planı yazılı |
| 2 | Temel model: TF-IDF + lojistik regresyon; sınıf ağırlıkları ve katmanlı ayrım | Temel model raporu, karışıklık matrisi, sınıf bazlı kesinlik/duyarlılık | Model tekrar üretilebilir; doğrulama sonuçları kayıtlı |
| 3 | Hata analizi, güven eşiği kalibrasyonu, nötr/karışık/alaycı örneklerin incelenmesi | Hata taksonomisi, eşik değeri, düzeltme listesi | Negatif duyarlılık ve kesinlik dengesi proje amacına uygun seçilmiş |
| 4 | Gerekirse Türkçe önceden eğitilmiş transformer ince ayarı; temel modelle karşılaştırma | Model karşılaştırma raporu | Karar ölçütü karşılanırsa transformer, değilse temel model seçilir |
| 5 | Basit API, güven skoru ve düşük güven yönlendirmesi; günlük kaydı | Dizüstünde çalışan API ve kullanım notu | API etiket + güven döndürüyor; düşük güven insan kuyruğuna gidiyor |
| 6 | Kilitli test değerlendirmesi, son hata analizi, dokümantasyon | Final raporu, API paketi, bilinen sınırlar | Test sonuçları ve sınırlamalar yazılı; teslim edilebilir |

## Problem tanımı ve etiket politikası

Nötr, karışık ve alaycı metinleri zorla iki sınıfa sokmak etiket gürültüsü üretir. Önerim “eyleme dönük olumsuzluk” politikası: metin ürün, kargo, iade veya hizmetle ilgili somut bir şikâyet içeriyorsa olumsuz; yalnızca olumlu ifade varsa olumlu; nötr, karışık ama şikâyeti belirsiz veya alaycı olduğu için güven düşükse belirsiz etiketiyle insan incelemesine gider. Örneğin “kargo hızlı ama ürün bozuk” olumsuz sayılır; “fena değil” belirsiz kalır. Gerekçe: destek ekibi ancak eyleme dönük şikâyetle ilgilenir; belirsizleri otomatik olumsuz saymak yanlış pozitifi, otomatik olumlu saymak yanlış negatifi artırır.

## Veri

Veri şirketin mevcut 20.000 yorumundan gelecek; dış veri kullanılmayacak. Eğitim etiketi için 1–2 yıldız olumsuz, 4–5 yıldız olumlu kabul edilecek; 3 yıldızlar ilk eğitimde dışarıda bırakılıp belirsiz/insan kuyruğu için ayrılacak. Etiket kalitesi 300 yorumluk katmanlı manuel denetimle ölçülecek; 50 yorum bir hafta sonra yeniden etiketlenip tutarlılık katsayısı hesaplanacak. Metin yıldızla çelişiyorsa kayıt eğitimden çıkarılacak veya manuel etiketlenecek. Sınıf dengesizliği için katmanlı ayrım ve sınıf ağırlıkları kullanılacak; doğruluk yerine sınıf bazlı metrikler raporlanacak. Yinelenen ve neredeyse yinelenen metinler normalize edilip hash ve benzerlikle gruplanacak; aynı grup farklı bölümlere düşmeyecek. Kişisel veriler düzenli ifadelerle maskelenecek, ham veri paylaşılmayacak; Colab’da yalnızca gerekli dosyalar tutulacak.

## Modelleme

İlk model TF-IDF + lojistik regresyon olacak; hızlı, yorumlanabilir ve 10 saat/hafta için uygun. Doğrulama sonuçları yetersizse Türkçe metinlerle eğitilmiş, lisansı ve güncelliği kontrol edilmiş bir transformer adayı ince ayar edilecek. Karar ölçütü: transformer, doğrulama negatif duyarlılığını temel modele göre en az 5 puan artırır, negatif kesinliği 2 puandan fazla düşürmez ve dizüstü/Colab çıkarım süresi kabul edilebilir kalırsa seçilir; aksi halde temel model korunur. Bu, karmaşık modelin ek maliyetini ölçülebilir kılar.

## Değerlendirme

Ana metrik negatif sınıf duyarlılığı (recall) olacak; yanlış negatif, mutsuz müşterinin destek ekibine hiç ulaşmaması demektir. Negatif kesinlik (precision) destek kuyruğundaki gürültüyü sınırlamak için izlenecek; ayrıca makro-F1 ve PR-AUC raporlanacak. Doğruluk tek başına kullanılmayacak. Yanlış pozitif destek ekibine gereksiz iş yükü; yanlış negatif müşteri kaybı ve itibar riski doğurur, bu yüzden negatif duyarlılık önceliklidir. Veri önce yinelenen gruplara göre ayrılacak; eğitim %70, doğrulama %15, test %15 olacak. Ön işleme, TF-IDF sözlüğü ve eşik yalnızca eğitim/doğrulama ile belirlenecek; test bir kez kullanılacak. Hata analizi ayrı adım: yanlış sınıflanan 150 yorum nötr, karışık, alaycı, yazım hatası ve etiket gürültüsü kategorilerine ayrılacak; düzeltmeler teste dokunmadan yapılacak.

## Kullanıma alma

API, model dosyası ve sürüm bilgisiyle dizüstünde çalışan basit bir HTTP servisi olarak paketlenecek. Tahmin, etiket ve güven skoru döndürecek. Doğrulamada seçilen eşiğin altındaki tahminler ile “belirsiz” kuralına takılanlar otomatik olarak destek ekibine gitmeyecek; insan inceleme kuyruğuna düşecek. Yalnızca yüksek güvenli olumsuzlar destek ekibine iletilecek. Performans düşüşü haftalık örnek denetimle izlenecek: düşük güven oranı, olumsuz tahmin oranı ve manuel düzeltme oranı temel çizgiden belirgin saparsa model yeniden değerlendirilecek.

## Riskler

- Yıldız etiket gürültüsü: Metinle yıldız çelişirse erken belirti manuel denetimde düşük tutarlılıktır; önlem çelişkili kayıtları dışlamak ve denetim örneklemini büyütmektir.
- Yanlış negatifler: Destek ekibine ulaşmayan şikâyetlerde artış; önlem negatif duyarlılık önceliği, düşük güveni insana yönlendirme ve haftalık örneklemedir.
- Nötr/karışık/alaycı metinler: Hata analizinde bu kategorilerin yoğunlaşması; önlem belirsiz etiketi ve manuel kuyruk, zorla iki sınıfa sokmamaktır.
- Veri sızıntısı: Yinelenen yorumların bölümler arasında kalması; önlem gruplu ayrım ve testin kilitlenmesidir.
- Colab süre/session sınırı: Eğitimin yarıda kalması; önlem küçük deneyler, ara çıktı kaydı ve temel modele dönüş planıdır.

## Kapsam dışı

Kalıcı bulut dağıtımı, CRM’e otomatik entegrasyon, çok sınıflı duygu analizi, çok dilli model, aktif öğrenme döngüsü, dashboard ve 7/24 izleme bu altı haftalık kapsamda değil.

## İlk 3 gün

1. Gün: 20.000 yorumu kaynak, yıldız ve metin alanlarıyla envanterle; kişisel veri maskesi için düzenli ifade listesi çıkar.
2. Gün: Yinelenen metinleri normalize edip grupla; 300 yorumluk katmanlı denetim örneğini seç ve etiket politikasını yaz.
3. Gün: Eğitim/doğrulama/test ayrımını yinelenen gruplara göre kur; TF-IDF + lojistik regresyon temel deney iskeletini çalıştırıp ilk karışıklık matrisini kaydet.
