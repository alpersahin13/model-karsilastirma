# **Benchmark Araştırması**

## **1. LMArena**
- **Ne ölçüyor:** İnsanlar iki modelin cevabını, hangi modele ait olduğunu görmeden okuyup hangisinin daha iyi olduğuna dair oy veriyor. Bu oylardan modellerin bir sıralaması çıkıyor. Sitede metin, WebDev, görüntü gibi ayrı kategoriler bulunuyor.
- **Zayıf yanı:** Modelleri doğru ya da yanlış diye puanlamıyor. Sıralamada üstte olan modeller genelde en çok beğenilen modeller oluyor. Uzun ya da güzel biçimlendirilmiş cevap, doğru ama kısa cevaba göre daha çok oy kazanabilir. Oy veren kişilerin ne sorduğu tam olarak bilinmiyor. Benim nispeten basit işlerimi tam temsil etmeyebilir.
- **Konularımla ilgisi:** Özellikle ürün konum için uygun çünkü yazı kalitesi insan tercihiyle ölçülüyor. Beş modelim de listede bulunuyor.
- **Kaynak:** https://arena.ai/leaderboard

## **2. Artificial Analysis**
- **Ne ölçüyor:** Modelleri kalite, fiyat ve hız açısından karşılaştırıyor. Kalite için tek bir **zeka endeksi** puanı veriyor.
- **Zayıf yanı:** Tek bir endeks puanı her türlü işi temsil edemez. Dört konumdan birinde iyi olan model başka birinde daha kötü çıkabilir ama bu, endekste görünmez. Ayrıca fiyatlar API fiyatıdır. Ben modelleri sohbet ekranından kullanıyorum.
- **Konularımla ilgisi:** Başta maliyet (`maliyet.md`) kısmı olmak üzere dört konumun hepsiyle ilgili. Beş modelim de listede bulunuyor.
- **Kaynak:** https://artificialanalysis.ai/leaderboards/models

## **3. IFBench**
- **Ne ölçüyor:** Model verdiğin kurala uyuyor mu ona bakıyor. Yazının güzel olup olmadığıyla ilgilenmiyor.
- **Zayıf yanı:** içeriğin doğru ya da kaliteli olmasına bakmadan sadece kurala bakıyor. Ayrıca kullandığım model sürümleri listede olmayabilir.
- **Konularımla ilgisi:** Dört konumda da net şartlar var. Beş şirketin modelleri sitede seçilebiliyor.
- **Kaynak:** https://artificialanalysis.ai/evaluations/ifbench

## **Kendi sonucumla karşılaştırma**

Kendi puanlarımda beş modelin de tamamladığı üç konuyu (Kod, Ürün, Proje) kullandım, 60 üzerinden.

| Model | Benim puanım (60) | Artificial Analysis zeka endeksi | Endekste baktığım sürüm |
|---|---|---|---|
| Claude | 56 | 65 | Claude Opus 5.6 Max |
| Gemini | 54 | 59 | Gemini 4 Neon Xhigh |
| ChatGPT | 51 | 24 | GPT-6 Luna Max |
| DeepSeek | 41 | 40 | DeepSeek V4.1 Flash Max |
| Grok | 38 | 34 | Grok 4.7 Xhigh |

- **Uyuşan yer:** İlk iki sıra aynı, Claude birinci, Gemini ikinci. DeepSeek ile Grok'un kendi aralarındaki sırası da aynı.
- **Ayrılan yer:** ChatGPT benim puanlarımda üçüncü, endekste ise bu beş model arasında sonuncu.
- **Neden olabilir:** Endeks zor testlerle ölçüyor, benim konularım ise daha basit ve günlük işler. Basit işlerde küçük bir model de iyi sonuç verebiliyor.
- **IFBench ile fark:** IFBench'te gördüğüm en yüksek puan Grok'undu (Grok 4.3, 83,3). Benim konularımda ise Grok, Ürün P1 ve P2 ile Proje P1 ve P2'nin dördünde de istenen kelime sınırının altında kaldı. Yani kurala uyma konusunda IFBench benim sonucumla uyuşmadı.
- **Dikkat edilmesi gereken:** Benchmarklar modelleri API ile ve belirli ayarlarla test ediyor. Ben sohbet ekranını kullandım, bu yüzden sürüm ve ayarlar birebir aynı değil. DeepSeek ve Grok'un sohbet ekranında tam sürümü göremediğim için endekste listelenen sürümlerine baktım. Ayrıca puanları tek kişi olarak ben verdim.

Endeks puanlarına 25 Aralık 2026'da baktım.
