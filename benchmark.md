# **Benchmark Araştırması**

## **1. LMArena**
- **Ne ölçüyor:** İnsanlar iki modelin cevabını hangi modelin olduğunu görmeden okuyup hangisinin daha iyi olduğuna dair oy veriyor. Bu oylardan modellerin bir sıralaması çıkıyor. Sitede metin, WebDev, görüntü gibi ayrı kategoriler bulunuyor.
- **Zayıf yanı:** Modeller doğru ya da yanlış diye puanlamıyor. Sıralamada üstte olan modeller genelde en çok beğenilen modeller oluyor. Uzun ya da güzel biçimlendirilmiş cevap, doğru ama kısa cevaba göre oy kazanabilir. Oy veren kişilerin ne sorduğu tam olarak bilinmiyor. Benim hazırlatmak istediğim nispeten basit işlerimi rahatça temsil etmeyebilir.
- **Konularımla ilgisi:** Özellikle ürün konum için uygundur çünkü yazı kalitesi insan tercihiyle ölçülüyor. Beş modelim de listede bulunuyor.
- **Kaynak:** https://arena.ai/leaderboard

## **2. Artificial Analysis**
- **Ne ölçüyor:** Modelleri kalite, fiyat ve hız açısından karşılaştırıyor. Kalite için tek bir **zeka endeksi** puanı veriyor.
- **Zayıf yanı:** Tek bir endeks puanı her türlü işimizi temsil edemez. Hazırladığım dört işimde bir model daha iyi, bir başka modelde daha kötü çıkabilir ama bu endekste görünmez. Ayrıca fiyatlar API fiyatıdır ama ben modelleri sohbet ekranından kullanıyorum.
- **Konularımla ilgisi:** Özellikle maliyet (`maliyet.md`) kısmı olmak üzere dört konumun hepsini kapsıyor. Beş modelim de listede bulunuyor.
- **Kaynak:** https://artificialanalysis.ai/leaderboards/models

## **3. Terminal-Bench 2.1**
- **Ne ölçüyor:** Yapay zeka ajanlarının terminalde kod derleme, sunucu kurulumu ve güvenlik işleri gibi baştan sona yaptığı işleri ölçüyor.
- **Zayıf yanı:** Puanlar şirketlerin kendi bildirdiği doğrulanmamış puanlardır. Yani bağımsız biri kontrol etmiyor. Ayrıca ölçtüğü işler benim terminal quiz oyunumdan çok daha büyük boyutludur.
- **Konularımla ilgisi:** Proje konum ve kodla ilgili işlerle uyumludur. Büyük boyutlu işlerde kullanılmasından dolayı uyumu daha gevşek. Ben de bunu karşılaştırmada yorumlayacağım. Beş modelim de listede bulunuyor.
- **Kaynak:** https://llm-stats.com/benchmarks/terminal-bench-2.1

## **Modellerin Sürümleri**
Benchmark sayfalarında modellerin sürümleri farklı yazıyor. Sohbet ekranında kullandığım sürüm benchmark'taki sürümle birebir aynı olmayabilir. Hangi sürümü kullandığımı `maliyet.md` dosyasında yazdım.

## **Kendi sonucumla karşılaştırma**
