# Kod konusu: test notları

Kodları Claude'a çalıştırttım: her promptun kuralları için küçük testler hazırladı ve beş modele de aynı testleri uyguladı. Claude karşılaştırdığım modellerden biri olduğu için bunu burada belirtiyorum. Bunlar puan değil, puanlarken kullanacağım notlar.

| Model | P0: Türkçe harf testi | P1: 8 kural | P2: 9 kural | P3: 7 kural |
|---|---|---|---|---|
| Claude | Geçti | 8/8 | 9/9 | 7/7 |
| ChatGPT | Geçti | 8/8 | 8/9 | 7/7 |
| Gemini | Geçti | 8/8 | 8/9 | 7/7 |
| Grok | Hatalı | 7/8 | 9/9 | 6/7 |
| DeepSeek | Hatalı | 8/8 | 9/9 | 6/7 |

## P0
- Test metni: "Işık ışık IŞIK İzmir izmir"
- Grok "ışık" kelimesini 3 ayrı kelime saydı. DeepSeek ayrıca "İzmir" kelimesini "i" ve "zmir" diye böldü.
- Grok ve DeepSeek'in cevaplarında yazan örnek çıktılar, kod çalıştırılınca çıkan sonuçla aynı değildi.
- Gemini kodun ardından bir soru sordu. Eşitlik için yalnızca ilk cevabını kullandım.

## P1
- Grok düz (') ve kıvrık (’) kesme işaretini ayrı saydı. P0'daki "ışık" hatası bu promptta düzeldi.

## P2
- ChatGPT ve Gemini "1990'larda" ifadesinden kalan "larda" ekini kelime saydı.
- Grok ve DeepSeek 9 testi geçti, ama testlerin dışında tırnak içindeki ilk kelimeyi kaybettikleri görüldü ('Kedi geldi' → "Kedi" sayılmıyor).
- DeepSeek'in "Counter eşitlikte ilk geçiş sırasını korumaz" açıklaması yanlış.

## P3
- Grok ve DeepSeek eşit kelimeleri Türkçe alfabeye göre sıralamadı ("çam" ve "şal", "zil"den sonra geldi).
- Grok'un yazdığı örnek çıktılardan biri kodun gerçek sonucuyla aynı değildi.

## Konu değişikliği
İlk kod konum şifre gücünü değerlendiren bir fonksiyondu. ChatGPT bu görevi reddettiği için konuyu değiştirdim.
