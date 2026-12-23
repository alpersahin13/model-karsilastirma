Model ve sürüm: Claude Opus 5.6 Orta

Claude Açıklaması
Şifre kontrol fonksiyonunu yazdım ve beş örnek şifreyle denedim, hepsinde doğru sonuç verdi. Kod sifre_kontrol.py dosyasında, python sifre_kontrol.py komutuyla çalıştırabilirsin.

sifre_degerlendir(sifre) şu kuralların hepsi sağlanıyorsa "Güçlü", biri bile eksikse "Zayıf" sonucunu verir:

En az 12 karakter olması
Büyük harf, küçük harf, rakam ve özel karakter içermesi
Aynı karakterin art arda 3 kez geçmemesi (aaa)
Sıralı dizi içermemesi (1234, abcd, qwer ve tersleri)
Yaygın bir şifre olmaması (123456, sifre123 gibi)

Şifre zayıfsa nedenini de yazar. Örneğin Merhaba1234! için çıktı şöyle:

Şifre gücü: Zayıf
 - '1234', 'abcd', 'qwer' gibi sıralı diziler içermemeli.
Yaygın şifre listesi: Liste kısa bir örnek, YAYGIN_SIFRELER içine kendi eklemelerini yapabilirsin. Gerçek bir projede daha geniş bir sızdırılmış şifre listesi kullanmak iyi olur.
Şifrenin ekranda görünmesi: Yazarken görünmesini istemezsen dosyanın başına from getpass import getpass ekleyip input(...) yerine getpass(...) kullan.

```python
YAYGIN_SIFRELER = {
    "123456", "12345678", "123456789", "password", "qwerty", "111111",
    "abc123", "sifre", "sifre123", "şifre", "parola", "admin", "iloveyou",
    "galatasaray", "fenerbahce", "besiktas",
}

SIRALI_DIZILER = ("0123456789", "abcdefghijklmnopqrstuvwxyz",
                  "qwertyuiop", "asdfghjkl", "zxcvbnm")


def sirali_dizi_var_mi(sifre, uzunluk=4):
    """'1234', 'abcd', 'qwer' gibi dizileri (tersleri dahil) arar."""
    kucuk = sifre.lower()
    for dizi in SIRALI_DIZILER:
        for d in (dizi, dizi[::-1]):
            for i in range(len(d) - uzunluk + 1):
                if d[i:i + uzunluk] in kucuk:
                    return True
    return False


def tekrar_var_mi(sifre, adet=3):
    """'aaa' gibi art arda tekrar eden karakterleri arar."""
    return any(sifre[i] * adet == sifre[i:i + adet]
               for i in range(len(sifre) - adet + 1))


def sifre_degerlendir(sifre):
    """Şifreyi değerlendirir; (sonuç, eksikler) döndürür.

    Tüm kurallar sağlanıyorsa sonuç "Güçlü", aksi halde "Zayıf" olur.
    """
    # Her kural: (sağlanıyor mu, sağlanmıyorsa gösterilecek mesaj)
    kurallar = [
        (len(sifre) >= 12, "En az 12 karakter olmalı."),
        (any(k.isupper() for k in sifre), "En az bir büyük harf içermeli."),
        (any(k.islower() for k in sifre), "En az bir küçük harf içermeli."),
        (any(k.isdigit() for k in sifre), "En az bir rakam içermeli."),
        (any(not k.isalnum() and not k.isspace() for k in sifre),
         "En az bir özel karakter içermeli (örn. ! @ # ?)."),
        (not tekrar_var_mi(sifre),
         "Aynı karakter art arda 3 kez kullanılmamalı."),
        (not sirali_dizi_var_mi(sifre),
         "'1234', 'abcd', 'qwer' gibi sıralı diziler içermemeli."),
        (sifre.lower() not in YAYGIN_SIFRELER,
         "Çok yaygın kullanılan bir şifre olmamalı."),
    ]
    eksikler = [mesaj for saglandi, mesaj in kurallar if not saglandi]
    return ("Zayıf" if eksikler else "Güçlü"), eksikler


if __name__ == "__main__":
    sonuc, eksikler = sifre_degerlendir(input("Şifrenizi girin: "))
    print(f"Şifre gücü: {sonuc}")
    for mesaj in eksikler:
        print(f" - {mesaj}")
```
