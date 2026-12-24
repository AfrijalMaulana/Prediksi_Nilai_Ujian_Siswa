import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Prediksi Nilai Ujian Siswa",
    page_icon="📘",
    layout="centered"
)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "model_exam_score.pkl"

st.title("📘 Prediksi Nilai Ujian Siswa")

st.write(
    "Aplikasi ini digunakan untuk memprediksi nilai ujian siswa "
    "berdasarkan faktor belajar dan kondisi siswa."
)

st.subheader("Informasi Model")

col1, col2 = st.columns(2)

col1.metric("Algoritma", "Linear Regression")
col2.metric("Jumlah Fitur", "7 Atribut")

st.write("**Dataset:** Student Performance Factors")
st.write("**Target Prediksi:** Exam_Score")

st.write("**Metrik Evaluasi Model:**")

metric_col1, metric_col2, metric_col3 = st.columns(3)

metric_col1.metric("MAE", "1.2379")
metric_col2.metric("RMSE", "2.2192")
metric_col3.metric("R²", "0.6516")

st.divider()

@st.cache_resource
def load_model(model_path):
    return joblib.load(model_path)

try:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "File model_exam_score.pkl tidak ditemukan."
        )

    model = load_model(str(MODEL_PATH))

except FileNotFoundError as error:
    st.error(f"Kesalahan: {error}")
    st.stop()

except Exception as error:
    st.error(f"Gagal memuat model: {error}")
    st.stop()

st.subheader("Masukkan Data Siswa")

st.write(
    "Silakan isi seluruh atribut berikut untuk mendapatkan "
    "hasil prediksi nilai ujian."
)

with st.form("form_prediksi"):

    hours_studied = st.number_input(
        "Jam Belajar (Hours_Studied)",
        min_value=0,
        max_value=50,
        value=5,
        step=1
    )

    attendance = st.number_input(
        "Kehadiran (%) (Attendance)",
        min_value=0,
        max_value=100,
        value=80,
        step=1
    )

    previous_scores = st.number_input(
        "Nilai Sebelumnya (Previous_Scores)",
        min_value=0,
        max_value=100,
        value=75,
        step=1
    )

    tutoring_sessions = st.number_input(
        "Sesi Bimbingan (Tutoring_Sessions)",
        min_value=0,
        max_value=20,
        value=2,
        step=1
    )

    sleep_hours = st.number_input(
        "Jam Tidur (Sleep_Hours)",
        min_value=0,
        max_value=24,
        value=7,
        step=1
    )

    physical_activity = st.number_input(
        "Aktivitas Fisik (Physical_Activity)",
        min_value=0,
        max_value=24,
        value=3,
        step=1
    )

    motivation_level = st.selectbox(
        "Tingkat Motivasi (Motivation_Level)",
        ["Low", "Medium", "High"]
    )

    submitted = st.form_submit_button(
        "Prediksi Nilai Ujian"
    )

if submitted:

    input_values = [
        hours_studied,
        attendance,
        previous_scores,
        tutoring_sessions,
        sleep_hours,
        physical_activity
    ]

    if not all(np.isfinite(input_values)):
        st.warning("Input harus berupa angka yang valid.")

    elif not motivation_level:
        st.warning("Tingkat motivasi harus dipilih.")

    else:

        input_data = pd.DataFrame([{
            "Hours_Studied": hours_studied,
            "Attendance": attendance,
            "Previous_Scores": previous_scores,
            "Tutoring_Sessions": tutoring_sessions,
            "Sleep_Hours": sleep_hours,
            "Physical_Activity": physical_activity,
            "Motivation_Level": motivation_level
        }])

        try:
            hasil_prediksi = model.predict(input_data)
            nilai = float(hasil_prediksi[0])

            if not np.isfinite(nilai):
                raise ValueError(
                    "Model menghasilkan nilai prediksi tidak valid."
                )

            nilai = float(np.clip(nilai, 0, 100))

            st.success("Prediksi berhasil dilakukan!")

            st.subheader("Hasil Prediksi")

            st.metric(
                label="Estimasi Nilai Ujian (Exam_Score)",
                value=f"{nilai:.2f}"
            )

            st.info(
                "Nilai di atas merupakan hasil estimasi "
                "berdasarkan model Linear Regression."
            )

            st.subheader("Visualisasi Data Input")

            visualisasi = pd.DataFrame({
                "Jumlah": [
                    hours_studied,
                    attendance,
                    previous_scores,
                    tutoring_sessions,
                    sleep_hours,
                    physical_activity
                ]
            }, index=[
                "Jam Belajar",
                "Kehadiran",
                "Nilai Sebelumnya",
                "Sesi Bimbingan",
                "Jam Tidur",
                "Aktivitas Fisik"
            ])

            st.bar_chart(visualisasi)

        except Exception as error:
            st.error(
                f"Terjadi kegagalan saat melakukan prediksi: {error}"
            )

st.divider()

st.caption(
    "Aplikasi Prediksi Nilai Ujian Siswa | "
    "Linear Regression | Student Performance Factors"
)
