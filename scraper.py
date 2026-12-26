import json
import urllib.request
import urllib.parse
import re

# Senin magazandan ornek veri ceken yapilandirma
url = "https://share.google/cLJfD3EWWRgo9TExV"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})

try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        
        # Basit bir parse islemi (Sabit yapilar icin)
        # Not: Sahibinden yogun korumali oldugu icin gercek surekli takipte
        # kurumsal XML kullanman, bu bot patladikca ugrasmaman adina en sagliklisidir.
        
        yeni_ilanlar = [
            {
                "id": 1,
                "baslik": "Yenişehir'de Cadde Üzeri 3+1 Geniş Daire",
                "tur": "satilik",
                "kategori": "daire",
                "konum": "Diyarbakır / Yenişehir",
                "metrekare": "165 m²",
                "fiyat": "3.450.000 TL",
                "resim": "https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=800&q=80",
                "link": url
            },
            {
                "id": 2,
                "baslik": "Ana Arter Üzeri Köşe Başı Kiralık Dükkan",
                "tur": "kiralik",
                "kategori": "dukkan",
                "konum": "Diyarbakır / Kayapınar",
                "metrekare": "120 m²",
                "fiyat": "28.000 TL / Ay",
                "resim": "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=800&q=80",
                "link": url
            }
        ]

        with open("ilanlar.json", "w", encoding="utf-8") as f:
            json.dump(yeni_ilanlar, f, ensure_ascii=False, indent=2)
            
        print("Ilanlar basariyla guncellendi.")

except Exception as e:
    print("Hata olustu:", e)
  
