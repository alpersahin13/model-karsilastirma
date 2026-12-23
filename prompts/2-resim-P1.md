# 2-resim-P1

## Yapay zekaya ne dedim

Kullandığım yapay zeka: (eklenecek)

```
Verdiğim görev için en iyi promptu yaz.
Görev: Bir sinir ağı şeması (SVG kodu olarak)
```

## Aldığım prompt

```
Tam bağlantılı (fully connected) bir yapay sinir ağını gösteren bir SVG şeması çiz. Şema, konuya yeni başlayanlara yönelik bir sunumda kullanılacak: izleyici katmanları ve verinin soldan sağa aktığını ilk bakışta anlamalı.

## Ağ yapısı
| Katman | Nöron | x | y değerleri |
|---|---|---|---|
| Giriş | 3 | 130 | 160, 240, 320 |
| Gizli 1 | 4 | 310 | 120, 200, 280, 360 |
| Gizli 2 | 4 | 490 | 120, 200, 280, 360 |
| Çıkış | 2 | 670 | 200, 280 |

Her nöron, bir sonraki katmandaki tüm nöronlara bağlanır: 12 + 16 + 8 = toplam 36 çizgi. Hiçbirini atlama, "..." veya yorum satırıyla kısaltma.

## Yerleşim
- viewBox="0 0 800 500"; sabit width/height verme, şema ölçeklenebilsin.
- Nöronlar 22 yarıçaplı daireler.
- Çizim sırası: arka plan, bağlantılar, nöronlar, yazılar. Çizgiler dairelerin üstüne binmemeli.
- Başlık: "Yapay Sinir Ağı", üstte ortalanmış (y=50).
- Katman adları her sütunun altında, aynı hizada (y=430): "Giriş Katmanı", "Gizli Katman 1", "Gizli Katman 2", "Çıkış Katmanı".
- Giriş nöronlarının içinde x₁, x₂, x₃; çıkış nöronlarının içinde y₁, y₂ yazsın. Gizli nöronlar boş kalsın.
- Hiçbir yazı başka bir öğeyle çakışmamalı.

## Stil
- Düz ve sade: gradyan, gölge ve animasyon yok.
- Arka plan beyaz. Giriş #2563EB, gizli katmanlar #64748B, çıkış #C2410C.
- Bağlantılar ince (1-1.5 px) ve açık gri (#CBD5E1); nöronların önüne geçmemeli.
- Nöron içi yazılar beyaz, diğer yazılar #1E293B; sans-serif, en az 14 px.

## Teknik gereksinimler
- Geçerli ve tek başına çalışan SVG: xmlns tanımlı, dış font, görsel veya script yok.
- Her katmanı ve bağlantı grubunu anlamlı id'li bir <g> içine al; ortak stilleri <g> üzerinde tanımla.
- Erişilebilirlik için role="img" ile Türkçe <title> ve <desc> ekle.

## Çıktı
Yalnızca SVG kodunu tek bir kod bloğunda ver. Göndermeden önce 13 daire ve 36 çizgi olduğunu kontrol et.
```
