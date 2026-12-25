Model ve sürüm: Grok (Hızlı)

## Özet

Bu plan, Türkçe ürün yorumlarını olumlu/olumsuz ayıran bir portföy projesi için 4 haftalık, tek kişilik bir yol haritası sunar. Veri toplama, etiket kalitesi, temel model ve ince ayarlı Türkçe BERT karşılaştırması, hata analizi ve tekrarlanabilir sunum odaklıdır. Toplam iş yaklaşık 48 saate sığacak şekilde tasarlandı; teknik yöneticinin depoyu incelerken veri kararlarını ve sorgulamayı da görmesi hedeflenir. Başarı oranı vaat edilmez; performans temel modele göre değerlendirilir.

## Takvim

| Hafta | İşler | Tahmini saat | Somut çıktı | Sonraki haftaya geçme ölçütü |
|---|---|---|---|---|
| 1 | Veri kaynağı araştırma, toplama veya B planına geçiş, temel temizleme, yıldız dağılımı inceleme | 12 | En az 3.000 etiketli yorum + veri özeti notu | Yeterli ve dengeli veri elde edilmiş veya B planı aktif |
| 2 | Etiket gürültüsü ölçümü, train/val/test ayrımı, TF-IDF + lojistik regresyon temel model | 12 | Temel model metrikleri + hata örnekleri listesi | Temel model çalışıyor ve metrikler kayıtlı |
| 3 | BERTurk ince ayarı, en fazla iki ek deney, hata analizi (yorum türlerine göre) | 14 | İnce ayarlı model + karşılaştırma tablosu + hata analizi notu | Ana metrikler ve hata kalıpları belgelenmiş |
| 4 | Görülmemiş kategori testi, API/demo, README, model kartı, son düzenleme | 10 | Çalışan demo + tamamlanmış depo | Depo dışarıdan incelenebilir durumda |

## 1. Veri kaynağı

Yorumlar, kullanım koşulları, robots.txt ve KVKK açısından açıkça izin veren kaynaklardan toplanacak. Resmi API’si olan veya araştırma amaçlı paylaşımına izin veren platformlar tercih edilecek; koşulların yasakladığı sitelerden veri kazıma yapılmayacak. Kullanıcı adı, e-posta gibi kişisel veriler hiç toplanmayacak, yalnızca yorum metni ve yıldız puanı alınacak. Birinci haftanın sonunda en az 3.000 temiz yoruma ulaşılamazsa B planı devreye girecek: lisansı araştırma ve portföy kullanımına uygun, halka açık bir Türkçe duygu analizi veri setine geçilecek (lisans ve güncel durum mutlaka kontrol edilecek).

## 2. Veri miktarı

Hedef 5.000–7.000 yorum, alt sınır 3.000’dir. Bu miktar temel model ve ince ayar için yeterli sinyal sağlar, tek kişiyle yönetilebilir ve dengesizliği kontrol etmeye imkân tanır. Olumsuz yorumlar azınlıkta kalacağı için toplama sırasında düşük yıldızlı (1-2) yorumlar bilinçli olarak daha fazla hedeflenecek; yine de yetmezse eğitimde class_weight uygulanacak.

## 3. Etiketleme

Yıldız puanı ana etiket kaynağı olacak (1-2 olumsuz, 4-5 olumlu). 3 yıldızlılar eğitimden çıkarılacak çünkü gürültü oranı yüksektir. Karışık yorumlar (“ürün güzel ama kargo berbat”) olumsuz sayılacak; projenin şikâyet yakalama amacına daha uygundur. Alaycı yorumlar yıldızına göre bırakılacak. Gürültüyü ölçmek için rastgele 200 yorum elle yeniden etiketlenecek ve yıldızla uyum oranı kaydedilecek. Test seti 250–300 yorumdan oluşacak ve tamamen elle etiketlenecek. Tek kişi tutarlılığı için aynı 50 yorum 5–7 gün sonra tekrar etiketlenecek; uyum %85’in altındaysa etiket kuralları netleştirilecek.

## 4. Veri ayrımı

Aynı ürünün yorumlarının ve birebir kopyaların hem eğitim hem test setine düşmesi, ürün kimliği (varsa) veya metin hash’i ile gruplanarak önlenecek. Bölünme grup düzeyinde yapılacak; böylece modelin ezberlemesi engellenir ve gerçek genelleme ölçülür.

## 5. Modelleme

Temel model TF-IDF + lojistik regresyon olacak; hızlı, yorumlanabilir ve portföyde “önce basit çözüm” yaklaşımını gösterir. Ana model olarak ince ayarlı bir Türkçe BERT (BERTurk veya eşdeğeri – lisans ve güncel durum kontrol edilecek) kullanılacak. Türkçenin eklemeli yapısı, yazım hataları ve “ğ”/“g” gibi varyasyonlar için agresif kök bulma yerine BERT’in alt kelime (subword) tokenizer’ına güvenilecek; yalnızca küçük harfe çevirme, fazla boşluk ve temel noktalama temizliği uygulanacak. En fazla iki ek deney yapılacak: (1) class_weight’li versus weight’siz eğitim – dengesizliğin etkisini ölçmek için; (2) düşük güven eşiğiyle reddetme – modelin emin olmadığı tahminleri ayırmanın F1’e katkısını görmek için.

## 6. Değerlendirme

Ana metrik olumsuz sınıfın F1 skorudur; çünkü kaçırılan olumsuz yorum (yanlış negatif) portföy amacına daha çok zarar verir. Accuracy tek başına raporlanmayacak. Hata analizi dört gruba ayrılacak: olumsuzluk ekleri içerenler, alaycı görünenler, karışık duygulu olanlar ve çok kısa (≤5 kelime) yorumlar. Ayrıca modelin eğitimde hiç görmediği bir ürün kategorisinden 100–150 yorumla ekstra test yapılacak; böylece domain kayması görünür hale gelecek. İnce ayarlı model temel modele belirgin üstünlük sağlamazsa bu sonuç açıkça yazılacak ve “basit modelin bu veri için yeterli olduğu” portföy anlatısının parçası yapılacak.

## 7. Sunum

README sırasıyla şu bölümleri içerecek: problem tanımı, veri kaynağı ve etik kararlar, etiketleme yöntemi, ayrım stratejisi, modeller ve metrikler, hata analizi, sınırlılıklar, nasıl tekrarlanır. Basit bir canlı demo (Gradio veya Streamlit) eklenecek. Model kartında eğitim verisi, metrikler, bilinen hata kalıpları ve etik notlar yer alacak. Ham yorumların yeniden yayımlanması için kaynak lisansına bakılacak; izin yoksa yalnızca işlenmiş, kişisel veriden arındırılmış özellikler ve toplama/işleme script’i paylaşılarak proje tekrarlanabilir kılınacak.

## Kapsam dışı

Çok dilli modeller, aktif öğrenme, üretim ortamında sürekli yeniden eğitim, kapsamlı veri anonimleştirme boru hattı, kullanıcı arayüzü tasarımı ve A/B testi.

## En büyük 3 risk

- Veri toplama tıkanması: Erken belirti 4–5. günde hâlâ 1.000 altı yorum. Önlem: Hemen B planına geçmek ve hazır veri setinin lisansını kontrol etmek.
- Etiket gürültüsü yüksek çıkması: Erken belirti elle kontrolde %75 altı uyum. Önlem: 3 yıldızlıları tamamen çıkarmak ve test setini büyütmek.
- Zamanın 3. haftada bitmesi: Erken belirti ince ayarın hâlâ başlamamış olması. Önlem: Ek deneyleri iptal edip temel model + hata analizi ile sunuma geçmek.

## İlk 3 gün

1. Kullanım koşulları ve robots.txt açısından güvenli olası kaynakları listele; KVKK ve kişisel veri toplamama kuralını netleştir.
2. Küçük bir pilot toplama dene (200–300 yorum) veya B planı aday veri setlerinin lisans metinlerini oku.
3. Yıldız dağılımını ve ortalama yorum uzunluğunu çıkar; 1-2 / 4-5 dengesini not et.
4. Basit bir temizleme script’i yaz (küçük harf, fazla boşluk, kişisel veri regex’i) ve pilot veriye uygula.

Bu adımlar bitince veri stratejisi netleşmiş ve birinci haftanın geri kalanı için yol açık olacaktır.
