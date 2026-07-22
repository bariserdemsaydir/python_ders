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