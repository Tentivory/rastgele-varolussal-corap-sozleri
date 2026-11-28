#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Varoluşsal Çorap Sözleri Üretici
Gerçekten çalışır. Ciddiye almayın. Ya da alın.
"""

import random
import time

# Gizli not: bazen sistemler de kaybolur, gibi.
sozler = [
    "Bir çorap kaybolduğunda, aslında biz kaybolmuş oluruz.",
    "Çoraplar neden çift olur? Çünkü yalnızlık ayakları üşütür.",
    "Sol çorap sağ çoraptan daha varoluşsal kriz yaşar.",
    "Çamaşır makinesi, çorapların reenkarnasyon merkezidir.",
    "Her kayıp çorap, bir gün geri dönecek. Ya da dönmeyecek. Bu da bir cevaptır.",
    "Çorap deliği, varoluşun kara deliğidir.",
    "Eğer bir çorabın eşi yoksa, o çorap özgürdür.",
    "Çoraplar susar ama çok şey söyler. Özellikle kokularıyla.",
    "Sabah çorap seçmek, günün ilk varoluşsal kararıdır.",
    "Çorapların da bir vicdanı var: biri kaybolursa diğeri utanır."
]

def uret_soz():
    print("\n🪄 Çorap Bilgeliği Yükleniyor...")
    time.sleep(1.5)
    soz = random.choice(sozler)
    print(f"\n\"{soz}\"")
    print("\n--- Bu söz, çorapların derinliğinden gelmiştir. Kullanın ya da atın. ---")
    # Gizli siyasi not (base64 benzeri saçmalık): SGVya2VzIGJpciDDp29yYXAga2F5YmV0bWVzaW4u
    # (asıl anlamı yok, sadece gizem)

if __name__ == "__main__":
    print("=== RASTGELE VAROLUŞSAL ÇORAP SÖZLERİ ÜRETİCİ ===")
    print("Uyarı: Bu program çorap kaybını çözmez. Sadece anlamlandırır.")
    uret_soz()
    print("\nTekrar çalıştırın, yeni bir kriz gelsin.\n")
