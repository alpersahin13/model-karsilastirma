Model ve sürüm: Grok (Hızlı)

```bash
pip install snowballstemmer
```

```python
import re
from collections import defaultdict
from snowballstemmer import stemmer

# Kök bulmadan önce elenecek yaygın kelimeler; aksi halde sonuçlar anlamsız dolar
STOP_WORDS = {
    "ve", "bir", "bu", "şu", "o", "için", "ile", "de", "da", "ki", "ne", "mi", "mı", "mu", "mü",
    "çok", "gibi", "daha", "en", "ama", "fakat", "çünkü", "veya", "ya", "her", "hiç", "şey",
    "var", "yok", "olan", "olarak", "kadar", "sonra", "önce", "içinde", "üzerinde", "hakkında",
    "ben", "sen", "biz", "siz", "onlar", "benim", "senin", "onun", "bizim", "sizin", "onların",
    "ise", "eğer", "ancak", "sadece", "bile", "artık", "şimdi", "bugün", "dün"
}

def en_sik_kelimeler(dosya_yolu: str, n: int = 5) -> list[tuple[str, int]]:
    """Dosyadaki en sık geçen n kelimeyi köke göre sayar; sonuçta en kısa görülen biçimi döndürür."""
    turkce_kok = stemmer("turkish")  # Tek sefer oluşturulur, her kelimede yeniden yaratılmaz
    sayac = defaultdict(int)
    en_kisa = {}          # kök → metinde görülen en kısa biçim
    ilk_gecis = {}        # kök → ilk görüldüğü sıra (eşitlikte sıralama için)
    sira = 0

    with open(dosya_yolu, encoding="utf-8") as f:
        for satir in f:  # Satır satır okuma büyük dosyada belleği boğmaz
            # Harf ve kesme işaretlerini al; noktalama ve sayıları baştan ele
            for ham in re.findall(r"[a-zA-ZğüşıöçĞÜŞİÖÇ'’]+", satir):
                # Türkçe büyük/küçük dönüşümü: önce I/İ, sonra lower
                kelime = ham.replace("I", "ı").replace("İ", "i").lower()

                # Kesme işaretinden sonraki eki at: "ankara'da" → "ankara"
                for ayirici in ("'", "’"):
                    if ayirici in kelime:
                        kelime = kelime.split(ayirici, 1)[0]
                        break

                if not kelime or kelime.isdigit() or kelime in STOP_WORDS:
                    continue

                kok = turkce_kok.stemWord(kelime)
                sayac[kok] += 1

                # En kısa biçimi sakla; kök bulucu fazla kısaltırsa okunabilir hali kalsın
                if kok not in en_kisa or len(kelime) < len(en_kisa[kok]):
                    en_kisa[kok] = kelime

                if kok not in ilk_gecis:
                    ilk_gecis[kok] = sira
                sira += 1

    if not sayac:
        return []

    # Sıklığa göre azalan, eşitlikte ilk geçen önce
    sirali = sorted(sayac, key=lambda k: (-sayac[k], ilk_gecis[k]))
    return [(en_kisa[k], sayac[k]) for k in sirali[:n]]
```

```python
# Kısa test
import tempfile, os

ornek = "Kediler uyudu. Kedi köpeği gördü, köpek kediyi gördü."
with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False, suffix=".txt") as tmp:
    tmp.write(ornek)
    yol = tmp.name

try:
    print(en_sik_kelimeler(yol, 2))  # beklenen: [('kedi', 3), ('köpek', 2)]
finally:
    os.unlink(yol)
```

**Satır satır okuma neden bellek kazandırır:**
Büyük bir metin dosyasının tamamını `read()` ile belleğe almak, dosya boyutu kadar RAM ister ve milyonlarca satırda programı şişirir. `for satir in f` ise her seferinde yalnızca bir satırı tutar; işi bitince çöp toplayıcıya bırakır. Böylece onlarca GB’lık dosyalar bile makul bellek ile işlenebilir.

**Counter (veya defaultdict) ne yapar:**
Her kök görüldüğünde sayacı bir artırır; elle `if kok in d: d[kok] += 1 else: d[kok] = 1` yazmaya gerek kalmaz. Kod daha kısa ve hataya daha az açık olur. Sonuçta en yüksek sayılı kökleri kolayca sıralayabiliriz.

**Kök bulma nasıl çalışır ve nerede yanılır:**
Snowballstemmer, Türkçe ekleri (çoğul, iyelik, durum ekleri vb.) kural tabanlı olarak keser; “kediler”, “kediyi”, “kediye” hepsi “kedi”ye iner. Bazen fazla keser: “ankara” → “ankar” gibi. Bu yüzden sonuçta kökü değil, o köke ait en kısa gerçek kelime biçimini gösteriyoruz; böylece hem sayım doğru kalır hem de okunabilir çıktı elde edilir.
