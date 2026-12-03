import pandas as pd
from sqlalchemy import create_engine, text


engine = create_engine(
    "postgresql+psycopg2://postgres:UcakMotoru2026!@localhost:5433/ucak_motoru"
)

expenses = pd.read_sql("SELECT * FROM airline_expenses", engine)
passengers = pd.read_sql("SELECT * FROM airline_passengers", engine)
revenues = pd.read_sql("SELECT * FROM airline_revenues", engine)

print("Gider verileri:")
print(expenses.head())

print("\nYolcu verileri:")
print(passengers.head())

print("\nGelir verileri:")
print(revenues.head())
# VERİ KONTROLÜ

veri_setleri = {
    "Gider": expenses,
    "Yolcu": passengers,
    "Gelir": revenues
}

for isim, df in veri_setleri.items():
    print(f"\n--- {isim} VERİLERİ ---")

    print("Satır ve sütun sayısı:", df.shape)
    print("Eksik veri sayısı:", df.isnull().sum().sum())
    print("Tekrarlanan satır sayısı:", df.duplicated().sum())
    print("Veri türleri:")
    print(df.dtypes)
    print("\nGider verilerindeki eksik değer:")
    print(expenses.isnull().sum()[expenses.isnull().sum() > 0])

    print("\nEksik değerin bulunduğu satır:")
    print(expenses[expenses.isnull().any(axis=1)])
    print(expenses.loc[expenses.isnull().any(axis=1)].isnull())
    print("\nEksik değerin bulunduğu sütun:")
    print(expenses.columns[expenses.isnull().any()])
    print(expenses[["year", "virgin_america"]])
    print(expenses.loc[expenses["year"] == 2000].T)
    expenses["virgin_america"] = expenses["virgin_america"].fillna(0)
    print("Kalan eksik veri:", expenses.isnull().sum().sum())
    print("\nYOLCU VERİLERİ EKSİK DEĞER:")
    print(passengers.isnull().sum().sum())

    print("\nGELİR VERİLERİ EKSİK DEĞER:")
    print(revenues.isnull().sum().sum())

    print("\nGELİR TABLOSU SÜTUNLARI:")
    print(revenues.columns.tolist())

    print("\nYOLCU TABLOSU SÜTUNLARI:")
    print(passengers.columns.tolist())

    print("\nGİDER TABLOSU SÜTUNLARI:")
    print(expenses.columns.tolist())

    print("\nGELİR TABLOSU SON SÜTUNLARI:")
    print(revenues.columns[-5:].tolist())

    print("\nSON 5 YILIN GELİR DEĞERLERİ:")
    print(revenues[["year", "total_all_sectors", "total_industry"]].tail())

    pd.set_option("display.float_format", "{:,.2f}".format)

    print("\nGELİR TABLOSU - TÜM YILLAR:")
    print(
        revenues[
            ["year", "total_all_sectors", "total_industry"]
        ].to_string(index=False)
    )


    model_data = revenues[["year", "total_industry"]].copy()

    model_data = model_data.sort_values("year")

    print("\nMODEL İÇİN SEÇİLEN DEĞİŞKENLER:")
    print(model_data.head())

    print("\nVERİ SETİ BOYUTU:")
    print(model_data.shape)

    print("\nEKSİK DEĞER KONTROLÜ:")
    print(model_data.isnull().sum())

    from sklearn.model_selection import train_test_split


    X = model_data[["year"]]
    y = model_data["total_industry"]

    # İlk 19 yıl eğitim, son 5 yıl test
    X_train = X.iloc[:19]
    X_test = X.iloc[19:]

    y_train = y.iloc[:19]
    y_test = y.iloc[19:]

    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)

    X_test_scaled = scaler.transform(X_test)

    print("\nNORMALİZASYON ÖNCESİ:")
    print(X_train.head())

    print("\nNORMALİZASYON SONRASI EĞİTİM:")
    print(X_train_scaled[:5])

    print("\nNORMALİZASYON SONRASI TEST:")
    print(X_test_scaled)

    print("\nEĞİTİM ORTALAMASI:", scaler.mean_)
    print("EĞİTİM STANDART SAPMASI:", scaler.scale_)

    print("\nEĞİTİM VERİ SETİ:")
    print(X_train["year"].tolist())

    print("\nTEST VERİ SETİ:")
    print(X_test["year"].tolist())

    from sklearn.linear_model import LinearRegression


    model = LinearRegression()

    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)

    print("\nMODEL EĞİTİMİ TAMAMLANDI")

    print("\nGERÇEK VE TAHMİN EDİLEN GELİRLER:")

    results = pd.DataFrame({
        "Yıl": X_test["year"].values,
        "Gerçek Gelir": y_test.values,
        "Tahmin Edilen Gelir": y_pred
    })

    print(results.to_string(index=False))

    print("\nEĞİTİM VERİ BOYUTU:", X_train.shape)
    print("TEST VERİ BOYUTU:", X_test.shape)

    print("\nYOLCU TABLOSU SÜTUNLARI:")
    print(passengers.columns.tolist())

    print("\nGİDER TABLOSU SÜTUNLARI:")
    print(expenses.columns.tolist())

    print("\nYOLCU TABLOSU İLK 5 SATIR:")
    print(passengers.head())

    print("\nGİDER TABLOSU İLK 5 SATIR:")
    print(expenses.head())
    print("\nYOLCU TABLOSU SÜTUNLARI:")
    print(passengers.columns.tolist())

    print("\nGİDER TABLOSU SÜTUNLARI:")
    print(expenses.columns.tolist())

    print("\nYOLCU TABLOSU İLK 5 SATIR:")
    print(passengers.head())

    print("\nGİDER TABLOSU İLK 5 SATIR:")
    print(expenses.head())

    print("\nYILLIK GELİR DEĞİŞİM KONTROLÜ:")

    revenue_check = revenues[["year", "total_industry"]].copy()

    revenue_check["yuzde_degisim"] = (
            revenue_check["total_industry"].pct_change() * 100
    )

    print(revenue_check.to_string(index=False))

    print("\nGELİR VE GİDER KARŞILAŞTIRMASI:")

    comparison = pd.merge(
        revenues[["year", "total_industry"]],
        expenses[["year", "total_industry"]],
        on="year",
        suffixes=("_gelir", "_gider")
    )

    print(comparison.to_string(index=False))


    model_data = revenues[["year", "total_industry"]].copy()

    model_data = model_data.merge(
        passengers[["year", "total_all_sectors"]],
        on="year",
        how="inner"
    )

    model_data = model_data.merge(
        expenses[["year", "total_industry"]],
        on="year",
        how="inner",
        suffixes=("_gelir", "_gider")
    )

    print("\nMODELDE KULLANILACAK DEĞİŞKENLER:")
    print(model_data.head())

    print("\nMODEL VERİSİ BOYUTU:")
    print(model_data.shape)


    model_data = model_data.sort_values("year").copy()

    model_data["gecmis_gelir"] = model_data["total_industry_gelir"].shift(1)
    model_data["gecmis_yolcu"] = model_data["total_all_sectors"].shift(1)
    model_data["gecmis_gider"] = model_data["total_industry_gider"].shift(1)

    model_data = model_data.dropna().reset_index(drop=True)

    print("\nGEÇMİŞ YIL DEĞİŞKENLERİ:")
    print(model_data[[
        "year",
        "gecmis_gelir",
        "gecmis_yolcu",
        "gecmis_gider",
        "total_industry_gelir"
    ]].head())

    print("\nSON VERİ BOYUTU:")
    print(model_data.shape)



    features = [
        "gecmis_gelir",
        "gecmis_yolcu",
        "gecmis_gider"
    ]

    target = "total_industry_gelir"

    X = model_data[features]
    y = model_data[target]

    X_train = X[model_data["year"] <= 2013]
    X_test = X[model_data["year"] > 2013]

    y_train = y[model_data["year"] <= 2013]
    y_test = y[model_data["year"] > 2013]

    print("\nEĞİTİM VERİSİ BOYUTU:", X_train.shape)
    print("TEST VERİSİ BOYUTU:", X_test.shape)

    print("\nEĞİTİM YILLARI:")
    print(model_data.loc[model_data["year"] <= 2013, "year"].tolist())

    print("\nTEST YILLARI:")
    print(model_data.loc[model_data["year"] > 2013, "year"].tolist())


    revenue_data = revenues[["year", "total_industry"]].copy()
    revenue_data = revenue_data.rename(
        columns={"total_industry": "total_industry_gelir"}
    )


    passenger_data = passengers[["year", "total_all_sectors"]].copy()
    passenger_data = passenger_data.rename(
        columns={"total_all_sectors": "total_yolcu"}
    )

    expense_data = expenses[["year", "total_industry"]].copy()
    expense_data = expense_data.rename(
        columns={"total_industry": "total_industry_gider"}
    )

    model_data = revenue_data.merge(
        passenger_data, on="year", how="inner"
    )

    model_data = model_data.merge(
        expense_data, on="year", how="inner"
    )


    model_data = model_data.sort_values("year").reset_index(drop=True)


    model_data["gecmis_gelir"] = (
        model_data["total_industry_gelir"].shift(1)
    )

    model_data["gecmis_yolcu"] = (
        model_data["total_yolcu"].shift(1)
    )

    model_data["gecmis_gider"] = (
        model_data["total_industry_gider"].shift(1)
    )


    model_data = model_data.dropna().reset_index(drop=True)



    print("\nMODELDE KULLANILACAK DEĞİŞKENLER:")
    print(model_data.head())

    print("\nMODEL VERİSİ BOYUTU:")
    print(model_data.shape)


    X = model_data[
        ["gecmis_gelir", "gecmis_yolcu", "gecmis_gider"]
    ]


    y = model_data["total_industry_gelir"]


    train_data = model_data[model_data["year"] <= 2013]
    test_data = model_data[model_data["year"] > 2013]

    X_train = train_data[
        ["gecmis_gelir", "gecmis_yolcu", "gecmis_gider"]
    ]

    X_test = test_data[
        ["gecmis_gelir", "gecmis_yolcu", "gecmis_gider"]
    ]

    y_train = train_data["total_industry_gelir"]
    y_test = test_data["total_industry_gelir"]

    print("\nEĞİTİM VERİSİ BOYUTU:", X_train.shape)
    print("TEST VERİSİ BOYUTU:", X_test.shape)

    print("\nEĞİTİM YILLARI:")
    print(train_data["year"].tolist())

    print("\nTEST YILLARI:")
    print(test_data["year"].tolist())



    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()


    X_train_scaled = scaler.fit_transform(X_train)

    X_test_scaled = scaler.transform(X_test)

    print("\nNORMALİZASYON TAMAMLANDI.")
    print("Ölçeklenmiş eğitim verisi:", X_train_scaled.shape)
    print("Ölçeklenmiş test verisi:", X_test_scaled.shape)



    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    import numpy as np


    model = LinearRegression()

    model.fit(X_train_scaled, y_train)

    print("\nMODEL EĞİTİMİ TAMAMLANDI.")

    y_pred = model.predict(X_test_scaled)

    print("\nGERÇEK VE TAHMİN EDİLEN GELİRLER:")

    sonuclar = pd.DataFrame({
        "Yıl": model_data.loc[
            model_data["year"] > 2013, "year"
        ].values,
        "Gerçek Gelir": y_test.values,
        "Tahmin Edilen Gelir": y_pred
    })

    print(sonuclar.to_string(index=False))


    mae = mean_absolute_error(y_test, y_pred)

    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    mape = np.mean(np.abs((y_test - y_pred) / y_test)) * 100

    r2 = r2_score(y_test, y_pred)

    print("\nMODEL PERFORMANS SONUÇLARI:")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("MAPE (%):", round(mape, 2))
    print("R2:", round(r2, 4))


    print("\nMODEL BİLGİLERİ:")
    print("Model türü: Linear Regression")
    print("Eğitim kayıt sayısı:", len(X_train_scaled))
    print("Test kayıt sayısı:", len(X_test_scaled))
    print("Katsayılar:", model.coef_)
    print("Sabit değer:", model.intercept_)



    kontrol = model_data.copy()
    kontrol = kontrol.sort_values("year").copy()

    kontrol["gelir_degisim_yuzde"] = (
            kontrol["total_industry_gelir"].pct_change() * 100
    )

    kontrol["gider_degisim_yuzde"] = (
            kontrol["total_industry_gider"].pct_change() * 100
    )


    kontrol["supheli_gelir"] = (
            kontrol["gelir_degisim_yuzde"].abs() > 50
    )

    kontrol["supheli_gider"] = (
            kontrol["gider_degisim_yuzde"].abs() > 50
    )

    print("\nYILLIK VERİ TUTARLILIK KONTROLÜ:")
    print(
        kontrol[
            [
                "year",
                "total_industry_gelir",
                "total_industry_gider",
                "gelir_degisim_yuzde",
                "gider_degisim_yuzde"
            ]
        ].to_string(index=False)
    )

    print("\nŞÜPHELİ YILLAR:")
    print(
        kontrol.loc[
            kontrol["supheli_gelir"] | kontrol["supheli_gider"],
            [
                "year",
                "total_industry_gelir",
                "total_industry_gider",
                "gelir_degisim_yuzde",
                "gider_degisim_yuzde"
            ]
        ].to_string(index=False)
    )



kontrol = model_data.sort_values("year").copy()

supheli_yillar = [1998, 1999, 2004, 2005, 2006, 2007,
                  2010, 2011, 2012, 2013, 2017, 2018]

print("\nŞÜPHELİ YILLARIN DETAYLI VERİLERİ:")

print(
    kontrol[kontrol["year"].isin(supheli_yillar)]
    [["year", "total_industry_gelir", "total_industry_gider"]]
    .to_string(index=False)
)




print("\nPOSTGRESQL'DEN ÇEKİLEN HAM GELİR VERİLERİ:")

gelir_kontrol = revenues[
    ["year", "total_industry", "total_all_sectors"]
].copy()

gelir_kontrol = gelir_kontrol.sort_values("year")


gelir_kontrol["gelir_degisim_yuzde"] = (
    gelir_kontrol["total_industry"].pct_change() * 100
)

gelir_kontrol["sektor_degisim_yuzde"] = (
    gelir_kontrol["total_all_sectors"].pct_change() * 100
)


print(
    gelir_kontrol.to_string(
        index=False,
        formatters={
            "total_industry": "{:,.2f}".format,
            "total_all_sectors": "{:,.2f}".format,
            "gelir_degisim_yuzde": "{:.2f}%".format,
            "sektor_degisim_yuzde": "{:.2f}%".format
        }
    )
)

print("\nVERİ KONTROLÜ TAMAMLANDI.")

# çalışma kosuluna uygun yılları sececegim




print("\nGELİR TABLOSU YILLARI:")
print(sorted(revenues["year"].tolist()))

print("\nGİDER TABLOSU YILLARI:")
print(sorted(expenses["year"].tolist()))

print("\nYOLCU TABLOSU YILLARI:")
print(sorted(passengers["year"].tolist()))

print("\nTABLOLARIN KAYIT SAYILARI:")
print("Gelir:", len(revenues))
print("Gider:", len(expenses))
print("Yolcu:", len(passengers))

# Şüpheli yılları geçici olarak ayırdım
supheli_yillar = [1998, 2006, 2012, 2017]


gelir_kontrol = revenues[
    ["year", "total_industry"]
].sort_values("year").copy()


gelir_kontrol["degisim_yuzde"] = (
    gelir_kontrol["total_industry"].pct_change() * 100
)

print("\nŞÜPHELİ YILLAR:")
print(
    gelir_kontrol[
        gelir_kontrol["year"].isin(supheli_yillar)
    ].to_string(index=False)
)


supheli_yillar = [1998, 2006, 2012, 2017]

kontrol = revenues[["year", "total_industry"]].merge(
    expenses[["year", "total_industry"]],
    on="year",
    suffixes=("_gelir", "_gider")
)

kontrol = kontrol.merge(
    passengers[["year"]],
    on="year"
)

print("\nTABLOLAR ARASI KARŞILAŞTIRMA:")
print(
    kontrol[kontrol["year"].isin(supheli_yillar)]
    .to_string(index=False)
)



inceleme = revenues.merge(
    passengers,
    on="year",
    suffixes=("_gelir", "_yolcu")
)

print("\nGELİR VE YOLCU VERİLERİ:")
print(inceleme[
    inceleme["year"].isin([1998, 2006, 2012, 2017])
].to_string(index=False))



inceleme_yillari = [2013, 2014, 2015, 2016]

print("\n2013-2016 GELİR VERİLERİ:")
print(
    revenues[revenues["year"].isin(inceleme_yillari)]
    [["year", "total_industry"]]
    .sort_values("year")
    .to_string(index=False)
)

print("\n2013-2016 GİDER VERİLERİ:")
print(
    expenses[expenses["year"].isin(inceleme_yillari)]
    [["year", "total_industry"]]
    .sort_values("year")
    .to_string(index=False)
)


inceleme_yillari = [2013, 2014, 2015, 2016]

gelir_model = revenues.loc[
    revenues["year"].isin(inceleme_yillari),
    ["year", "total_industry"]
].copy()

gider_model = expenses.loc[
    expenses["year"].isin(inceleme_yillari),
    ["year", "total_industry"]
].copy()


gelir_model = gelir_model.rename(
    columns={"total_industry": "toplam_gelir"}
)

gider_model = gider_model.rename(
    columns={"total_industry": "toplam_gider"}
)


model_verisi = pd.merge(
    gelir_model,
    gider_model,
    on="year",
    how="inner"
)

print("\nMODEL İÇİN SEÇİLEN VERİLER:")
print(model_verisi.to_string(index=False))

print("\nVERİ BOYUTU:")
print(model_verisi.shape)


print("\nDEĞİŞKEN VERİ TİPLERİ:")
print(model_verisi.dtypes)

print("\nİSTATİSTİKSEL ÖZET:")
print(model_verisi.describe())



from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

olceklenmis_degerler = scaler.fit_transform(
    model_verisi[["toplam_gelir", "toplam_gider"]]
)

normalize_verisi = pd.DataFrame(
    olceklenmis_degerler,
    columns=["normalize_gelir", "normalize_gider"]
)

normalize_verisi.insert(
    0, "year", model_verisi["year"].values
)

print("\nNORMALİZASYON SONUÇLARI:")
print(normalize_verisi.to_string(index=False))


X = model_verisi[["year", "toplam_gider"]]
y = model_verisi["toplam_gelir"]

print("\nBAĞIMSIZ DEĞİŞKENLER (X):")
print(X.to_string(index=False))

print("\nBAĞIMLI DEĞİŞKEN (y):")
print(y.to_string(index=False))

print("\nX BOYUTU:", X.shape)
print("y BOYUTU:", y.shape)

from sklearn.model_selection import train_test_split


X_train = X.iloc[:3]
X_test = X.iloc[3:]

y_train = y.iloc[:3]
y_test = y.iloc[3:]

print("\nEĞİTİM VERİSİ:")
print(X_train)

print("\nTEST VERİSİ:")
print(X_test)

print("\nEĞİTİM BOYUTU:", X_train.shape)
print("TEST BOYUTU:", X_test.shape)

from sklearn.preprocessing import StandardScaler


scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)

print("\nNORMALİZE EDİLMİŞ EĞİTİM VERİSİ:")
print(X_train_scaled)

print("\nNORMALİZE EDİLMİŞ TEST VERİSİ:")
print(X_test_scaled)

from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

print("\nMODEL TAHMİNİ:")
print(y_pred)

print("\nGERÇEK GELİR:")
print(y_test.values)


from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import numpy as np


mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
mape = mean_absolute_percentage_error(y_test, y_pred) * 100

print("\nMODEL PERFORMANS SONUÇLARI:")
print("MAE:", mae)
print("RMSE:", rmse)
print("MAPE (%):", mape)

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import numpy as np
import pandas as pd


sonuclar = []

for test_yili in [2014, 2015, 2016]:


    egitim = model_verisi[model_verisi["year"] < test_yili]
    test = model_verisi[model_verisi["year"] == test_yili]

    X_train = egitim[["year", "toplam_gider"]]
    y_train = egitim["toplam_gelir"]

    X_test = test[["year", "toplam_gider"]]
    y_test = test["toplam_gelir"]


    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)


    model = LinearRegression()
    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mape = mean_absolute_percentage_error(y_test, y_pred) * 100

    sonuclar.append({
        "Test Yılı": test_yili,
        "Gerçek Gelir": y_test.iloc[0],
        "Tahmin Edilen Gelir": y_pred[0],
        "MAE": mae,
        "RMSE": rmse,
        "MAPE (%)": mape
    })


sonuc_df = pd.DataFrame(sonuclar)

performans_kayitlari = pd.DataFrame([
    {
        "test_year": 2013,
        "actual_revenue": None,
        "predicted_revenue": None,
        "mae": None,
        "rmse": None,
        "mape": None,
        "evaluation_note": "Ilk yil: onceki egitim verisi olmadigi icin test edilmedi.",
        "model_name": "LinearRegression"
    }
])

# 2014-2016 performans sonuclarini PostgreSQL formatina donusturdüm
for _, satir in sonuc_df.iterrows():
    performans_kayitlari.loc[len(performans_kayitlari)] = {
        "test_year": int(satir["Test Yılı"]),
        "actual_revenue": float(satir["Gerçek Gelir"]),
        "predicted_revenue": float(satir["Tahmin Edilen Gelir"]),
        "mae": float(satir["MAE"]),
        "rmse": float(satir["RMSE"]),
        "mape": float(satir["MAPE (%)"]),
        "evaluation_note": "Genisleyen egitim penceresi ile test edildi.",
        "model_name": "LinearRegression"
    }

# Sonuclari Postgresqle kaydettim
with engine.begin() as conn:
    conn.execute(text("DELETE FROM model_performance"))

performans_kayitlari.to_sql(
    "model_performance",
    engine,
    schema="public",
    if_exists="append",
    index=False
)

print("\nModel performans sonuclari PostgreSQL'e kaydedildi.")
print(performans_kayitlari.to_string(index=False))

print("\nYILLARA GÖRE MODEL PERFORMANSI:")
print(sonuc_df.to_string(index=False))


X_tum = model_verisi[["year", "toplam_gider"]]
y_tum = model_verisi["toplam_gelir"]

# Normalizasyon calısması
scaler_final = StandardScaler()
X_tum_scaled = scaler_final.fit_transform(X_tum)

final_model = LinearRegression()
final_model.fit(X_tum_scaled, y_tum)

print("\nMODEL TÜM VERİLERLE YENİDEN EĞİTİLDİ.")
print("Eğitim kayıt sayısı:", len(X_tum))


print("\nGELECEK YIL GELİR TAHMİNİ")

tahmin_yili = int(input("Tahmin yapılacak yılı giriniz: "))

beklenen_gider = float(
    input("Beklenen toplam gideri giriniz: ")
)


yeni_veri = pd.DataFrame({
    "year": [tahmin_yili],
    "toplam_gider": [beklenen_gider]
})

yeni_veri_scaled = scaler_final.transform(yeni_veri)

tahmin = final_model.predict(yeni_veri_scaled)

print("\nTAHMİN SONUCU")
print("Tahmin yılı:", tahmin_yili)
print("Beklenen toplam gider:", beklenen_gider)
print("Tahmin edilen toplam gelir:", f"{tahmin[0]:,.2f}")


kayit = pd.DataFrame([{
    "forecast_year": int(tahmin_yili),
    "expected_expense": float(beklenen_gider),
    "predicted_revenue": float(tahmin[0]),
    "model_name": "LinearRegression"
}])

kayit.to_sql(
    "revenue_predictions",
    engine,
    schema="public",
    if_exists="append",
    index=False
)

print("\nTAHMİN SONUCU VERİTABANINA KAYDEDİLDİ.")

print("\nBİRLEŞTİRİLMİŞ MODEL VERİSİ:")
print(model_verisi.to_string(index=False))

print("\nYIL SAYISI:")
print(len(model_verisi))