import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("TUİK.csv", encoding="utf-8")
print(df)
uzunVeriler = df["Urun"].str.len() > 10
df.loc[uzunVeriler, "Urun"] = df.loc[uzunVeriler, "Urun"].str[:10] +"..."
ortalama = df[df["Fiyat"] < 500].groupby("Urun")["Fiyat"].mean()

# ortalama.plot(kind="bar")
# plt.title("Ürünlerin Fiyat Ortalamaları")
# plt.ylabel("Fiyat (₺)")
# plt.xlabel("Ürünler")
# plt.grid(axis="y", alpha=0.3)
# plt.tight_layout()


# plt.show()

# df.groupby("Urun")["Fiyat"].mean().sort_values().plot(kind="barh", color="darkorange")

# plt.title("Ürün Ortalamaları")
# plt.xticks(rotation=45)
#  plt.show()

# df[df["Fiyat"].between(0,100)].plot(x="Urun", y="Fiyat", kind="bar")

# plt.show()

# plt.plot(df["Urun"], df["Fiyat"], color="green", linewidth=2, linestyle="--", marker="o")
# plt.xticks(rotation=45)
# plt.show()

tarihFiltreli = df[df["Tarih"].str.contains("2026", na=False)]
bugday = tarihFiltreli[tarihFiltreli["Urun"].str.contains("buğday", case=False, na=False)]
marul = tarihFiltreli[tarihFiltreli["Urun"].str.contains("marul", case=False, na=False)]
mercimek = tarihFiltreli[tarihFiltreli["Urun"].str.contains("mercimek", case=False, na=False)]

cokluVeri = pd.DataFrame(
    {
        "Tarih": tarihFiltreli["Tarih"].head().reset_index(drop=True),
        "bugday": bugday["Fiyat"].head().reset_index(drop=True),
        "marul": marul["Fiyat"].head().reset_index(drop=True),
        "mercimek": mercimek["Fiyat"].head().reset_index(drop=True)
    }
)
print(cokluVeri)

# plt.plot(figsize=(10, 6))
# plt.plot(cokluVeri["Tarih"], cokluVeri["bugday"], marker="o", label="Buğday")
# plt.plot(cokluVeri["Tarih"], cokluVeri["marul"], marker ="s", label="Marul")
# plt.plot(cokluVeri["Tarih"], cokluVeri["mercimek"], marker ="^", label="Mercimek")
# plt.title("Temel Ürünlerde Tarihsel Ortalama Fiyatlar")
# plt.xlabel("Ay")
# plt.ylabel("Fiyat (₺)")
# plt.legend()
# plt.xticks(rotation=45)
# plt.grid(alpha=0.3)
# plt.tight_layout()

# plt.savefig("Ürün Fiyat Ortalamaları.png", dpi=500)
# plt.show()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
# sol grafik
ortalama.plot(kind="bar", ax=ax1, color="darkblue")
ax1.set_title("Ürün ort fiyat")
ax1.set_title("Ürün ort fiyat")
ax1.set_xlabel("Ürün")
ax1.set_ylabel("Fiyat")
ax1.tick_params(axis="x", rotation=0)
ax1.grid(axis="y", alpha=0.3)

#sağ grafik
ax2.plot(cokluVeri["Tarih"], cokluVeri["bugday"], marker="o", label="Buğday")
ax2.legend()
plt.savefig("İkili Grafik Örnek.png")
plt.show()