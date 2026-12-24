# Prediksi Nilai Ujian Siswa

## Deskripsi Proyek
Aplikasi ini merupakan sistem prediksi nilai ujian siswa berdasarkan faktor belajar dan kondisi siswa. Aplikasi dibuat menggunakan Python dan Streamlit dengan algoritma Linear Regression.

## Dataset
- Nama dataset: Student Performance Factors
- Jumlah data: 6.607 baris
- Jumlah atribut yang digunakan: 7
- Target prediksi: `Exam_Score`

## Atribut Input
1. `Hours_Studied` – Jam belajar
2. `Attendance` – Persentase kehadiran
3. `Previous_Scores` – Nilai sebelumnya
4. `Tutoring_Sessions` – Jumlah sesi bimbingan
5. `Sleep_Hours` – Jam tidur
6. `Physical_Activity` – Aktivitas fisik
7. `Motivation_Level` – Tingkat motivasi

## Informasi Model
- Algoritma: Linear Regression
- MAE: 1.2379
- MSE: 4.9249
- RMSE: 2.2192
- R²: 0.6516

## Cara Menjalankan Aplikasi

1. Pastikan Python sudah terinstal.
2. Clone repository:

   `git clone https://github.com/AfrijalMaulana/Prediksi_Nilai_Ujian_Siswa.git`

3. Masuk ke folder proyek:

   `cd Prediksi_Nilai_Ujian_Siswa`

4. Instal library:

   `pip install -r requirements.txt`

5. Jalankan aplikasi:

   `streamlit run app.py`

6. Buka alamat lokal yang ditampilkan oleh Streamlit.

## File Proyek
- `app.py` – Kode aplikasi Streamlit.
- `model_exam_score.pkl` – Model Linear Regression yang telah dilatih.
- `requirements.txt` – Daftar library dan versinya.
- `README.md` – Dokumentasi proyek.
