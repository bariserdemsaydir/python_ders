# KÜTÜPHANE ÖRNEGİ
kutuphane = []
kitap1 = {
    "Ad": "İnsan Neyle Yaşar",
    "YayımTarihi":1885,
    "Yazar": "Tolstoy"
}
kutuphane.append(kitap1)
print("Kütüphane Örneği")
print(kutuphane)

def kitapEkle(kitapAdi, yazar, yayimTarihi):
    kutuphane.append( { "Ad": kitapAdi , "YayımTarihi": yayimTarihi, "Yazar": yazar})

kitapEkle("Sağlık Ekonomisi", "Yusuf Çelik", 2019)
print(kutuphane)

kitaplar = [kitap["Ad"] for kitap in kutuphane]
print ("," . join(kitaplar))
arananKitap ="Sağlık Ekonomisi"
for kitap in kutuphane:
    if kitap["Ad"] == arananKitap:
        print("Kitap Bulundu: ",kitap["Ad"])
    else:
        print("Kitap Bulunmadı!")