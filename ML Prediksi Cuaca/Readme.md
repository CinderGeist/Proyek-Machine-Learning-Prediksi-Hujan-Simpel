Sistem Prediksi Hujan berbasis machine learning

proyek ini menggunakan dataset Austin weather dari Kaggle yang dibuat oleh GrubenM https://www.kaggle.com/datasets/grubenm/austin-weather
model pelatihan ini menggunakan "random forest classifier" dan diimplementasikan berbentuk web API mengguakan Fast API.

Tujuan
proyek ini bertujuan agar pengguna dapat memprediksi hujan dengan informasi sedikit mungkin
 
struktur kode 
proyek ini memiliki 4 file dan 1 catatan(readme)
1. austin_weather.csv dataset
2. train.py bertujuan untuk melatih model dan menyimpan model
3. main.py bertujuan untuk memuat model dan menjalankan API yang menerima input dan mengeluarkan output
4. index.html bertujuan mengirimkan input ke API dan menampilkan output dari API
5. readme.md sebagai penjelasan

metode
dataset Austin weather memiliki 21 kolom data, salah satunya seperti temphigh, tempavg, dan templow (suhu tinggi, rata-rata, rendah) hal hal seperti ini memperlambat prediksi untuk pengguna karena harus tau suhu paling tinggi, rata", dan rendah maka dari itu proyek ini hanya menggunakan data avg (rata-rata). data ini juga memiliki beberapa data cacat seperti "-", "T", "M", dan data kosong maka data tersebut harus dirubah agar data bersih.

Beberapa kolom yang digunakan sebagai fitur input:

- TempAvgF (Suhu rata-rata)
- DewPointAvgF (Titik embun rata-rata)
- HumidityAvgPercent (Kelembaban rata-rata)
- VisibilityAvgMiles (Jarak pandang rata-rata)
- WindAvgMPH (Kecepatan angin rata-rata)


cara menjalankan :
Disarankan menggunakan python 3.12 atau 3.11

1. buka terminal dari windows atau vscode
2. pindah ke folder dimana file ini disimpan. contoh : cd C:\Users\public\Documents\prediksi hujan
3. buat venv jika belum : python -m venv .venv
4. jalankan venv : .venv\Scripts\activate
5. instal library jika belum : pip install pandas scikit-learn fastapi uvicorn joblib
6. setelah itu latih model : python train.py
7. aktifkan API : uvicorn main:app --reload lalu buka website http://127.0.0.1:8000/docs
8. buka index.html dan input data

