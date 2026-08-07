import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("TUİK.csv", encoding="utf-8")
df["Tarih"] = pd.to_datetime(df["Tarih"], format="%Y-%m")
df = df.sort_values(by=["Urun", "Tarih"]).reset_index(drop=True)
df["Yil"] = df["Tarih"].dt.year
df["Ay"] = df["Tarih"].dt.month

ilk = df.groupby("Urun")["Fiyat"].first()
son = df.groupby("Urun")["Fiyat"].last()
artis = ((son - ilk) / ilk * 100).round(1).sort_values(ascending=False)
enYuksek10 = artis.head(10).sort_values()

#Bulgular
sampiyon = artis.index[0]
sampiyon_oran = artis.iloc[0]
sakin = artis.index[-1]
sakin_oran = artis.iloc[-1]
ortanca = artis.median()
donem_bas = df["Tarih"].min().strftime("%Y-%m")
donem_son = df["Tarih"].max().strftime("%Y-%m")

rapor = f"""#Tarım Ürünleri Fiyat Raporu ({donem_bas} - {donem_son})
## Konu
{donem_bas}-{donem_son} döneminde hangi ürünlerin fiyatı en çok arttı?

## Veri ve Yöntem
TÜİK Üretici Fiyatları; {df['Urun'].nunique()} Ürün, {len(df)}
aylık gözlem.

## Bulgular
* Zam şampiyonu: **{sampiyon}** (%{sampiyon_oran:.0f})
* En az zamlanan: **{sakin}** (%{sakin_oran:.0f})
* Tipik (medyan) ürün artışı: %{ortanca:.0f}

![Zam şampiyonları] (zam_makyajli.png)
Ürünlerin yarısı %{ortanca:.0f}'in üzerinde zamlandı; artışlar ürünler arasında çok eşitsiz dağıldı (%{sakin_oran:.0f} ile  %{sampiyon_oran:.0f})

## Sınırlar
Veriler üretici fiyatıdır; tüketicinin markette gördüğü fiyatı birebir yansıtmaz.
Korelasyon temelli çıkarımlar nedensellik içermez.
"""

with open("fiyat_raporu.md", "w", encoding="utf-8") as f: f.write(rapor)

print("Rapor yazıldı: fiyat_raporu.md")