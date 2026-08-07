import pandas as pd
# tuik = pd.read_csv("Tarım Ürünleri Üretici Fiyat Endeksi [2020=100] Madde Fiyatları (TL) (TR,DF_TARIM_URUNLERI_UFE_MADDE_FIYAT_V2,1.0).csv", encoding="utf-8", sep=";", decimal=",")
# print(tuik)

# tuik = tuik.dropna(axis=1, how="all")

# tuik = tuik.rename(columns={
#     "TAORBA_2008_2_678":"Urun",
#     "Zaman (2026-06)":"Tarih",
#     "Gözlem" :"Fiyat"
# })

# tuik.drop(columns=["İstatistiksel Gösterge", "Gözlem Sıklığı", "Coğrafi Kapsam", "Baz Yıl"], inplace=True)
# # print(tuik.to_string())


# tuik.loc[tuik["Ölçü Birimi"] == "Türk Lirası/Kilogram (TL/KG)", "Ölçü Birimi"] = "Kilogram"
# tuik.loc[tuik["Ölçü Birimi"] == "Türk Lirası/Metreküp (TL/M3)", "Ölçü Birimi"] = "Metreküp"
# tuik.loc[tuik["Ölçü Birimi"] == "Türk Lirası/Ster (TL/Ster)", "Ölçü Birimi"] = "Ster"
# tuik.loc[tuik["Ölçü Birimi"] == "Türk Lirası/Baş (TL/Baş)", "Ölçü Birimi"] = "Baş"
# tuik.loc[tuik["Ölçü Birimi"] == "Türk Lirası/Adet (TL/Adet)", "Ölçü Birimi"] = "Adet"

# print(tuik["Ölçü Birimi"].value_counts())

# print(tuik)

# print(tuik.describe(include="all"))

# tuik.to_csv("TUİK.csv", index=False)

df = pd.read_csv("TUİK.csv", encoding="utf-8", sep=",")
print(df)

print(df.info())
print(df.describe(include="all"))

olcuBirimleriKullanimOranlari = df["Ölçü Birimi"].value_counts(normalize=True)
print(olcuBirimleriKullanimOranlari)

print(olcuBirimleriKullanimOranlari.map("{:.2%}".format))

print(df["Urun"].unique())
print(df["Urun"].nunique())

urunlerinOrtalamaFiyatlari = df.groupby("Urun")["Fiyat"].mean().round(2).sort_values(ascending=False)
print(urunlerinOrtalamaFiyatlari)

urunlerinOrtalamaFiyatlari.to_csv("Ürünlerin Ortalama Fiyatları.csv")

print(df.groupby("Urun")["Fiyat"].agg(["mean","min", "max"]))

urunlerOrtaUcuzPahali = df.groupby("Urun")["Fiyat"].agg(
    ortalama = "mean",
    en_ucuz = "min",
    en_pahali = "max"
)
print ("\n ========================================================\n")
print(urunlerOrtaUcuzPahali)

aylaraGoreFiyatOrtalamalari = df.groupby(["Urun", "Tarih"])["Fiyat"].mean()
print(aylaraGoreFiyatOrtalamalari)


print(aylaraGoreFiyatOrtalamalari.unstack())
aylaraGoreFiyatOrtalamalari.to_csv("Ürünlerin Aylık Ortalama Fiyatları Unstack.csv")

print("\n === \n", df.__sizeof__)

yilFiltresi = df[df["Tarih"].isin(["2026-06", "2026-07"])]
print(yilFiltresi)


print("\n === \n")
print(df.groupby("Urun")["Fiyat"].mean().idxmax())
