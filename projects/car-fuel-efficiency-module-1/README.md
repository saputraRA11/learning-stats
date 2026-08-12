# Contoh utama — ML Zoomcamp Modul 1

Folder ini memakai `car_fuel_efficiency.csv` sebagai satu data utama untuk
menjalankan materi Modul 1 secara bertahap. Urutan belajar dimulai dari latihan
materi; homework baru dibuka setelah latihan selesai.

## Isi

- `01_latihan_sebelum_homework.ipynb`: **mulai dari sini**. Implementasi latihan
  NumPy, linear algebra, dan Pandas tanpa question atau jawaban homework.
- `source-exercises/`: salinan tiga notebook latihan resmi untuk referensi.
- `module_1_car_fuel_efficiency.ipynb`: tahap sesudah latihan; jangan dibuka
  sebelum checklist dan refleksi pada notebook latihan selesai.
- `data/car_fuel_efficiency.csv`: salinan lokal dataset agar hasil dapat diulang.

## Cara menggunakan contoh ini

1. Buka `01_latihan_sebelum_homework.ipynb` dari folder proyek ini agar path
   `data/...` tetap benar.
2. Pada setiap **Misi latihan**, berhenti dan coba tulis kode sendiri.
3. Bandingkan dengan implementasi tepat di bawah misi, lalu jalankan selnya.
4. Selesaikan pemeriksaan akhir dan tujuh pertanyaan refleksi.
5. Setelah itu saja, lanjut ke notebook homework.
6. Saat berpindah ke modul lain, gunakan urutan latihan → homework, kemudian
   salin pola setiap pertanyaan:
   **pertanyaan sumber → kode/operasi → output penting → jawaban → alasan**.

## Dependensi minimum

```bash
python -m pip install pandas numpy jupyter
jupyter notebook module_1_car_fuel_efficiency.ipynb
```

Versi yang digunakan saat contoh dibuat:

- Python 3.12.13
- Pandas 2.2.3
- NumPy 2.3.5

Versi Pandas merupakan jawaban yang bergantung pada lingkungan, sehingga Q1
dapat berbeda ketika notebook dijalankan di komputer lain.
