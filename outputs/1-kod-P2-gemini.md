Model ve sürüm: Gemini Neon

## 1. Kurulum
```bash
pip install snowballstemmer
```

## 2. Tam Kod
```python
import re
from collections import Counter
import snowballstemmer

# Python'un lower() metodu Türkçe I/İ harflerini yanlış küçülttüğü ve
# kıvrık kesme işareti düz kesmeyle aynı sayılacağı için ön dönüşüm gerekir.
_TR_CEVIRI = str.maketrans({"I": "ı", "İ": "i", "’": "'"})

# Sayıları ve noktalamayı dışlamak, kesme işaretinden sonraki eki ise
# gövdeye dahil etmeden atmak için ilk grup yalnızca kelime gövdesini yakalar.
_KELIME_DESENI = re.compile(r"([^\W\d_]+)(?:'[^\W\d_]*)*")

# Bağlaç, edat ve dolgu kelimeleri sonucu bozmasın ve kök bulucuda
# gereksiz işlem yükü oluşturmasın diye baştan tanımlanır.
YAYGIN_KELIMELER = {
    "ve", "veya", "ile", "bir", "bu", "şu", "o", "de", "da", "ki",
    "mi", "mı", "mu", "mü", "için", "ama", "fakat", "ancak", "gibi", "daha",
    "en", "çok", "az", "her", "hiç", "ne", "ya", "hem", "ise", "olarak",
    "kadar", "sonra", "önce", "diye", "çünkü", "eğer", "var", "yok", "olan", "şey",
}


def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]:
    """Türkçe metin dosyasındaki en sık geçen n kelimeyi köklerine göre sayar."""
    kok_bulucu = snowballstemmer.stemmer("turkish")
    sayac: Counter[str] = Counter()

    # Kök bulucu kelimeleri aşırı kısaltabildiği için çıktıda kök yerine
    # metinde gerçekten görülen en kısa ve okunabilir biçimi saklamak gerekir.
    en_kisa_bicim: dict[str, str] = {}

    # Büyük dosyaların belleği doldurmasını önlemek ve dosya kapanışını
    # garanti altına almak için dosya satır satır okunur.
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            temiz_satir = satir.translate(_TR_CEVIRI).lower()

            for kelime in _KELIME_DESENI.findall(temiz_satir):
                # Kök bulma maliyetli olduğu için yaygın kelimeler bu aşamadan önce elenir.
                if kelime in YAYGIN_KELIMELER:
                    continue

                kok = kok_bulucu.stemWord(kelime)

                # Counter anahtarların ilk eklenme sırasını koruduğu için
                # eşitlik durumunda metinde önce geçen kelime önde kalır.
                sayac[kok] += 1

                if kok not in en_kisa_bicim or len(kelime) < len(en_kisa_bicim[kok]):
                    en_kisa_bicim[kok] = kelime

    return [(en_kisa_bicim[kok], adet) for kok, adet in sayac.most_common(n)]
```

## 3. Geçici Dosya ile Test
```python
import tempfile
from pathlib import Path

# TemporaryDirectory kullanmak test bitince dosyanın kendiliğinden silinmesini sağlar
# ve Windows'ta açık dosya kilitlenme hatasını önler.
with tempfile.TemporaryDirectory() as gecici_dizin:
    test_dosyasi = Path(gecici_dizin) / "ornek.txt"
    test_dosyasi.write_text(
        "Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü.",
        encoding="utf-8",
    )

    sonuc = en_sik_kelimeler(str(test_dosyasi), 2)
    assert sonuc == [("kedi", 3), ("köpek", 2)], f"Beklenmeyen sonuç: {sonuc}"
    print("Test geçti:", sonuc)
```

## 4. Açıklama
Satır satır okuma neden bellek kazandırır?
dosya.read() kullandığında dosyanın tamamı tek seferde RAM'e kopyalanır; birkaç gigabaytlık bir metin dosyasında bu durum bilgisayarın belleğini doldurup programı çökertebilir. for satir in dosya: döngüsü ise dosyadan her adımda yalnızca tek bir satırı okuyup işler ve sonraki satıra geçerken öncekini bellekten bırakır. Bu sayede dosya ne kadar büyük olursa olsun bellek kullanımı çok düşük kalır.

Counter ne yapar?
Counter, bir sözlük (dict) gibi çalışır ama amacı elemanların kaç kez geçtiğini saymaktır; olmayan bir anahtara += 1 yaptığında hata vermek yerine otomatik olarak 0'dan başlayıp artırır. Ayrıca most_common(n) metoduyla en yüksek sayıya sahip ilk n öğeyi zahmetsizce sıralı liste olarak verir. Python 3.7 ve sonrasında ilk eklenme sırasını koruduğu için, sıklığı eşit olan kelimelerden metinde önce geleni öne koyar.

Kök bulma nasıl çalışır ve nerede yanılır?
Snowball gibi kural tabanlı kök bulucular, Türkçe sözlük bilmek yerine kelimenin sonundaki ek kalıplarını (-ler, -yi, -da gibi) kural sırasına göre keserek ortak bir gövdeye ulaşmaya çalışır. Ancak dilbilgisi yerine yalnızca harf örüntülerine baktığı için özel isimlerin veya köklerin sonundaki harfleri de ek sanıp fazla kısaltabilir (örneğin "ankara" → "ankar"). Aynı şekilde eş sesli kelimeleri veya düzensiz ses değişimlerini her zaman doğru ayırt edemez; bu yüzden çıktıda ham kök yerine metindeki en kısa gerçek kelimeyi göstermek daha temiz sonuç verir.
