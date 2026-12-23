Model ve sürüm: DeepSeek (Akıllı Arama ve Derin Düşünme)

## 1. Kurulum
```bash
pip install snowballstemmer
```

## 2. Tam Kod
```python
import re
from collections import Counter
from snowballstemmer import stemmer

# Yaygın kelimeler kök bulmadan ÖNCE elenmeli: aksi hâlde kök bulucu "için"i
# "iç"e indirgeyip anlamlı bir kökle ("iç" = içerisi) karıştırabilir ve
# sayım bozulur. Liste ~40 kelime, örneklerde istenen türde.
YAYGIN_KELIMELER = {
    "ve", "bir", "bu", "şu", "o", "için", "ile", "de", "da", "çok",
    "gibi", "daha", "en", "ne", "ki", "mi", "mı", "mu", "mü",
    "ama", "fakat", "ancak", "ya", "veya", "ise", "her", "hiç",
    "kadar", "sonra", "önce", "şimdi", "ben", "sen", "biz", "siz",
    "onlar", "kendi", "olarak", "olan", "olduğu", "var", "yok", "değil",
}


def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]:
    """Dosyadaki kelimeleri köklerine göre sayıp en sık geçen n tanesini döndürür."""
    if n <= 0:
        return []

    kok_bulucu = stemmer("turkish")

    # lower() tek başına "I"yı "i" yapar; Türkçede doğrusu "ı"dır. Bu yüzden
    # I/İ dönüşümü lower()'dan ÖNCE yapılmalı — sonra yaparsak "IŞIK" → "işık"
    # olur ve "ışık" ile aynı kelime sayılmaz.
    buyuk_harf_donusumu = str.maketrans({"I": "ı", "İ": "i"})

    sayac = Counter()
    ilk_sira: dict[str, int] = {}
    en_kisa_bicim: dict[str, str] = {}
    sira = 0

    # Satır satır okumak, büyük dosyada tüm içeriği belleğe almamak için:
    # her satır işlendikten sonra referans bırakılır, bellek sabit kalır.
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            # Kullanıcılar hem düz (') hem kıvrık (’) kesme yazabildiği için
            # ikisini tek biçime indiriyoruz; aksi hâlde "Ankara'da" ve
            # "Ankara’da" iki farklı kelime gibi sayılırdı.
            satir = satir.replace("’", "'")
            satir = satir.translate(buyuk_harf_donusumu).lower()

            # "Ankara'da" → "ankara": kesme sonrası ek, kelimenin kendisi değil
            # dilbilgisel ektir. Atılmazsa "ankara" ve "ankarada" ayrı kelime
            # gibi görünür ve kök sayımı yanlış çıkar.
            satir = re.sub(r"'[\w]*", "", satir)

            # [^\W\d_]+ = rakam ve alt çizgi dışındaki "harf" karakterleri;
            # sayıları kelime saymamak için \d dışarıda bırakılıyor, Türkçe
            # harfler Unicode sayesinde dahil.
            for kelime in re.findall(r"[^\W\d_]+", satir, flags=re.UNICODE):
                # Yaygın kelimeleri kök bulmadan ÖNCE at: kök bulucu bunları
                # kısaltıp anlamlı kelimelerle çakıştırabilir.
                if kelime in YAYGIN_KELIMELER:
                    continue

                kok = kok_bulucu.stemWord(kelime)
                sayac[kok] += 1

                if kok not in ilk_sira:
                    ilk_sira[kok] = sira
                    en_kisa_bicim[kok] = kelime
                elif len(kelime) < len(en_kisa_bicim[kok]):
                    # Kök bulucu bazen fazla kısaltır ("ankara" → "ankar"),
                    # bu yüzden sonuçta kökü değil, o köke ait metinde geçen
                    # en kısa gerçek biçimi göstermek gerekiyor.
                    en_kisa_bicim[kok] = kelime
                sira += 1

    # Sıklığa göre azalan, eşitlikte metinde ilk görülme sırasına göre artan.
    sirali = sorted(sayac.items(), key=lambda kv: (-kv[1], ilk_sira[kv[0]]))
    return [(en_kisa_bicim[kok], adet) for kok, adet in sirali[:n]]
```

## 3. Örnek Test
```python
import os
import tempfile

icerik = "Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü."

with tempfile.NamedTemporaryFile(
    mode="w", suffix=".txt", delete=False, encoding="utf-8"
) as f:
    f.write(icerik)
    yol = f.name

try:
    sonuc = en_sik_kelimeler(yol, 2)
    print(sonuc)                              # [('kedi', 3), ('köpek', 2)]
    assert sonuc == [("kedi", 3), ("köpek", 2)]
    print("Test geçti.")
finally:
    os.unlink(yol)
```

## 4. Yeni Başlayan İçin Açıklama
Satır satır okuma neden bellek kazandırır? dosya.read() dosyanın tamamını tek bir str olarak belleğe alır; gigabaytlık bir metinde bu, RAM'i tüketebilir. for satir in dosya: ise her seferinde yalnızca bir satırı bellekte tutar, işi bitince bırakır. Böylece dosya ne kadar büyürse büyüsün bellek kullanımı neredeyse sabit kalır.

Counter ne yapar? Counter, bir liste/iterable üzerinde her elemanın kaç kez geçtiğini otomatik sayan bir sözlüktür; sayac[kelime] += 1 yazmak yerine Counter(liste) demek yeterlidir. Ayrıca most_common(n) gibi sıralı sorgular hazır gelir, ama eşitlik durumunda ilk geçiş sırasını korumadığı için bu ödevde kendi sorted'ımızı yazdık.

Kök bulma nasıl çalışır? Snowball gibi kök bulucular, dilin eklerini (çoğul -lar/-ler, hâl ekleri -ı/-i/-da/-den, iyelik ekleri) bir listeye göre sondan sırayla soyar; geriye "kök" kalır. Örneğin kediler → -ler atılır → kedi; köpeği → -ği atılır, kaynaştırma ğ düşer → köpek. Türkçe sondan eklemeli olduğu için bu işlem büyük ölçüde işe yarar.

Nerede yanılır? Kök bulucular kural tabanlıdır, kelimeyi tanımaz: ankara → ankar, masa → mas gibi fazla kısaltmalar yaygındır çünkü ek benzeri harf dizilerini de keser. Ayrıca gerçekten farklı kökler aynı köke düşebilir (yüz = sayı, yüz = surat) veya aynı kökün farklı ekleri farklı köklere ayrılabilir; bu yüzden çıktıda kökü değil, o köke ait metindeki en kısa gerçek biçimi gösteriyoruz.
