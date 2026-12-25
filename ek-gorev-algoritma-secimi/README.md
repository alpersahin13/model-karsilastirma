# Algoritma seçimi

3 farklı makine öğrenmesi problemi için scikit-learn'ün algoritma haritasına bakarak birer algoritma seçtim ve her birini bir alternatifle karşılaştırdım. Kodu Claude'un yardımıyla yazdım.

| Problem | Veri | Seçtiğim algoritma | Alternatif | Neden | Metrik | Sonuç |
|---|---|---|---|---|---|---|
| **Sınıflandırma:** Tümör iyi huylu mu, kötü huylu mu? | 569 hasta, 30 ölçüm | Lojistik regresyon | Karar ağacı | Veri küçük ve cevap iki seçenekli. Hızlı çalışır. | F1, büyük olan iyi | **0,979** / 0,913 |
| **Regresyon:** Diyabet bir yılda ne kadar ilerler? | 442 hasta, 10 özellik | Ridge regresyon | Rastgele orman | Veri küçük. Ridge, az veride ezberlemeyi azaltan basit bir model. | Ortalama hata (MAE), küçük olan iyi | **44,6** / 47,2 |
| **Kümeleme:** Şaraplar kimyasal özelliklerine göre 3 gruba ayrılır mı? | 178 şarap, 13 özellik | K-Means | Hiyerarşik kümeleme | Kaç grup aradığım belli (3) ve veri küçük. | Gerçek gruplarla uyum, 1'e yakın olan iyi | **0,897** / 0,790 |

Sonuç sütununda ilk sayı seçtiğim algoritmanın, ikinci sayı alternatifin sonucu.

## Nasıl çalıştırılır

```
pip install scikit-learn
python algoritma_secimi.py
```

Veri setleri scikit-learn ile hazır geliyor, ayrıca indirmek gerekmiyor.

## Notlar

- Sınıflandırma ve regresyonda veriyi 5 parçaya böldüm, her seferinde bir parçayı test için kullandım ve ortalamayı aldım.
- Kümelemede gerçek grupları modele vermedim, sadece sonucu kontrol etmek için kullandım.
- Regresyondaki fark küçük, bu yüzden Ridge kesin olarak daha iyi denemez.
- Veri setleri küçük. Daha büyük bir veride sonuç değişebilir.

## Kaynak

- [scikit-learn: doğru algoritmayı seçme haritası](https://scikit-learn.org/stable/machine_learning_map.html)
