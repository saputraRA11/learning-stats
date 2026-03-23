# Checklist Project Akhir Statistika (Week 4 - 15)

Dokumen ini berisi panduan **Research Question** per materi mingguan untuk masing-masing dataset.

## Pilihan Dataset

| No | Dataset | Link |
|---|---|---|
| 1 | Olist Brazilian E-Commerce | [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) |
| 2 | Women's Clothing Reviews | [Kaggle](https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews) |
| 3 | Airbnb NYC Open Data | [Kaggle](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data) |

---

## Dataset 1: Olist Brazilian E-Commerce

> **Grand Research Question:** *"Faktor-faktor apa saja yang memengaruhi kepuasan pelanggan e-commerce, dan bagaimana memprediksi serta mencegah ketidakpuasan sebelum terjadi?"*

### Week 4 — Distribusi Frekuensi
- **Research Question:** Bagaimana distribusi harga barang yang ditransaksikan? Apakah distribusinya simetris atau condong ke satu sisi (*skewed*)?
- **Metode:** Buat tabel distribusi frekuensi dan histogram dari kolom `price`.
- **Output yang Diharapkan:** Mengetahui bahwa mayoritas transaksi ada di rentang harga tertentu (misal Rp50rb–Rp150rb), dan distribusinya *right-skewed* (ekor kanan panjang karena ada barang mewah).

### Week 5 — Ukuran Pemusatan Data
- **Research Question:** Berapa lama waktu pengiriman yang "normal" dirasakan pelanggan, dan apakah Mean cukup representatif atau justru menyesatkan?
- **Metode:** Hitung selisih `order_delivered_customer_date - order_purchase_timestamp`, lalu cari Mean, Median, Modus.
- **Output yang Diharapkan:** Menemukan bahwa Mean > Median, yang artinya ada pesanan-pesanan yang sangat lambat menarik rata-rata ke atas, sehingga Median lebih cocok sebagai acuan "standar" waktu tunggu.

### Week 6 — Ukuran Penyebaran Data
- **Research Question:** Seberapa stabil (konsisten) durasi pengiriman yang diberikan kurir kepada pelanggan?
- **Metode:** Hitung Standar Deviasi, Variansi, Range, dan IQR dari durasi pengiriman.
- **Output yang Diharapkan:** Jika standar deviasi sangat besar (misal >10 hari), artinya pengiriman sangat tidak konsisten dan perusahaan tidak bisa memberikan janji estimasi yang akurat.

### Week 7 — Ukuran Posisi Data
- **Research Question:** Adakah transaksi dengan ongkos kirim yang anomali (outlier), dan berapa ambang batas ongkir "wajar"?
- **Metode:** Buat Boxplot dari `freight_value`. Hitung Q1, Q3, IQR, batas atas (Q3 + 1.5×IQR). Hitung Persentil ke-90 dari `price`.
- **Output yang Diharapkan:** Menemukan daftar transaksi outlier yang ongkirnya tidak masuk akal untuk diinvestigasi lebih lanjut, serta mengidentifikasi segmen pelanggan VIP (top 10% pengeluaran).

### Week 9 — Pengolahan Data (Python Pandas)
- **Research Question:** Seberapa "kotor" data mentah e-commerce ini, dan strategi pembersihan apa yang tepat agar tidak bias?
- **Metode:** Load multi-CSV (Orders, Products, Reviews), identifikasi Missing Values, duplikat, dan tipe data yang salah. Merge tabel. Drop/imputasi nilai kosong.
- **Output yang Diharapkan:** Dataset gabungan yang bersih dan siap analisis, dengan dokumentasi berapa persen data hilang dan keputusan penanganannya.

### Week 10 — Korelasi Dua Variabel (Pearson)
- **Research Question:** Apakah terdapat hubungan linear yang signifikan antara berat barang (`product_weight_g`) dengan biaya ongkos kirim (`freight_value`)?
- **Metode:** Uji Korelasi Pearson. Buat Scatter Plot dengan garis tren.
- **Output yang Diharapkan:** Nilai korelasi Pearson (r) mendekati +1 membuktikan bahwa berat barang adalah faktor dominan penentu ongkir.

### Week 11 — Regresi Linier Sederhana
- **Research Question:** Dapatkah kita membuat formula prediksi otomatis untuk mengestimasi ongkos kirim hanya berdasarkan berat barang?
- **Metode:** Bangun model OLS: X = `product_weight_g` → Y = `freight_value`. Cari slope (m) dan konstanta (c).
- **Output yang Diharapkan:** Sebuah rumus `ongkir = m × berat + c` yang bisa dipakai untuk kalkulasi harga kirim barang baru sebelum checkout.

### Week 12 — Korelasi Data Ordinal (Spearman)
- **Research Question:** Apakah semakin lama keterlambatan pengiriman, maka rating kepuasan pelanggan (ordinal 1-5) secara signifikan ikut turun?
- **Metode:** Hitung selisih `delivered - estimated` sebagai variabel keterlambatan. Uji Korelasi Spearman dengan `review_score`.
- **Output yang Diharapkan:** Nilai Spearman negatif yang signifikan, membuktikan bahwa keterlambatan berbanding terbalik dengan kepuasan.

### Week 13 — Visualisasi Data Multi Dimensi
- **Research Question:** Kategori produk mana yang secara visual paling banyak menyumbang kombinasi ongkir tinggi DAN keterlambatan tinggi?
- **Metode:** Buat Scatter Plot (X: `freight_value`, Y: keterlambatan), warnai titik berdasarkan `product_category_name` (dimensi ke-3).
- **Output yang Diharapkan:** Visualisasi yang memperlihatkan cluster warna tertentu (misal: produk elektronik besar) mendominasi kuadran kanan-atas (mahal + telat).

### Week 14 — Multiple Regression
- **Research Question:** Dari kombinasi waktu kirim, harga barang, ongkir, dan berat, faktor mana yang paling kuat memprediksi rating kepuasan pelanggan?
- **Metode:** Bangun Multiple Regression: Y = `review_score`, X1 = durasi kirim, X2 = `price`, X3 = `freight_value`, X4 = `product_weight_g`. Evaluasi R-Squared dan koefisien tiap variabel.
- **Output yang Diharapkan:** Model prediksi dengan R² yang terukur, plus ranking variabel mana yang koefisiennya paling besar (misal: durasi kirim paling dominan memengaruhi rating).

### Week 15 — Data Tidak Terstruktur (Text Mining)
- **Research Question:** Apa topik keluhan utama yang ditulis pelanggan pada komentar review rating 1 bintang?
- **Metode:** Filter `review_score == 1`, ambil `review_comment_message`. Lowercase, stopword removal, hitung frekuensi kata, buat Word Cloud.
- **Output yang Diharapkan:** Word Cloud yang menampilkan kata-kata dominan seperti "atraso" (telat), "defeito" (cacat), "errado" (salah), sehingga tim bisa fokus memperbaiki area keluhan terbesar.

---

## Dataset 2: Women's Clothing Reviews

> **Grand Research Question:** *"Karakteristik produk dan demografi pelanggan seperti apa yang menentukan kepuasan serta kesediaan merekomendasikan sebuah pakaian?"*

### Week 4 — Distribusi Frekuensi
- **Research Question:** Bagaimana profil demografi usia pembeli pakaian? Apakah terdistribusi normal atau terkonsentrasi di rentang usia tertentu?
- **Metode:** Buat tabel distribusi frekuensi dan histogram dari kolom `Age`.
- **Output yang Diharapkan:** Menemukan bahwa mayoritas pembeli berada di rentang 30-40 tahun, dengan distribusi yang sedikit *right-skewed*.

### Week 5 — Ukuran Pemusatan Data
- **Research Question:** Secara keseluruhan, apakah pelanggan cenderung puas atau kecewa terhadap produk pakaian kita?
- **Metode:** Hitung Mean, Median, Modus dari kolom `Rating`.
- **Output yang Diharapkan:** Modus = 5 dan Median = 4 menunjukkan mayoritas puas, namun Mean yang lebih rendah menandakan ada kelompok yang sangat tidak puas.

### Week 6 — Ukuran Penyebaran Data
- **Research Question:** Apakah opini pelanggan terhadap produk seragam, atau sangat terpecah-belah (polarized)?
- **Metode:** Hitung Standar Deviasi, Variansi, dan IQR dari kolom `Rating`.
- **Output yang Diharapkan:** Jika standar deviasi tinggi (>1.2), artinya ada polarisasi — produk tertentu sangat disukai sekaligus sangat dibenci.

### Week 7 — Ukuran Posisi Data
- **Research Question:** Adakah reviewer yang memberikan jumlah feedback jauh di atas normal (super reviewer)? Berapa ambang batasnya?
- **Metode:** Buat Boxplot dari `Positive Feedback Count`. Hitung Q1, Q3, IQR, Persentil ke-90.
- **Output yang Diharapkan:** Menemukan outlier reviewer yang feedbacknya ratusan kali, yang bisa jadi influencer atau bot yang perlu diinvestigasi.

### Week 9 — Pengolahan Data (Python Pandas)
- **Research Question:** Seberapa banyak review yang kehilangan teks komentarnya, dan apakah data yang hilang tersebut acak atau ada polanya?
- **Metode:** Load CSV, cek Missing Values di `Review Text`, `Title`, `Division Name`. Analisis apakah missing data terkonsentrasi di rating rendah.
- **Output yang Diharapkan:** Dokumentasi persentase data hilang per kolom, dan keputusan: drop baris tanpa teks (karena nanti dibutuhkan di Week 15) atau pertahankan untuk analisis numerik.

### Week 10 — Korelasi Dua Variabel (Pearson)
- **Research Question:** Apakah usia pelanggan berkorelasi dengan tingkat rating yang diberikan? (Apakah pembeli tua lebih toleran?)
- **Metode:** Uji Korelasi Pearson antara `Age` dengan `Rating`. Buat Scatter Plot.
- **Output yang Diharapkan:** Nilai korelasi lemah atau mendekati 0, yang artinya usia bukan faktor penentu kepuasan — faktor lain lebih dominan.

### Week 11 — Regresi Linier Sederhana
- **Research Question:** Bisakah jumlah feedback positif yang diterima sebuah review diprediksi hanya dari usia penulisnya?
- **Metode:** Bangun model OLS: X = `Age` → Y = `Positive Feedback Count`.
- **Output yang Diharapkan:** Model kemungkinan lemah (R² rendah), membuktikan bahwa usia saja tidak cukup untuk memprediksi engagement — perlu variabel lain (→ motivasi untuk Week 14).

### Week 12 — Korelasi Data Ordinal (Spearman)
- **Research Question:** Apakah pelanggan yang merekomendasikan produk (`Recommended IND`) juga konsisten memberikan rating tinggi?
- **Metode:** Uji Korelasi Spearman antara `Recommended IND` (ordinal binary 0/1) dengan `Rating` (ordinal 1-5).
- **Output yang Diharapkan:** Korelasi Spearman positif kuat (~0.7+), membuktikan bahwa rekomendasi dan rating saling sejalan.

### Week 13 — Visualisasi Data Multi Dimensi
- **Research Question:** Divisi pakaian mana yang rating-nya paling bermasalah di kelompok usia tertentu?
- **Metode:** Buat Scatter Plot (X: `Age`, Y: `Rating`), warnai berdasarkan `Division Name`. Tambahkan facet per `Department Name`.
- **Output yang Diharapkan:** Pola visual bahwa divisi tertentu (misal: "Initmates") mendapat rating rendah khususnya dari kelompok usia 20-an.

### Week 14 — Multiple Regression
- **Research Question:** Dari kombinasi usia, rating, dan jumlah feedback, faktor mana yang paling kuat memengaruhi keputusan pelanggan merekomendasikan produk?
- **Metode:** Bangun Multiple Regression: Y = `Recommended IND`, X1 = `Age`, X2 = `Rating`, X3 = `Positive Feedback Count`. Evaluasi R-Squared dan koefisien.
- **Output yang Diharapkan:** `Rating` memiliki koefisien paling besar, membuktikan bahwa kepuasan produk jauh lebih dominan daripada faktor demografi dalam memengaruhi rekomendasi.

### Week 15 — Data Tidak Terstruktur (Text Mining)
- **Research Question:** Apa keluhan spesifik yang paling sering ditulis pelanggan di review pakaian yang mendapat rating 1-2?
- **Metode:** Filter `Rating <= 2`, ambil `Review Text`. Lowercase, stopword removal, hitung frekuensi kata, buat Word Cloud.
- **Output yang Diharapkan:** Kata dominan seperti "size", "fit", "fabric", "quality" mengungkap bahwa masalah utama ada di ketidaksesuaian ukuran dan kualitas bahan.

---

## Dataset 3: Airbnb NYC Open Data

> **Grand Research Question:** *"Apa yang menentukan harga sewa penginapan di New York City, dan bagaimana seorang host bisa mengoptimalkan listing-nya agar kompetitif?"*

### Week 4 — Distribusi Frekuensi
- **Research Question:** Bagaimana distribusi harga sewa per malam di NYC? Apakah terdistribusi normal atau heavily skewed?
- **Metode:** Buat tabel distribusi frekuensi dan histogram dari kolom `price`.
- **Output yang Diharapkan:** Distribusi *right-skewed* ekstrem — mayoritas di bawah $200/malam, dengan ekor panjang hingga ribuan dolar.

### Week 5 — Ukuran Pemusatan Data
- **Research Question:** Berapa harga sewa yang "wajar" sebagai ekspektasi wisatawan? Apakah Mean bisa dipercaya atau terdistorsi oleh listing mewah?
- **Metode:** Hitung Mean, Median, Modus dari `price`.
- **Output yang Diharapkan:** Mean ($152) jauh lebih besar dari Median ($106), membuktikan bahwa listing mewah mendistorsi rata-rata. Median lebih cocok jadi acuan harga "normal".

### Week 6 — Ukuran Penyebaran Data
- **Research Question:** Seberapa besar kesenjangan harga antar wilayah NYC? Apakah Manhattan jauh lebih mahal dan bervariasi dibanding Brooklyn?
- **Metode:** Hitung Standar Deviasi, Variansi, Range, IQR dari `price` per `neighbourhood_group`.
- **Output yang Diharapkan:** Manhattan memiliki standar deviasi dan range tertinggi, menunjukkan variasi harga paling liar. Bronx paling stabil/murah.

### Week 7 — Ukuran Posisi Data
- **Research Question:** Adakah listing dengan harga sangat tidak wajar (outlier)? Berapa harga minimum agar masuk kategori premium top 10%?
- **Metode:** Buat Boxplot `price` per `neighbourhood_group`. Hitung Persentil ke-90.
- **Output yang Diharapkan:** Persentil ke-90 = ~$300/malam. Listing di atas angka ini tergolong premium. Outlier di atas $1000 perlu diinvestigasi (mungkin listing bulanan yang salah input).

### Week 9 — Pengolahan Data (Python Pandas)
- **Research Question:** Kolom data mana yang paling banyak kosong, dan apakah data yang hilang tersebut bisa memengaruhi hasil analisis?
- **Metode:** Load CSV, cek Missing Values (terutama `last_review`, `reviews_per_month`). Imputasi atau drop.
- **Output yang Diharapkan:** Listing tanpa review (`last_review` = NaN) diidentifikasi sebagai listing baru/tidak aktif. `reviews_per_month` diimputasi 0 untuk listing yang belum pernah di-review.

### Week 10 — Korelasi Dua Variabel (Pearson)
- **Research Question:** Apakah listing yang lebih murah cenderung mendapat lebih banyak review (karena lebih laris dan terjangkau)?
- **Metode:** Uji Korelasi Pearson antara `price` dengan `number_of_reviews`. Buat Scatter Plot.
- **Output yang Diharapkan:** Korelasi negatif lemah, menunjukkan kecenderungan listing murah lebih sering di-review, tapi hubungannya tidak terlalu kuat.

### Week 11 — Regresi Linier Sederhana
- **Research Question:** Bisakah minimum malam menginap (`minimum_nights`) saja digunakan untuk memprediksi harga listing?
- **Metode:** Bangun model OLS: X = `minimum_nights` → Y = `price`.
- **Output yang Diharapkan:** Model sangat lemah (R² rendah), membuktikan bahwa minimum malam saja bukan penentu harga — dibutuhkan variabel lain (→ motivasi untuk Week 14).

### Week 12 — Korelasi Data Ordinal (Spearman)
- **Research Question:** Apakah tipe kamar (Shared < Private < Entire home) berkorelasi secara monoton dengan tingkat harga?
- **Metode:** Encode `room_type` menjadi ordinal (Shared=1, Private=2, Entire=3). Uji Korelasi Spearman dengan `price`.
- **Output yang Diharapkan:** Korelasi Spearman positif signifikan, membuktikan bahwa semakin eksklusif tipe kamarnya, harganya cenderung semakin mahal.

### Week 13 — Visualisasi Data Multi Dimensi
- **Research Question:** Bagaimana peta persebaran harga listing di NYC berdasarkan lokasi geografis dan tipe kamar secara visual?
- **Metode:** Buat Scatter Plot geografis (X: `longitude`, Y: `latitude`), warnai berdasarkan `price` (gradient), bedakan marker per `room_type`.
- **Output yang Diharapkan:** Peta yang menunjukkan konsentrasi warna merah (mahal) di Lower Manhattan dan Williamsburg, dengan "Entire home" mendominasi area premium.

### Week 14 — Multiple Regression
- **Research Question:** Dari semua faktor (lokasi, tipe kamar, ketersediaan, jumlah review), mana yang paling kuat menentukan harga sewa?
- **Metode:** Bangun Multiple Regression: Y = `price`, X1 = `room_type` (encoded), X2 = `minimum_nights`, X3 = `number_of_reviews`, X4 = `availability_365`. Evaluasi R-Squared dan koefisien.
- **Output yang Diharapkan:** `room_type` memiliki koefisien terbesar, membuktikan bahwa tipe kamar adalah faktor paling dominan. R² bisa jadi moderate, menunjukkan ada faktor lain (lokasi spesifik, fasilitas) yang belum tertangkap oleh model.

### Week 15 — Data Tidak Terstruktur (Text Mining)
- **Research Question:** Kata kunci apa yang membedakan judul listing termahal dengan listing termurah? Apakah pemilihan kata di judul bisa memengaruhi persepsi harga?
- **Metode:** Pisahkan listing ke grup Mahal (Persentil ≥ 90) dan Murah (Persentil ≤ 10). Ambil kolom `name`, bersihkan teks, buat Word Cloud per grup.
- **Output yang Diharapkan:** Grup mahal didominasi kata "luxury", "penthouse", "stunning view". Grup murah didominasi "cozy", "budget", "near subway". Insight: pemilihan kata judul bisa menjadi strategi *branding* bagi host.
