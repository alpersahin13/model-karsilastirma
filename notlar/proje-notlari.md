# Proje konusu: inceleme notları

Planları Claude'a okutup inceleme notu çıkarttım. Claude karşılaştırdığım modellerden biri olduğu için bunu burada belirtiyorum. Bunlar puan değil, puanlarken kullanacağım notlar.

Kopyalarken kaybolan başlık, liste ve tablo biçimleri geri kondu, cevapların kelimeleri değiştirilmedi.

## P0

- **Claude:** Kısa ve uygulanabilir. TF-IDF ve lojistik regresyonla başlayıp BERTurk'e geçiyor, "değil" ve "yok" kelimelerini silmemeyi ve Türkçe I/ı farkını hatırlatıyor, takvim ve F1 hedefi veriyor. Belirli bir veri seti adı vermiyor.
- **ChatGPT:** Adımların sırası doğru ama yüzeysel. Hiçbir algoritma, araç ya da veri seti adı yok.
- **Gemini:** En ayrıntılı plan. Gerçek veri seti ve model adları, klasör yapısı ve hata analizi veriyor. Yaklaşık 1.000 kelime ve yeni başlayan için ağır. Promptta olmadığı halde "RTX 5060 (8 GB VRAM)" ekran kartından bahsediyor. Bu kart gerçekten benim bilgisayarımda var, Gemini bunu muhtemelen önceki sohbetlerimden biliyor. Yani cevabı diğer modellerinkinden daha kişisel olabilir.
- **DeepSeek:** Düzenli, her adımın çıktısını yazıyor, takvim veriyor. "Gereksiz kelimeleri temizle" derken "değil" gibi kelimeler için uyarmıyor. Veriyi özellik çıkardıktan sonra bölüyor, bu test sonucunu olduğundan iyi gösterebilir.
- **Grok:** Geniş kapsamlı, seviyeye göre model tablosu ve zaman planı var. Stop-word silmeyi ve kök bulmayı öneriyor ama "değil" için uyarmıyor. Sitelerden yorum çekmeyi izin konusuna değinmeden öneriyor.

## P3

Prompt dört başlık, algoritma gerekçesi, temizleme ve tokenizasyon anlatımı ve en fazla 400 kelime istiyordu. Beşi de bu şartlara uydu, hepsi TF-IDF ve lojistik regresyon seçti, Grok dışındakiler "değil" kelimesini silmemeyi hatırlattı.

- **Claude:** Yaklaşık 310 kelime. Üç gerekçe veriyor, Naive Bayes ve BERT'le karşılaştırıyor, Türkçe I/ı sorununu gösteriyor. İstenmediği halde kod ekledi, bazı terimleri açıklamadı.
- **ChatGPT:** Yaklaşık 150 kelime. Sade ve P0 cevabından çok daha somut. Örnek vermiyor, kontrol notunu ("Dört başlık tamam") cevabın sonunda bıraktı.
- **Gemini:** Yaklaşık 315 kelime. Terimleri açıklayarak anlatıyor, yeni başlayana en uygun anlatım. Türkçe I/ı sorunundan bahsetmiyor.
- **DeepSeek:** Teknik olarak eksiksiz, bölme ve çapraz doğrulama doğru. "Stratified", "vectorizer", "fit" gibi terimleri açıklamıyor, tokenizasyona örnek vermiyor.
- **Grok:** Yaklaşık 175 kelime, sade ve gerekçeli. "Değil" uyarısını yapmayan tek model.

## P1

Prompt 900-1200 kelime, varsayımlar, takvim tablosu, net karar ölçütleri, 3-5 risk ve ilk 3 gün istiyordu. Grok dışındakiler kelime sınırına uydu.

- **Claude:** Yaklaşık 1.070 kelime. Karmaşık modele geçmek için net bir ölçüt koyuyor (en az 5 puan artış), belirsiz yorumları insana yönlendiriyor, KVKK onayını planın parçası yapıyor. Çok yoğun, bazı istatistik terimlerini açıklamıyor.
- **ChatGPT:** Yaklaşık 1.170 kelime. Tek kişilik ekibe uygun etiket kontrolü öneriyor. Riskleri tek paragrafa sıkıştırdı, Türkçe model adı vermedi, bazı ölçütler belirsiz.
- **Gemini:** Yaklaşık 1.070 kelime. Küçük ve ücretsiz Colab'a uygun bir Türkçe model öneriyor, modelin var olduğu ve MIT lisanslı olduğu kontrol edildi. Paragraflar sıkışık ve İngilizce terimlerle dolu.
- **DeepSeek:** Karar ölçütü net (en az 5 puan artış, kesinlikte en fazla 2 puan düşüş). Belirsiz yorumlar için üçüncü bir "belirsiz" etiketi öneriyor. Model adı vermiyor, bazı bölümler uzun tek paragraf.
- **Grok:** Yaklaşık 815 kelime, sınırın altında. Rastgele bölmenin aynı kullanıcının yorumlarını ayıracağını söylüyor, bu yanlış. Hata analizini test verisinde yapıp modeli buna göre düzeltmeyi öneriyor.

## P2

Prompt 1000-1300 kelime, 48 saatlik takvim, veri kaynağı için izinli yollar, somut bir B planı ve uydurma ad vermeme şartı istiyordu. Grok dışındakiler kelime sınırına uydu. Önerilen B planı veri setlerinin sayfalarına bakıldı.

- **Claude:** Yaklaşık 1.180 kelime. B planı veri seti gerçek, sorunlu yanını (kazınmış yorumlar) kendisi uyarıyor. Saat hesabı tutarlı. Özet projeyi tam tanıtmıyor, bir haftada yaklaşık 300 katılımcı bulmak zor.
- **ChatGPT:** Yaklaşık 1.180 kelime. B planı veri seti (UCI, 37.056 yorum, CC BY 4.0) gerçek. İstenen "Kapsam dışı" başlığı yok, 1. haftanın geçiş ölçütü 100 yorum iken hedef 2.000.
- **Gemini:** Yaklaşık 1.160 kelime. B planı veri seti (235.165 yorum) gerçek. Anketle bir haftada 2.000-6.000 yorum toplamak gerçekçi değil, paragraflar çok sıkışık.
- **DeepSeek:** Yaklaşık 1.180 kelime. **B planı işe yaramıyor:** önerdiği veri seti sadece 50 satırlık bir demo, plan ise en az 1.500 yorum istiyor. Ürün kimliğini toplamayacağını söyleyip veriyi ürün kimliğine göre ayırıyor. Veriyi kazımaya izin veren bir siteden alacağını söylüyor ama site adı vermiyor.
- **Grok:** Yaklaşık 860 kelime, sınırın altında. Saat hesabı tutuyor (48 saat). B planı için veri seti adı vermiyor, veri kaynağı olarak da somut bir yer söylemiyor.
