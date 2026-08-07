import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("TUİK.csv", encoding="utf-8")
df["Tarih"] = pd.to_datetime(df["Tarih"], format="%Y-%m")
df = df.sort_values(by=["Urun", "Tarih"]).reset_index(drop=True)
df["Yil"] = df["Tarih"].dt.year
df["Ay"] = df["Tarih"].dt.month

bugday = df[df["Urun"]== "Buğday"]
son6 = bugday.tail(6).sort_values(by="Tarih")
# # Grafik 1

# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
# # sol
# ax1.bar(son6["Tarih"], son6["Fiyat"], color="firebrick")
# ax1.set_ylim(son6["Fiyat"].min() * 0.98, son6["Fiyat"].max() * 1.01)
# ax1.set_title("BUĞDAY FİYATI PATLADI")
# ax1.tick_params(axis="x", rotation=45)

# #sağ
# ax2.bar(son6["Tarih"], son6["Fiyat"], color="steelblue")
# ax2.set_ylim(0, son6["Fiyat"].max() * 1.15)
# ax2.set_title("Buğday Fiyatı 6 Ayda %10 Arttı")
# ax1.tick_params(axis="x", rotation=45)

# plt.tight_layout()
# plt.show()

# Grafik 2
# ilk = df.groupby("Urun")["Fiyat"].first()
# son = df.groupby("Urun")["Fiyat"].last()
# artis = ((son - ilk) / ilk * 100).round(1).sort_values(ascending=False)
# enYuksek10 = artis.head(10).sort_values()

# fig, ax = plt.subplots(figsize=(15,5))
# renkler = ["lightgray"] * len(enYuksek10)
# renkler[-1] = "firebrick"
# ax.barh(enYuksek10.index, enYuksek10.values, color=renkler)
# ax.spines[["top", "right", "left"]].set_visible(False)
# ax.tick_params(left=False)
# plt.tight_layout()
# for i, (urun, deger) in enumerate(enYuksek10.items()):
#     ax.text(deger + 2, i, f"{deger:.0f}", va="center", fontsize=9)
# ax.set_xticks([]) 
# ax.set_title(f"{enYuksek10.index[-1]}, 2,5 yılda %{enYuksek10.iloc[-1]:.0f} ile zam şampiyonu.", loc="left", fontsize=12, fontweight="bold")

# plt.savefig("Barh örneği.png")
# plt.show()



#Grafik 3
# fig, ax = plt.subplots(figsize=(10, 5))
# urunRenk = [("Buğday", "firebrick"), ("Arpa", "lightgray"), ("Mısır", "lightgray")]
# for urun, renk in urunRenk:
#     alt = df[df["Urun"] == urun]
#     ax.plot(alt["Tarih"], alt["Fiyat"], color=renk, linewidth=2.5 if renk != "lightgray" else 1.5)
#     ax.text(alt["Tarih"].iloc[-1], alt["Fiyat"].iloc[-1], f" {urun}", va="center", color=renk if renk != "lightgray" else "gray")
# ax.spines[["top", "right"]].set_visible(False)
# ax.set_title("Buğday, diğer tahıllardan daha hızlı pahalandı.", loc="left", fontweight="bold", fontsize=13)

# ax.text(0, - 0.15, "Kaynak: TUİK üretici fiyatları,2024.01.2026.06 | Fiyatlar TL/Kg",transform=ax.transAxes, fontsize=8, color="gray")
# ax.set_ylabel("Fiyat (TL/KG)")
# plt.tight_layout()
# ax.annotate("2026'da artış hızlandı.", xy=(pd.Timestamp("2026-01-01"), 15.0), xytext=(pd.Timestamp("2024-10-01"), 16.5), arrowprops=dict(arrowstyle="->", color="gray"))
# plt.savefig("3 ürünlü çizgi grafiği örneği.png")
# plt.show()


import otomatikrapor