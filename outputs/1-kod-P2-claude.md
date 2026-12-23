Model ve sürüm: Claude Opus 5.6 (Orta)

## 1. Kurulum
```bash
pip install snowballstemmer
```

## 2. Kod: kelime_sayaci.py
```python
import re
from collections import Counter

import snowballstemmer

# Bu kelimeler her metinde çok geçer ama konu hakkında bilgi vermez;
# elenmezlerse listenin başını hep onlar kaplar.
YAYGIN_KELIMELER = {
    "ve", "veya", "ya", "ile", "ama", "fakat", "ancak", "çünkü", "ki", "de",
    "da", "bir", "bu", "şu", "o", "ben", "sen", "biz", "siz", "onlar",
    "için", "gibi", "kadar", "göre", "sonra", "önce", "çok", "az", "daha", "en",
    "her", "hiç", "ne", "mi", "mı", "mu", "mü", "ise", "değil", "var",
    "yok",
}

# Kesme işaretli kelime tek parça yakalanıyor; ayrı yakalansaydı
# "Ankara'da" içindeki "da" ayrı bir kelime sanılırdı.
KELIME_DESENI = re.compile(r"[^\W_]+(?:['’][^\W_]+)*")


def turkce_kucult(metin: str) -> str:
    # lower() Türkçe kurallarını bilmez: "I" harfini "i" yapar, "İ" harfini de
    # iki karaktere böler. Bu yüzden iki harfi önceden elle çeviriyoruz.
    return metin.replace("I", "ı").replace("İ", "i").lower()


def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]:
    kok_bulucu = snowballstemmer.stemmer("turkish")
    kok_sayilari = Counter()
    en_kisa_bicim = {}

    # Dosya yoksa oluşan FileNotFoundError'ı bilerek yakalamıyoruz; boş liste
    # dönseydi, yanlış yazılan dosya adı "dosya boş" gibi görünürdü.
    with open(dosya_yolu, encoding="utf-8") as dosya:
        for satir in dosya:
            for parca in KELIME_DESENI.findall(turkce_kucult(satir)):
                # İki kesme işareti de aynı işi görür; tek biçime indirmezsek
                # farklı klavyeyle yazılmış metinlerde ek atılmadan kalır.
                kelime = parca.replace("’", "'").split("'")[0]

                # Sayı kontrolü ek atıldıktan sonra yapılmalı ki "1990'larda"
                # ifadesinden geriye "larda" gibi sahte bir kelime kalmasın.
                if not kelime.isalpha():
                    continue

                # Eleme kökten önce yapılmalı; kök bulucu kelimeyi değiştirirse
                # kümedeki yazımla artık eşleşmeyebilir.
                if kelime in YAYGIN_KELIMELER:
                    continue

                kok = kok_bulucu.stemWord(kelime)
                kok_sayilari[kok] += 1

                # Kök anlamsız bir parça olabilir ("ankar"); okura göstermek
                # için metinde gerçekten geçen en kısa biçimi saklıyoruz.
                if kok not in en_kisa_bicim or len(kelime) < len(en_kisa_bicim[kok]):
                    en_kisa_bicim[kok] = kelime

    # most_common eşitlikte ilk eklenen kökü öne koyar; bu da metinde önce
    # geçen demek olduğundan ayrıca sıralama yapmaya gerek kalmaz.
    return [(en_kisa_bicim[kok], sayi) for kok, sayi in kok_sayilari.most_common(n)]
```

## 3. Test: test_kelime_sayaci.py

İki dosyayı aynı klasöre koyup python test_kelime_sayaci.py komutunu çalıştır. Ekranda "Test başarılı." yazısını görmelisin.

```python
import os
import tempfile

from kelime_sayaci import en_sik_kelimeler


def test_ornek():
    # Geçici klasör kullanıyoruz ki test, bilgisayarında dosya bırakmasın.
    with tempfile.TemporaryDirectory() as klasor:
        yol = os.path.join(klasor, "ornek.txt")
        with open(yol, "w", encoding="utf-8") as dosya:
            dosya.write("Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü.")

        assert en_sik_kelimeler(yol, 2) == [("kedi", 3), ("köpek", 2)]


if __name__ == "__main__":
    test_ornek()
    print("Test başarılı.")
```

## 4. Açıklama

Satır satır okuma neden bellek kazandırır? dosya.read() bütün metni tek seferde belleğe alır; 2 GB'lık bir dosya en az o kadar yer kaplar. for satir in dosya ise her adımda tek bir satır verir ve işi biten satırın yeri boşalır. Böylece bellekte yalnızca o anki satır ile şimdiye kadar bulunan farklı kökler durur.

Counter ne yapar? Counter, anahtarları sayılan şeyler, değerleri de adetler olan özel bir sözlüktür. Normal sözlükten farklı olarak, olmayan anahtarı 0 kabul eder; bu yüzden kok_sayilari[kok] += 1 ilk seferde de hata vermez. most_common(n) ise en yüksek sayılı n öğeyi büyükten küçüğe sıralı döndürür.

Kök bulma nasıl çalışır ve nerede yanılır? Snowball sözlüğe bakmaz; "-ler", "-yi", "-de" gibi ekleri kurallarla kelimenin sonundan atar, böylece "kediler" ve "kediyi" aynı "kedi" kökünde toplanır. Anlamı bilmediği için bazen farklı kelimeleri birleştirir ("karın" → "kar"), bazen de aynı kelimeyi böler ("masa" → "mas" ama "masalar" → "masa"; "gitti" → "git" ama "gidiyor" → "gidiyor"). Bu yüzden sonuçlar yaklaşıktır ve listede bazen aynı kelimenin iki biçimini ayrı ayrı görebilirsin.
