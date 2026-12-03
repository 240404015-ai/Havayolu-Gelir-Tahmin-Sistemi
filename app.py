import os
from dotenv import load_dotenv

import streamlit as st
import pandas as pd

from sqlalchemy import create_engine
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5433")
DB_NAME = os.getenv("DB_NAME", "ucak_motoru")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

try:
    with engine.connect() as connection:
        st.success("PostgreSQL bağlantısı gerçekleşti ")
except Exception as e:
    st.error(f"Veritabanı bağlantı hatası: {e}")


from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="Airline Revenue Forecast",
    page_icon="✈",
    layout="centered"
)

st.title("✈ Airline Revenue Forecast System")

st.write(
    "Havayolu şirketlerinin gelecekteki toplam gelirini "
    " öğrenin."
)

st.subheader("Tahmin Bilgileri")

forecast_year = st.number_input(
    "Tahmin yılı",
    min_value=2017,
    max_value=2100,
    value=2026,
    step=1
)

expected_expense = st.number_input(
    "Beklenen toplam gider",
    min_value=0.0,
    value=18000000000.0,
    step=100000000.0
)

if st.button("Gelir Tahmini Yap", key="predict_revenue_button"):
        import json
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import LinearRegression

        try:

            kullanici_verisi = {
                "forecast_year": int(forecast_year),
                "expected_expense": float(expected_expense)
            }

            json_verisi = json.dumps(
                kullanici_verisi,
                ensure_ascii=False,
                indent=4
            )

            st.subheader("Kullanıcı Girdileri (JSON)")
            st.code(json_verisi, language="json")

            # 2. Verileri PostgreSQL üzerinden çek
            sorgu = """
                SELECT
                    r.year,
                    r.total_industry AS toplam_gelir,
                    e.total_industry AS toplam_gider
                FROM airline_revenues r
                INNER JOIN airline_expenses e
                    ON r.year = e.year
                WHERE r.year BETWEEN 2013 AND 2016
                ORDER BY r.year
            """

            model_verisi = pd.read_sql_query(sorgu, engine)

            # 3. Model için değişkenleri seç
            X = model_verisi[["year", "toplam_gider"]]
            y = model_verisi["toplam_gelir"]

            # 4. Normalizasyon
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)

            # 5. Modeli eğit
            model = LinearRegression()
            model.fit(X_scaled, y)

            # 6. Kullanıcı girdisini modele hazırla
            yeni_veri = pd.DataFrame({
                "year": [forecast_year],
                "toplam_gider": [expected_expense]
            })

            yeni_veri_scaled = scaler.transform(yeni_veri)

            # 7. Gelir tahmini
            tahmin = model.predict(yeni_veri_scaled)[0]

            # 8. Tahmin sonucunu ekranda göster
            st.success("Gelir tahmini başarıyla oluşturuldu!")

            st.subheader("Tahmin Sonucu")
            st.metric("Tahmin Edilen Toplam Gelir", f"{tahmin:,.2f}")

            st.write("Tahmin yılı:", forecast_year)
            st.write("Beklenen toplam gider:", f"{expected_expense:,.2f}")

            # 9. Tahmini PostgreSQL veritabanına kaydet
            kayit = pd.DataFrame([{
                "forecast_year": int(forecast_year),
                "expected_expense": float(expected_expense),
                "predicted_revenue": float(tahmin),
                "model_name": "LinearRegression"
            }])

            kayit.to_sql(
                "revenue_predictions",
                engine,
                schema="public",
                if_exists="append",
                index=False
            )

            st.success("Tahmin sonucu PostgreSQL veritabanına kaydedildi.")

        except Exception as e:
            st.error(f"Hata oluştu: {e}")


# GEÇMİŞ TAHMİNLERİ VERİTABANINDAN GETİR

st.divider()
st.subheader("Geçmiş Tahminler")

try:
    gecmis_tahminler = pd.read_sql("""
        SELECT
            forecast_year AS "Tahmin Yılı",
            expected_expense AS "Beklenen Toplam Gider",
            predicted_revenue AS "Tahmin Edilen Toplam Gelir",
            model_name AS "Model",
            created_at AS "Kayıt Tarihi"
        FROM revenue_predictions
        ORDER BY created_at DESC
    """, engine)

    if not gecmis_tahminler.empty:
        st.dataframe(
            gecmis_tahminler,
            use_container_width=True,
            hide_index=True
        )
        # Geçmiş tahminlerin grafik gösterimi
        st.subheader("Geçmiş Gelir Tahminleri Grafiği")


        grafik_verisi = (
            gecmis_tahminler
            .groupby("Tahmin Yılı", as_index=False)["Tahmin Edilen Toplam Gelir"]
            .mean()
        )
        st.bar_chart(
            grafik_verisi,
            x="Tahmin Yılı",
            y="Tahmin Edilen Toplam Gelir"

        )



    else:
        st.info("Henüz kayıtlı tahmin bulunmuyor.")

except Exception as e:
    st.error(f"Geçmiş tahminler alınamadı: {e}")
