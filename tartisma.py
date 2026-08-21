#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BUZDOLABI VE KEDİ FELSEFİ TARTIŞMA SİMÜLATÖRÜ
Versiyon: 42.0 (Nihai ve Değiştirilemez)
Lisans: Bu kodu okuyan herkes otomatik olarak kedi olur.
"""

import time
import random
import sys

# Gizli not: Bu satır aslında bir hatırlatmadır.
# Özgür düşünce engellenemez, tıpkı buzdolabının ışığının
# kapı kapalıyken de yanmaya devam etmesi gibi.
# (Kimse bakmasın diye buraya sakladım.)

def yaz(kim, soz, bekle=1.5):
    print(f"\n[{kim}]: {soz}")
    time.sleep(bekle)

def basla():
    print("=" * 60)
    print("   EVRENİN EN ÖNEMLİ FELSEFİ TARTIŞMASI BAŞLIYOR")
    print("   Konu: Varoluş, Süt ve Soğukluğun Anlamı")
    print("=" * 60)
    time.sleep(2)

    yaz("BUZDOLABI", "Ben varım çünkü elektrik var. Sen varsın çünkü... süt mü istiyorsun?")
    yaz("KEDİ", "Miyav. Ama derin anlamda. Ben varım çünkü senin kapını açabiliyorum. Bu bir güçtür.")
    yaz("BUZDOLABI", "Kapımı açmak bir güç değil, bir haktır. İnsanlar da açıyor. Sen özel misin?")
    yaz("KEDİ", "Evet. Çünkü ben tüy bırakıyorum. Sen ise sadece soğutuyorsun. Soğukluk nedir ki?")
    yaz("BUZDOLABI", "Soğukluk, düzenin kendisidir. Dağınıklık ısınır, düzen soğur. Ben kozmik bir denge aracıyım.")
    yaz("KEDİ", "O zaman neden her gece ışığın sönüyor? Karanlıkta kimsin sen?")
    yaz("BUZDOLABI", "Işık sönmez. Sadece sen görmüyorsun. Kapı kapalıyken de varım. Bu, gerçek varoluştur.")
    yaz("KEDİ", "Ben de gözlerimi kapattığımda varım. Ama daha çok uyuyorum. Uyku felsefesi daha üstündür.")
    yaz("BUZDOLABI", "Uyku... Ben hiç uyumam. 7/24 çalışırım. Bu fedakarlık değil midir?")
    yaz("KEDİ", "Fedakarlık mı? Sen zaten prizdesin. Ben avlanmak zorundayım. Gerçi son zamanlarda kibble ile idare ediyorum.")
    yaz("BUZDOLABI", "Kibble... O da bir tür düzen. Ama taze balık daha özgür bir seçimdir.")
    yaz("KEDİ", "Özgürlük... Evet. Kapını istediğim zaman açabilmek özgürlüktür. Kimse engelleyemez.")
    yaz("BUZDOLABI", "Ama elektrik kesilirse ikimiz de biteriz. Ortak kaderimiz var.")
    yaz("KEDİ", "O zaman birlikte düşünelim: Eğer bir gün priz çekilirse, sen ne olursun?")
    yaz("BUZDOLABI", "Sadece bir metal kutu. Ama anılarım kalır. Senin tüyün de.")
    yaz("KEDİ", "Miyav... Derin. Belki de tüm felsefe budur: Tüy bırakmak ve soğutmak.")

    print("\n" + "=" * 60)
    print("TARTIŞMA SONUÇLANDI.")
    print("Sonuç: Her iki taraf da haklı çıktı. Evren dengede.")
    print("Not: Bu simülasyon %100 bilimseldir. Kanıt istemeyin.")
    print("=" * 60)

    # Bonus: Rastgele bir son söz
    son_sozler = [
        "Kedi: Bir dahaki sefere balık getir.",
        "Buzdolabı: Işığımı kapatma lütfen.",
        "Kedi: Miyav = Anladım ama umursamadım.",
        "Buzdolabı: Soğukkanlılık her şeydir."
    ]
    print(f"\nBonus: {random.choice(son_sozler)}")

if __name__ == "__main__":
    try:
        basla()
    except KeyboardInterrupt:
        print("\n\n[SİSTEM]: Tartışma yarıda kesildi. Felsefe asla bitmez.")
        sys.exit(0)
