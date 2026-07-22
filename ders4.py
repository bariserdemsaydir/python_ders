import pandas as pd

ogrenciNotlariCSV = pd.read_csv("ogrenci_notlari.csv", encoding="windows-1254")


print(ogrenciNotlariCSV)

print(ogrenciNotlariCSV.isnull().sum()) 

eksikSatirlar = ogrenciNotlariCSV[ogrenciNotlariCSV.isnull().any(axis=1)]
print(eksikSatirlar)

eksikSatirlarIsimNo = eksikSatirlar[["isim", "ogrenci_no", "fizik"]]

print(eksikSatirlarIsimNo)

print(eksikSatirlarIsimNo[eksikSatirlarIsimNo["fizik"].isnull()])

print(eksikSatirlarIsimNo[eksikSatirlar["fizik"].notnull()])

# fizikTemizNotlar = ogrenciNotlariCSV.dropna(subset=["fizik"])
# ogrenciNotlariCSV = ogrenciNotlariCSV.dropna()
print(ogrenciNotlariCSV)
# print(fizikTemizNotlar)

temizSutunlu = ogrenciNotlariCSV.dropna(axis=1, how="all")

ogrenciNotlariCSV["fizik"] = ogrenciNotlariCSV["fizik"].fillna(0)
print(ogrenciNotlariCSV)
ogrenciNotlariCSV["matematik"] = ogrenciNotlariCSV["matematik"].fillna(round(ogrenciNotlariCSV["matematik"].mean()))

print(ogrenciNotlariCSV)

ogrenciNotlariCSV["sinif"] = ogrenciNotlariCSV["sinif"].fillna(ogrenciNotlariCSV["sinif"].mode()[0])

print(ogrenciNotlariCSV)

ogrenciNotlariCSV["fizik"] = ogrenciNotlariCSV["fizik"].ffill()

print(ogrenciNotlariCSV.duplicated().sum())

ogrenciNotlariCSV = ogrenciNotlariCSV.drop_duplicates(subset=["ogrenci_no"], keep="last")

print(ogrenciNotlariCSV)
print(ogrenciNotlariCSV.shape)

ogrenciNotlariCSV["isim"] = ogrenciNotlariCSV["isim"].str.strip()
ogrenciNotlariCSV["sinif"] = ogrenciNotlariCSV["sinif"].str.upper()
print(ogrenciNotlariCSV)

ogrenciNotlariCSV["isim"] = ogrenciNotlariCSV["isim"].str.title()

ogrenciNotlariCSV.to_csv("ogrenci_notlari_guncel.csv", index=False)

# TUİK 
tuik = pd.read_csv("Tarım Ürünleri Üretici Fiyat Endeksi [2020=100] Madde Fiyatları (TL) (TR,DF_TARIM_URUNLERI_UFE_MADDE_FIYAT_V2,1.0).csv", encoding="utf-8", sep=";", decimal=",")
print(tuik)

tuik = tuik.dropna(axis=1, how="all")
print(tuik)

print(tuik.info())
print("\n" , tuik.describe())

tuik = tuik.rename(columns={
    "TAORBA_2008_2_678": "Urun",
    tuik.columns[6]: "Tarih",
    "Gözlem": "Fiyat"
})
print(tuik.columns)
print("En ucuz satır: \n", tuik.loc[tuik["Fiyat"].idxmin()])

print("En pahalı ürün: \n", tuik.loc[tuik["Fiyat"].idxmax()])

yumurtalar = tuik[tuik["Urun"] == "yumurta"]
yumurtaIcerenler = tuik[tuik["Urun"].str.contains("yumurta")]

print(yumurtalar)
print("\n AYIRICI ========================= \n")
print(yumurtaIcerenler.count())

enPahaliYumurta = yumurtaIcerenler.loc[yumurtaIcerenler["Fiyat"].idxmax(), ["Urun", "Fiyat"]]
print(enPahaliYumurta)

enEskiYumurta = yumurtaIcerenler.iloc[-1]
print(enEskiYumurta)
enYeniYumurta = yumurtaIcerenler.iloc[0]
print(enYeniYumurta)

toplamArtis = (enYeniYumurta["Fiyat"] - enEskiYumurta["Fiyat"]) /  enEskiYumurta["Fiyat"] * 100
print(round(toplamArtis))

#loc örneği

yumurtaIcerenSatirlar = tuik[tuik["Urun"].str.contains("yumurta", case=False, na=False)]
minFiyatYumurtaID = yumurtaIcerenSatirlar["Fiyat"].idxmin()
maxFiyatYumurtaID = yumurtaIcerenSatirlar["Fiyat"].idxmax()

print(yumurtaIcerenSatirlar)

print("\n id: ", minFiyatYumurtaID)
minFiyatliYumurta = yumurtaIcerenSatirlar.loc[minFiyatYumurtaID, ["Urun","Fiyat", "Tarih"]]
print(minFiyatliYumurta)

yumurtaIcerenSatirlar.loc[minFiyatYumurtaID, "Urun"] = "En ucuz yumurta"
print(yumurtaIcerenSatirlar.loc[minFiyatYumurtaID])

bugdayFiyatlarListesi = tuik.loc[tuik["Urun"].str.contains("Buğday", case=False, na=False), "Fiyat"]
tuik.loc[tuik["Urun"].str.contains("Buğday", case=False, na=False), "Fiyat"] += 1

bugdayFiyatlarListesiGuncel = tuik.loc[tuik["Urun"].str.contains("Buğday", case=False, na=False), "Fiyat"]

print(bugdayFiyatlarListesi)
print("AYIRICI ---------------------- AYIRICI")
print(bugdayFiyatlarListesiGuncel)

pahaliUrunler = tuik[tuik["Fiyat"] > 1000].sort_values(by="Fiyat", ascending=False)
print(pahaliUrunler)

pahaliUrunler.sort_values(by=["Urun", "Fiyat"], ascending=[True, False], inplace=True)
print(pahaliUrunler)

tuik = tuik.reset_index(drop=True)
print(tuik)

# ürün: hamsi , lüfer
# fiyat: 50-500
x = tuik[tuik["Urun"].str.contains("hamsi", case=False) | tuik["Urun"].str.contains("lüfer", case=False) & tuik["Fiyat"].between(50, 500)].sort_values(by=["Urun", "Fiyat"], ascending=[True, False])

x.loc[x["Urun"].str.contains("hamsi", case=False), "Urun"] = "Hamsi"
print(x)

x["Urun"].str.startswith("a")
x["Urun"].str.endswith("a")

tuik.query("Fiyat > 50 and Fiyat < 500")