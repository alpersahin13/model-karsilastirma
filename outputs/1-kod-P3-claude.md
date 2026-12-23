Model ve sürüm: Claude Opus 5.6 (Orta)

```python
import re
import unicodedata
from collections import Counter

# Türkçe alfabe sırası (q, w, x yabancı kelimeler için eklendi)
ALFABE = "0123456789abcçdefgğhıijklmnoöpqrsştuüvwxyz"
SAPKASIZ = str.maketrans("âîû", "aiu")


def turkce_kucult(metin):
    """Metni Türkçe kurallarına göre küçültür: İ -> i, I -> ı."""
    metin = unicodedata.normalize("NFC", metin)  # harfleri tek biçime getirir
    return metin.replace("İ", "i").replace("I", "ı").lower()


def alfabe_sirasi(kelime):
    """Kelimeyi, Türkçe alfabeye göre sıralanabilen sayılara çevirir."""
    sira = []
    for harf in kelime.translate(SAPKASIZ):
        konum = ALFABE.find(harf)
        # Alfabede olmayan harfler (ör. é) en sona gider
        sira.append(konum if konum != -1 else len(ALFABE) + ord(harf))
    return sira


def en_cok_gecen_kelimeler(metin, adet=5):
    """En çok geçen kelimeleri (kelime, sayı) çiftleri olarak döndürür."""
    metin = turkce_kucult(metin)
    metin = re.sub(r"['’‘]", "", metin)        # Ankara'da -> ankarada
    kelimeler = re.findall(r"[^\W_]+", metin)  # yalnızca harf ve rakamlar
    sayilar = Counter(kelimeler)

    # Önce sayıya göre çoktan aza, eşitlikte alfabeye göre sırala
    sirali = sorted(
        sayilar.items(),
        key=lambda cift: (-cift[1], alfabe_sirasi(cift[0]), cift[0]),
    )
    return sirali[:adet]
```

**Örnek 1:** Türkçe harfler, noktalama ve eşitlik
`en_cok_gecen_kelimeler("Işık ışık IŞIK! İyi, iyi... Zil; çam, cam, dal.")`
→ `[('ışık', 3), ('iyi', 2), ('cam', 1), ('çam', 1), ('dal', 1)]`

**Örnek 2:** 5'ten az farklı kelime
`en_cok_gecen_kelimeler("Merhaba dünya, merhaba!")`
→ `[('merhaba', 2), ('dünya', 1)]`

**Örnek 3:** Boş metin
`en_cok_gecen_kelimeler("")`
→ `[]`

Kodu çalıştırdım: üç örnek de bu sonuçları verdi, tüm kısıtlar sağlandı.

Bilmeniz gerekenler:

* Küçültme: Python'un `lower()` fonksiyonu "I" harfini "ı" değil "i" yapar. Bu yüzden kod, "İ" ve "I" harflerini önce kendisi değiştirir.
* Sıralama: Python'un normal sıralaması "ç" ve "ş" gibi harfleri "z"den sonraya atar. `alfabe_sirasi` bunu düzeltir.
* Kesme işareti ve tire: "Ankara'da" tek kelime sayılır (`ankarada`), "ev-iş" ise iki kelime sayılır.
* Sayılar: "2026" gibi sayılar da kelime olarak sayılır.
