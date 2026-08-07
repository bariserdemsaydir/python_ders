import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("TUİK.csv", encoding="utf-8")
df["Tarih"] = pd.to_datetime(df["Tarih"], format="%Y-%m")
df = df.sort_values(by=["Urun", "Tarih"]).reset_index(drop=True)
df["Yil"] = df["Tarih"].dt.year
df["Ay"] = df["Tarih"].dt.month

print(df)

ilk = df.groupby("Urun")["Fiyat"].first()
son = df.groupby("Urun")["Fiyat"].last()
artis = ((son - ilk) / ilk * 100).round(1).sort_values(ascending=False)

print(artis)

#SEA BORN

# sns.histplot (x=artis, bins=12, kde=True)
# plt.title("Artış Değerleri")
# plt.xlabel("Artış (%)")
# plt.ylabel("Ürün Sayısı")
# plt.show() 

dfPivot = df.pivot_table(index="Tarih", columns="Urun", values="Fiyat")
dfPivot = dfPivot.rename(columns={
    "Tavuk yumurtası, kabuklu, taze":"Yumurta"
})
istenilenSutunlar = dfPivot.columns.str.contains("buğday|arpa|yumurta", case=False, na=False)

print(dfPivot.loc[: , istenilenSutunlar].head())

# 2. YOL
print("2.yol \n")
print(dfPivot[["Buğday", "Arpa", "Yumurta"]].head())

#KORELASYON

istenilenUrunler = ["Buğday", "Arpa", "Yumurta"]
korelasyon = dfPivot[istenilenUrunler].corr()

# plt.figure(figsize=(10, 7))
# sns.heatmap(korelasyon, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
# plt.title("Koralsyon Grafiği")
# plt.savefig("Korelasyon.png")
# plt.show()

# PAIRPLOT ÖRNEĞİ
# sns.pairplot(dfPivot[["Buğday","Arpa", "Yumurta"]])
# plt.show()

tipDF = sns.load_dataset("tips")
# plt.figure(figsize=(12, 7))
# sns.regplot(data=tipDF, x="total_bill", y="tip", color="teal", scatter_kws={'alpha':0.6})
# plt.title("Toplam Hesap ve Bahşiş Grafiği")
# plt.xlabel("Toplam Hesap")
# plt.ylabel("Toplam Bahşiş")
# plt.show()

# plt.figure(figsize=(10, 5))
# sns.barplot(data=tipDF, x="day", y="total_bill", hue="sex", palette="Set2")
# plt.legend(title="Cinsiyet", labels=["Erkek", "Kadın"])
# plt.ylabel("Toplam Hesap")
# plt.xlabel("Gün")
# plt.show()

# sns.boxplot(data=tipDF, x="smoker", y="tip", palette="Pastel1")
# plt.title("Sihara içen/İçmeyen müşterilerin bahşiş dağılımı")
# plt.legend(title="Cinsiyet", labels=["Erkek","Kadın"])
# plt.xticks(ticks=[0,1], labels=["Evet", "Hayır"], rotation=45)
# plt.xlabel("Sigara içme durumu")
# plt.ylabel("Bahşiş")
# plt.show()

iris = sns.load_dataset("iris")
# sns.pairplot(iris,hue="species", corner=True, palette="husl")
# plt.show()

sns.relplot(data=tipDF, x="total_bill", y="tip", col="time", hue="smoker", kind="scatter", height=4, aspect=1.2)
sns.set_theme(style="whitegrid", palette="muted")
sns.histplot(tipDF["total_bill"], kde=True)
plt.show()