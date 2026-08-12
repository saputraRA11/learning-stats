# Mindmap Belajar Machine Learning Berbasis ML Zoomcamp

> Untuk jalur yang lebih luas—mencakup model di luar repo, audit kecukupan dataset, dan best practice—lanjutkan ke [expanded-ml-learning-roadmap.md](expanded-ml-learning-roadmap.md).

## Tujuan dokumen

Dokumen ini adalah peta belajar untuk mengerjakan dataset yang tercantum di folder `dataset-others/` dengan pola belajar Machine Learning Zoomcamp.

Aturan utamanya:

- Pertanyaan atau masalah **tidak dibuat sendiri**.
- Semua pertanyaan inti di jalur utama berasal dari homework resmi Machine Learning Zoomcamp cohort 2025.
- Pertanyaan diterjemahkan dan dipadatkan ke bahasa Indonesia tanpa mengganti target, fitur, pembagian data, seed, model, atau metriknya.
- Jangan membuka pertanyaan homework sebelum latihan materi pada modul tersebut selesai diimplementasikan.
- Gunakan notebook materi/exercise resmi di folder modul sebagai tahap latihan; question source baru dibuka pada tahap evaluasi.
- Jangan melihat solusi sebelum seluruh jawaban dan bukti eksperimen selesai dicatat.
- Temuan tambahan boleh dicatat sebagai *observasi*, tetapi jangan mengubahnya menjadi pertanyaan penelitian baru.

> Catatan data: saat dokumen ini dibuat, `dataset-others/` berisi daftar URL dan pemetaan dataset, bukan salinan CSV/ZIP-nya. Dataset perlu diunduh dari URL yang sudah tersedia.

## Mindmap utama

```text
BELAJAR MACHINE LEARNING
│
├── 0. Aturan kerja
│   ├── gunakan pertanyaan resmi dari sumber
│   ├── catat jawaban, kode, tabel/grafik, dan kesimpulan
│   ├── pisahkan train/validation/test sesuai instruksi
│   └── jaga reproducibility: versi library, seed, dan parameter
│
├── 1. Introduction to Machine Learning
│   ├── data: car_fuel_efficiency.csv
│   ├── membaca dan mengenali struktur data
│   ├── missing values dan statistik deskriptif
│   ├── filtering dan operasi NumPy
│   └── mengenali bentuk dasar linear regression
│
├── 2. Machine Learning for Regression
│   ├── data: car_fuel_efficiency.csv
│   ├── target: fuel_efficiency_mpg
│   ├── EDA distribusi target
│   ├── penanganan missing value
│   ├── baseline linear regression
│   ├── regularization
│   ├── stabilitas terhadap random seed
│   └── evaluasi final dengan RMSE test
│
├── 3. Machine Learning for Classification
│   ├── data: course_lead_scoring.csv
│   ├── target: converted
│   ├── EDA kategorikal dan numerik
│   ├── correlation dan mutual information
│   ├── one-hot encoding
│   ├── logistic regression
│   ├── feature elimination
│   └── regularization parameter C
│
├── 4. Evaluation Metrics for Classification
│   ├── data: course_lead_scoring.csv
│   ├── melanjutkan model klasifikasi
│   ├── ROC AUC
│   ├── threshold
│   ├── precision dan recall
│   ├── F1 score
│   ├── 5-fold cross-validation
│   └── hyperparameter tuning
│
├── 6. Decision Trees & Ensemble Learning
│   ├── data: car_fuel_efficiency.csv
│   ├── target: fuel_efficiency_mpg
│   ├── decision tree regressor
│   ├── random forest
│   ├── n_estimators dan max_depth
│   ├── feature importance
│   └── XGBoost dan eta
│
└── 8. Neural Networks & Deep Learning
    ├── data: straight-curly hair images
    ├── target: binary hair-type class
    ├── CNN dari awal dengan PyTorch
    ├── loss function dan jumlah parameter
    ├── training/validation history
    ├── data augmentation
    └── evaluasi accuracy dan loss
```

## Alur kerja untuk setiap modul

Gunakan urutan berikut tanpa melompati tahap:

1. Buka materi dan notebook exercise resmi pada folder modul; jangan buka homework dulu.
2. Unduh dataset dari URL yang dicantumkan.
3. Buat notebook latihan khusus dan implementasikan konsep dari exercise pada dataset pilihan.
4. Jalankan seluruh latihan, assertion/pemeriksaan, dan refleksi konsep sampai selesai.
5. Setelah latihan selesai, baru buka pertanyaan resmi pada bagian modul.
6. Buat notebook homework terpisah dan tulis identitas sumber data serta pertanyaan di bagian atasnya.
7. Kerjakan hanya persiapan data yang diperintahkan.
8. Lakukan EDA yang diminta oleh pertanyaan sumber.
9. Bangun model dengan split, seed, fitur, dan parameter yang ditentukan.
10. Simpan angka hasil eksperimen sebelum memilih jawaban.
11. Jawab pertanyaan berdasarkan output kode, bukan tebakan.
12. Tulis kesimpulan yang menjelaskan hubungan bukti dengan jawaban.

Format bukti untuk setiap pertanyaan:

```markdown
### Q...

- Pertanyaan sumber:
- Kode/operasi yang digunakan:
- Output penting:
- Jawaban:
- Alasan berdasarkan output:
```

---

# Jalur utama

## Modul 1 — Introduction to Machine Learning

### Sumber resmi

- Dataset: [car_fuel_efficiency.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/car_fuel_efficiency.csv)
- Pertanyaan: [Homework Module 1 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/01-intro/homework.md)

### Cabang belajar

```text
Pandas dan NumPy
├── periksa versi Pandas
├── baca CSV
├── hitung record dan kategori
├── periksa missing values
├── filter baris berdasarkan origin
├── median, mode, dan imputasi
└── operasi matriks sebagai pengantar linear regression
```

### Pertanyaan yang harus dijawab

- [ ] Q1. Versi Pandas apa yang terpasang?
- [ ] Q2. Berapa jumlah record dalam dataset?
- [ ] Q3. Berapa banyak jenis bahan bakar yang ada?
- [ ] Q4. Berapa kolom yang mempunyai missing value?
- [ ] Q5. Berapa nilai maksimum `fuel_efficiency_mpg` untuk mobil dari Asia?
- [ ] Q6. Apakah median `horsepower` berubah setelah missing value diisi dengan modus `horsepower`?
- [ ] Q7. Untuk tujuh mobil Asia pertama dan kolom `vehicle_weight` serta `model_year`, hitung operasi matriks yang ditentukan sumber, lalu tentukan jumlah elemen vektor `w`.

### Bukti minimum

- Nilai `shape`, `nunique`, dan jumlah missing value.
- Hasil filter mobil Asia.
- Median sebelum dan sesudah imputasi.
- Bentuk matriks `X`, `XTX`, dan vektor `w`.

### Selesai jika

- [ ] Semua jawaban mempunyai output kode.
- [ ] Tidak ada target atau pertanyaan tambahan yang dibuat sendiri.
- [ ] Operasi NumPy pada Q7 dapat dijalankan ulang.

---

## Modul 2 — Machine Learning for Regression

### Sumber resmi

- Dataset: [car_fuel_efficiency.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/car_fuel_efficiency.csv)
- Pertanyaan: [Homework Module 2 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/02-regression/homework.md)
- Tujuan resmi: membuat model regresi untuk memprediksi `fuel_efficiency_mpg`.

### Data yang diizinkan oleh sumber

Gunakan hanya:

- `engine_displacement`
- `horsepower`
- `vehicle_weight`
- `model_year`
- `fuel_efficiency_mpg` sebagai target

### Cabang belajar

```text
Regression
├── EDA
│   └── apakah fuel_efficiency_mpg memiliki long tail?
├── data preparation
│   ├── identifikasi kolom yang missing
│   ├── shuffle seed 42
│   └── split 60% / 20% / 20%
├── baseline
│   ├── imputasi 0
│   └── imputasi mean training
├── regularization
│   └── bandingkan nilai r
├── stability
│   └── bandingkan seed 0 sampai 9
└── final evaluation
    └── gabungkan train+validation dan ukur RMSE test
```

### Pertanyaan yang harus dijawab

- [ ] EDA. Apakah distribusi `fuel_efficiency_mpg` memiliki long tail?
- [ ] Q1. Kolom mana yang memiliki missing value?
- [ ] Q2. Berapa median `horsepower`?
- [ ] Q3. Mana yang menghasilkan RMSE validasi lebih baik: missing value diisi `0` atau mean dari training set?
- [ ] Q4. Nilai `r` mana yang memberikan RMSE validasi terbaik dari `[0, 0.01, 0.1, 1, 5, 10, 100]`?
- [ ] Q5. Berapa standar deviasi RMSE validasi untuk seed `0` sampai `9`?
- [ ] Q6. Dengan seed `9`, train+validation digabung, imputasi `0`, dan `r=0.001`, berapa RMSE test?

### Bukti minimum

- Histogram atau ringkasan distribusi target untuk pertanyaan EDA.
- Ukuran train/validation/test.
- Tabel perbandingan imputasi dan RMSE.
- Tabel `r` terhadap RMSE.
- Tabel seed terhadap RMSE serta standar deviasinya.
- Satu hasil final pada test set; test set tidak digunakan memilih model.

### Selesai jika

- [ ] Mean imputasi dihitung hanya dari training set.
- [ ] Validation digunakan untuk perbandingan; test hanya untuk evaluasi final.
- [ ] Seluruh RMSE dihitung dengan prosedur yang sama.

---

## Modul 3 — Machine Learning for Classification

### Sumber resmi

- Dataset: [course_lead_scoring.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/course_lead_scoring.csv)
- Pertanyaan: [Homework Module 3 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/03-classification/homework.md)
- Target resmi: `converted`, yaitu apakah klien mendaftar ke platform atau tidak.

### Persiapan sesuai sumber

- Missing kategorikal diisi `"NA"`.
- Missing numerik diisi `0.0`.
- Split train/validation/test sebesar 60%/20%/20% dengan seed `42`.
- Target `converted` dikeluarkan dari feature dataframe.

### Cabang belajar

```text
Classification
├── data understanding
│   ├── mode kategori
│   └── correlation matrix numerik
├── feature importance
│   ├── mutual information kategorikal
│   └── feature elimination
├── representation
│   └── one-hot encoding
├── model
│   └── logistic regression
└── tuning
    └── regularization C
```

### Pertanyaan yang harus dijawab

- [ ] Q1. Apa modus kolom `industry`?
- [ ] Q2. Dari pasangan yang diberikan sumber, pasangan fitur numerik mana yang memiliki korelasi terbesar?
- [ ] Q3. Di antara `industry`, `location`, `lead_source`, dan `employment_status`, mana yang memiliki mutual information terbesar terhadap `converted` pada training set?
- [ ] Q4. Berapa accuracy validasi logistic regression dengan one-hot encoding dan parameter resmi?
- [ ] Q5. Di antara `industry`, `employment_status`, dan `lead_score`, fitur mana yang menghasilkan perubahan accuracy terkecil ketika dikeluarkan?
- [ ] Q6. Nilai `C` mana yang memberikan accuracy validasi terbaik dari `[0.01, 0.1, 1, 10, 100]`?

Parameter Q4:

```python
LogisticRegression(
    solver="liblinear",
    C=1.0,
    max_iter=1000,
    random_state=42,
)
```

### Bukti minimum

- Tabel missing value dan mode `industry`.
- Correlation matrix fitur numerik.
- Tabel mutual information fitur kategorikal.
- Accuracy baseline pada validation set.
- Tabel hasil feature elimination.
- Tabel `C` terhadap accuracy.

### Selesai jika

- [ ] Mutual information hanya dihitung pada training set.
- [ ] Encoding dipelajari dari training set.
- [ ] Model pembanding memakai prosedur yang sama.

---

## Modul 4 — Evaluation Metrics for Classification

### Sumber resmi

- Dataset: [course_lead_scoring.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/course_lead_scoring.csv)
- Pertanyaan: [Homework Module 4 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/04-evaluation/homework.md)
- Target resmi: `converted`.

> Catatan sumber: teks Q1 menyebut ground truth `y`, sedangkan bagian dataset menetapkan target `converted`. Ikuti maksud dataset, yaitu gunakan `converted` sebagai ground truth; jangan membuat kolom target baru.

### Persiapan sesuai sumber

- Missing kategorikal diisi `"NA"`.
- Missing numerik diisi `0.0`.
- Split 60%/20%/20% menggunakan `random_state=1`.

### Cabang belajar

```text
Evaluation
├── ROC AUC per fitur numerik
├── ROC AUC model
├── threshold analysis
│   ├── precision
│   ├── recall
│   └── F1
├── 5-fold cross-validation
└── tuning C berdasarkan mean AUC dan standard deviation
```

### Pertanyaan yang harus dijawab

- [ ] Q1. Di antara `lead_score`, `number_of_courses_viewed`, `interaction_count`, dan `annual_income`, fitur mana yang memiliki AUC tertinggi? Jika AUC di bawah 0.5, balik arah skornya seperti instruksi sumber.
- [ ] Q2. Berapa AUC validasi logistic regression setelah one-hot encoding?
- [ ] Q3. Pada threshold berapa kurva precision dan recall berpotongan?
- [ ] Q4. Pada threshold berapa F1 maksimal?
- [ ] Q5. Berapa standar deviasi AUC dari 5-fold cross-validation?
- [ ] Q6. Dari `C = [0.000001, 0.001, 1]`, nilai mana yang memberikan mean AUC terbaik pada 5-fold cross-validation?

Parameter model:

```python
LogisticRegression(solver="liblinear", C=1.0, max_iter=1000)
```

Parameter cross-validation:

```python
KFold(n_splits=5, shuffle=True, random_state=1)
```

### Bukti minimum

- Tabel AUC setiap fitur numerik yang diuji.
- ROC AUC model pada validation set.
- Grafik precision dan recall terhadap threshold.
- Grafik atau tabel F1 terhadap threshold.
- Skor AUC setiap fold, mean, dan standar deviasi.
- Tabel `C`, mean AUC, dan standar deviasi.

### Selesai jika

- [ ] Tidak memilih threshold berdasarkan test set.
- [ ] Perhitungan precision, recall, dan F1 menggunakan probabilitas model yang sama.
- [ ] Fold tidak tercampur antara training dan validation.

---

## Modul 6 — Decision Trees & Ensemble Learning

### Sumber resmi

- Dataset: [car_fuel_efficiency.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/car_fuel_efficiency.csv)
- Pertanyaan: [Homework Module 6 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/06-trees/homework.md)
- Tujuan resmi: memprediksi `fuel_efficiency_mpg` sebagai masalah regresi.

### Persiapan sesuai sumber

- Missing value diisi `0`.
- Split 60%/20%/20% dengan `random_state=1`.
- Gunakan `DictVectorizer(sparse=True)`.

### Cabang belajar

```text
Tree-based regression
├── decision tree
│   └── fitur root split
├── random forest
│   ├── baseline RMSE
│   ├── n_estimators
│   └── max_depth
├── interpretability
│   └── feature_importances_
└── boosting
    └── XGBoost: eta 0.3 vs 0.1
```

### Pertanyaan yang harus dijawab

- [ ] Q1. Pada decision tree regressor dengan `max_depth=1`, fitur mana yang digunakan untuk split?
- [ ] Q2. Berapa RMSE validasi random forest dengan `n_estimators=10` dan `random_state=1`?
- [ ] Q3. Setelah nilai `n_estimators` berapa RMSE berhenti membaik, ketika dicoba dari 10 sampai 200 dengan langkah 10?
- [ ] Q4. Dari `max_depth = [10, 15, 20, 25]`, mana yang menghasilkan mean RMSE terbaik ketika `n_estimators` diuji dari 10 sampai 200?
- [ ] Q5. Apa fitur terpenting menurut `feature_importances_` dari random forest dengan parameter resmi?
- [ ] Q6. Untuk XGBoost 100 round, mana yang menghasilkan RMSE validasi lebih baik: `eta=0.3` atau `eta=0.1`?

Parameter random forest untuk Q5:

```python
RandomForestRegressor(
    n_estimators=10,
    max_depth=20,
    random_state=1,
    n_jobs=-1,
)
```

### Bukti minimum

- Representasi atau atribut tree pertama untuk membuktikan root split.
- Tabel `n_estimators` terhadap RMSE.
- Tabel `max_depth`, mean RMSE, dan kombinasi eksperimen.
- Tabel feature importance.
- Log RMSE XGBoost untuk kedua nilai `eta`.

### Selesai jika

- [ ] Model dibandingkan pada split yang sama.
- [ ] Seed dan parameter mengikuti sumber.
- [ ] Kesimpulan XGBoost berasal dari validation RMSE, bukan training RMSE.

---

## Modul 8 — Neural Networks & Deep Learning

### Sumber resmi

- Dataset: [straight-curly data.zip](https://github.com/SVizor42/ML_Zoomcamp/releases/download/straight-curly-data/data.zip)
- Asal dataset menurut homework: [Hair Type Dataset di Kaggle](https://www.kaggle.com/datasets/kavyasreeb/hair-type-dataset), kemudian sedikit dibangun ulang untuk homework.
- Pertanyaan: [Homework Module 8 cohort 2025](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2025/08-deep-learning/homework.md)
- Tujuan resmi: klasifikasi tipe rambut menggunakan CNN kecil yang dilatih dari awal dengan PyTorch.

### Persiapan sesuai sumber

- Gunakan pembagian folder train dan test yang sudah tersedia.
- Input berukuran `(3, 200, 200)`.
- Gunakan seed `42` sesuai blok reproducibility pada sumber.
- Gunakan normalisasi ImageNet yang ditetapkan sumber.
- `batch_size=20`; shuffle training `True`, test `False`.
- Optimizer: `torch.optim.SGD(model.parameters(), lr=0.002, momentum=0.8)`.

### Cabang belajar

```text
Binary image classification
├── data understanding
│   └── folder, kelas, jumlah gambar, dan split yang tersedia
├── CNN architecture
│   ├── Conv2d 32 filter, kernel 3x3
│   ├── ReLU
│   ├── MaxPool2d 2x2
│   ├── Flatten
│   ├── Linear 64 + ReLU
│   └── output 1 neuron
├── optimization
│   ├── loss function
│   └── SGD
├── baseline training: 10 epoch
├── augmentation
│   ├── rotation
│   ├── resized crop
│   └── horizontal flip
└── continued training: 10 epoch
```

### Pertanyaan yang harus dijawab

- [ ] Q1. Loss function apa yang sesuai dari pilihan pada sumber?
- [ ] Q2. Berapa jumlah total parameter model dengan arsitektur yang ditetapkan?
- [ ] Q3. Berapa median training accuracy selama 10 epoch baseline?
- [ ] Q4. Berapa standar deviasi training loss selama 10 epoch baseline?
- [ ] Q5. Setelah menambahkan augmentation dan melanjutkan model yang sama selama 10 epoch, berapa mean test loss?
- [ ] Q6. Berapa rata-rata test accuracy untuk lima epoch terakhir dari training dengan augmentation?

### Bukti minimum

- Jumlah gambar tiap kelas dan split sebagai pemeriksaan struktur, bukan pertanyaan baru.
- Ringkasan model dan total parameter.
- Tabel history baseline: epoch, train loss, train accuracy, test loss, test accuracy.
- Konfigurasi augmentation.
- Tabel history lanjutan tanpa membuat ulang model.
- Perhitungan median, standar deviasi, dan rata-rata yang diminta.

### Selesai jika

- [ ] Arsitektur, ukuran input, optimizer, dan seed sesuai sumber.
- [ ] Model tidak dibuat ulang sebelum tahap augmentation.
- [ ] Test set digunakan sebagai validation sesuai instruksi homework ini.

---

# Hubungan antar-modul

## Jalur data tabular

```text
car_fuel_efficiency.csv
├── Modul 1: memahami data dan operasi dasar
├── Modul 2: linear regression dan RMSE
└── Modul 6: decision tree, random forest, dan XGBoost

course_lead_scoring.csv
├── Modul 3: logistic regression dan feature importance
└── Modul 4: AUC, threshold, F1, dan cross-validation
```

Keuntungan jalur ini adalah satu dataset digunakan untuk membandingkan perkembangan kompetensi, tanpa mengganti problem statement dari sumber.

## Jalur data gambar

```text
straight-curly data
└── Modul 8
    ├── bangun CNN baseline
    ├── ukur history training
    ├── tambahkan augmentation
    └── ukur perubahan hasil sesuai pertanyaan resmi
```

---

# Dataset alternatif yang memiliki question source resmi

Gunakan bagian ini hanya jika ingin mengulang modul dengan homework cohort lain. Jangan menggabungkan pertanyaan dari dua cohort pada satu eksperimen tanpa memisahkan notebook.

| Dataset di `main.txt` | Modul/source resmi yang ditemukan | Status penggunaan |
|---|---|---|
| `AB_NYC_2019.csv` | [Regression 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/02-regression/homework.md), [Classification 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/03-classification/homework.md), [Trees 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/06-trees/homework.md) | Alternatif resmi untuk regresi, klasifikasi, dan tree models |
| `housing.csv` / California Housing | [Regression 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/02-regression/homework.md), [Classification 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/03-classification/homework.md), [Trees 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/06-trees/homework.md) | Alternatif resmi untuk modul 2, 3, dan 6 |
| `laptops.csv` | [Introduction 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/01-intro/homework.md), [Regression 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/02-regression/homework.md) | Alternatif resmi untuk modul 1 dan 2 |
| `AER_credit_card_data.csv` | [Evaluation 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/04-evaluation/homework.md) | Alternatif resmi untuk modul 4 |
| UCI Bank Marketing | [Classification 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/03-classification/homework.md), [Evaluation 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/04-evaluation/homework.md) | Alternatif resmi untuk modul 3 dan 4 |
| Students Performance in 2024 JAMB | [Trees 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/06-trees/homework.md) | Alternatif resmi untuk modul 6 |
| Dogs vs Cats | [Deep Learning 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/08-deep-learning/homework.md) | Alternatif resmi untuk modul 8 |
| Dino or Dragon | [Deep Learning 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/08-deep-learning/homework.md) | Alternatif resmi untuk modul 8 |
| Bee or Wasp | [Deep Learning 2023](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2023/08-deep-learning/homework.md) | Alternatif resmi untuk modul 8 |

## Dataset yang bukan bagian jalur utama dokumen ini

| Dataset | Alasan tidak diberi pertanyaan baru |
|---|---|
| Car price `data.csv` | Digunakan sebagai guided case study pada materi regresi, bukan dipasangkan ke pertanyaan homework jalur utama 2025. Gunakan [modul regresi resmi](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/02-regression) jika ingin mengikuti kasus tersebut. |
| `CreditScoring.csv` | Digunakan sebagai guided case study pada materi decision trees. Gunakan [modul trees resmi](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/06-trees) tanpa menambahkan problem statement baru. |
| Kaggle Bank Credit Scoring | Ditemukan sebagai sumber homework deployment 2023, bukan question source untuk modul 1, 2, 3, 4, 6, atau 8 pada `goals.txt`. |

---

# Peta rinci untuk seluruh dataset dalam `main.txt`

Bagian ini membuat semua dataset yang sudah dikumpulkan tetap dapat dipakai. Pilih satu kartu dataset, buka question source yang dicantumkan, lalu kerjakan pertanyaan dalam urutan aslinya. Pertanyaan di bawah merupakan terjemahan/pemadatan dari source tersebut, bukan problem statement baru.

## 1. Car Price — `data.csv`

### Status sumber

- Dataset: [car price data.csv](https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-02-car-price/data.csv)
- Source: [Module 2 — Machine Learning for Regression](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/02-regression)
- Bentuk sumber: guided case study, bukan numbered homework untuk dataset ini.
- Masalah resmi: membantu pengguna memprediksi harga mobil.

### Peta tugas yang benar-benar ada di source

```text
Car price prediction
├── siapkan data
├── lakukan EDA
├── gunakan linear regression untuk memprediksi harga
├── pahami internal linear regression
├── evaluasi menggunakan RMSE
├── lakukan feature engineering
├── lakukan regularization
└── gunakan model final
```

Checklist praktik:

- [ ] Bersihkan nama kolom dan nilai kategorikal sesuai materi.
- [ ] Analisis distribusi harga dan long tail pada EDA.
- [ ] Buat train/validation/test framework.
- [ ] Bangun baseline linear regression.
- [ ] Hitung RMSE validation.
- [ ] Tambahkan umur mobil dan fitur kategorikal sesuai urutan materi.
- [ ] Terapkan regularization dan pilih parameter melalui validation.
- [ ] Latih model final dan gunakan untuk memprediksi satu mobil contoh dari materi.

> Batasan: karena source ini berupa walkthrough, jangan menambahkan pertanyaan bisnis di luar “memprediksi harga mobil”.

## 2. New York City Airbnb — `AB_NYC_2019.csv`

### Status sumber

- Dataset: [AB_NYC_2019.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AB_NYC_2019.csv)
- Question sources: [Regression 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/02-regression/homework.md), [Classification 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/03-classification/homework.md), dan [Trees 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/06-trees/homework.md).

### Track A — Regression 2021

- [ ] Apakah variabel `price` memiliki long tail?
- [ ] Fitur mana yang mempunyai missing value?
- [ ] Berapa median `minimum_nights`?
- [ ] Untuk missing value, mana yang memberi RMSE lebih baik: imputasi `0` atau mean training?
- [ ] Nilai regularization `r` mana yang memberikan RMSE validation terbaik?
- [ ] Berapa standar deviasi RMSE ketika seed split diubah dari `0` sampai `9`?
- [ ] Dengan seed dan `r` yang ditetapkan source, berapa RMSE test final?

### Track B — Classification 2021

Source mengubah `price` menjadi target `above_average`, bernilai `1` jika `price >= 152`.

- [ ] Apa modus `neighbourhood_group`?
- [ ] Pasangan fitur numerik mana yang memiliki korelasi terbesar?
- [ ] Antara `neighbourhood_group` dan `room_type`, mana yang memiliki mutual information terbesar terhadap `above_average`?
- [ ] Berapa accuracy validation logistic regression dengan one-hot encoding?
- [ ] Di antara fitur yang ditawarkan source, mana yang memiliki perubahan accuracy terkecil pada feature elimination?
- [ ] Nilai `alpha` Ridge mana yang memberikan RMSE validation terbaik untuk target harga asli yang ditransformasi log?

### Track C — Trees 2021

- [ ] Pada decision tree `max_depth=1`, fitur apa yang dipakai untuk split?
- [ ] Berapa RMSE validation random forest baseline?
- [ ] Setelah nilai `n_estimators` berapa RMSE berhenti membaik?
- [ ] Nilai `max_depth` mana yang terbaik berdasarkan mean RMSE?
- [ ] Fitur mana yang paling penting menurut random forest yang ditetapkan source?
- [ ] Nilai `eta` XGBoost mana yang menghasilkan RMSE validation terbaik?

## 3. Credit Scoring — `CreditScoring.csv`

### Status sumber

- Dataset: [CreditScoring.csv](https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-06-trees/CreditScoring.csv)
- Source: [Module 6 — Decision Trees and Ensemble Learning](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/06-trees)
- Bentuk sumber: guided case study.
- Masalah resmi: menggunakan riwayat kredit untuk memprediksi apakah klien berpotensi menjadi `defaulter`, sebagai input keputusan pinjaman bank.

### Pertanyaan pembuka yang tertulis di source

- [ ] Apa itu decision tree?
- [ ] Bagaimana decision tree berbeda dari ensemble algorithm?
- [ ] Bagaimana mengimplementasikan dan melakukan tuning model-model tersebut untuk binary classification?

### Peta praktik source

- [ ] Bersihkan dan siapkan data credit scoring.
- [ ] Bangun decision tree classifier.
- [ ] Pelajari mekanisme pemilihan split.
- [ ] Tune parameter decision tree.
- [ ] Bangun random forest.
- [ ] Bangun gradient boosting dengan XGBoost.
- [ ] Tune parameter XGBoost.
- [ ] Bandingkan model dan pilih model final sesuai evaluasi source.

> Batasan: keputusan pinjaman di sini adalah konteks dari source. Jangan menambah tujuan seperti menentukan limit, bunga, atau profil risiko baru.

## 4. California Housing — Kaggle URL dan `housing.csv`

Kedua URL ini menunjuk keluarga dataset yang sama untuk homework Zoomcamp:

- [Kaggle California Housing Prices](https://www.kaggle.com/datasets/camnugent/california-housing-prices)
- [housing.csv yang dapat diunduh langsung](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/housing.csv)

Question sources: [Introduction 2023](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2023/01-intro/homework.md), [Regression 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/02-regression/homework.md), [Classification 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/03-classification/homework.md), dan [Trees 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/06-trees/homework.md).

### Track A — Introduction 2023

- [ ] Berapa jumlah kolom dataset?
- [ ] Kolom mana yang memiliki missing value?
- [ ] Berapa nilai unik pada `ocean_proximity`?
- [ ] Berapa rata-rata `median_house_value` untuk rumah dekat teluk?
- [ ] Apakah median `total_bedrooms` berubah setelah missing value diisi dengan mean?
- [ ] Kerjakan operasi matriks NumPy pada subset `ISLAND` yang ditetapkan homework dan hitung jumlah bobotnya.

### Track B — Regression 2022

Target resmi: `median_house_value`.

- [ ] Apakah target memiliki long tail?
- [ ] Fitur mana yang mempunyai missing value?
- [ ] Berapa median `population`?
- [ ] Mana yang memberi RMSE lebih baik: imputasi `0` atau mean training?
- [ ] Nilai `r` mana yang memberi RMSE validation terbaik?
- [ ] Berapa standar deviasi RMSE untuk seed `0` sampai `9`?
- [ ] Berapa RMSE test final dengan konfigurasi homework?

### Track C — Classification 2022

Source membuat `above_average = 1` ketika `median_house_value` di atas mean.

- [ ] Apa modus `ocean_proximity`?
- [ ] Pasangan fitur mana yang memiliki korelasi terbesar?
- [ ] Berapa mutual information `ocean_proximity` terhadap `above_average`?
- [ ] Berapa accuracy validation logistic regression?
- [ ] Fitur mana yang paling kecil pengaruhnya berdasarkan feature elimination?
- [ ] Nilai `alpha` Ridge mana yang menghasilkan RMSE validation terbaik untuk target harga log?

### Track D — Trees 2022

- [ ] Pada tree dengan `max_depth=1`, fitur apa yang digunakan untuk split?
- [ ] Berapa RMSE validation random forest baseline?
- [ ] Setelah `n_estimators` berapa RMSE berhenti membaik?
- [ ] `max_depth` mana yang terbaik berdasarkan mean RMSE?
- [ ] Apa fitur terpenting menurut random forest source?
- [ ] Antara `eta=0.3` dan `eta=0.1`, mana yang memberi RMSE XGBoost terbaik?

## 5. Credit Card Data — `AER_credit_card_data.csv`

### Status sumber

- Dataset: [AER_credit_card_data.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/AER_credit_card_data.csv)
- Question source: [Evaluation 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/04-evaluation/homework.md)
- Target resmi: `card`, dengan `yes → 1` dan `no → 0`.

### Pertanyaan resmi

- [ ] Di antara `reports`, `dependents`, `active`, dan `share`, fitur numerik mana yang mempunyai AUC tertinggi?
- [ ] Berapa AUC validation logistic regression dengan fitur dan parameter yang ditetapkan source?
- [ ] Pada threshold berapa precision dan recall berpotongan?
- [ ] Pada threshold berapa F1 maksimal?
- [ ] Berapa standar deviasi AUC pada 5-fold cross-validation?
- [ ] Dari `C = [0.01, 0.1, 1, 10]`, mana yang menghasilkan mean AUC terbaik?

## 6. Bank Credit Scoring — Kaggle

### Status sumber

- Dataset: [Bank Credit Scoring](https://www.kaggle.com/datasets/kapturovalexander/bank-credit-scoring/data)
- Question source: [Deployment 2023](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2023/05-deployment/homework.md)
- Fokus source: memakai model credit yang sudah disediakan lalu menjadikannya web service; bukan latihan EDA atau training baru.

### Pertanyaan resmi

- [ ] Versi Pipenv apa yang terpasang?
- [ ] Apa hash pertama scikit-learn pada `Pipfile.lock` setelah memasang versi yang ditentukan?
- [ ] Berapa probabilitas kredit untuk client JSON pertama setelah model Pickle dimuat?
- [ ] Berapa probabilitas client JSON kedua ketika model disajikan sebagai web service?
- [ ] Berapa ukuran base Docker image yang ditentukan homework?
- [ ] Berapa probabilitas client yang diberikan setelah service dijalankan dalam container buatan sendiri?

> Batasan: jangan mengarang target EDA untuk dataset ini. Homework resminya fokus pada reproducibility, serving, dan containerization.

## 7. Laptops Price — `laptops.csv`

### Status sumber

- Dataset: [laptops.csv](https://raw.githubusercontent.com/alexeygrigorev/datasets/master/laptops.csv)
- Question sources: [Introduction 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/01-intro/homework.md) dan [Regression 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/02-regression/homework.md).

### Track A — Introduction 2024

- [ ] Versi Pandas apa yang terpasang?
- [ ] Berapa jumlah record?
- [ ] Berapa jumlah merek laptop?
- [ ] Berapa kolom yang memiliki missing value?
- [ ] Berapa maksimum `Final Price` untuk laptop Dell?
- [ ] Apakah median `Screen` berubah setelah missing value diisi modus?
- [ ] Untuk laptop Innjoo dan operasi matriks yang ditetapkan source, berapa jumlah elemen vektor `w`?

### Track B — Regression 2024

Target resmi: `final_price`; fitur resmi: `ram`, `storage`, dan `screen`.

- [ ] Apakah `final_price` memiliki long tail?
- [ ] Kolom mana yang memiliki missing value?
- [ ] Berapa median `ram`?
- [ ] Mana yang memberi RMSE lebih baik: imputasi `0` atau mean training?
- [ ] Nilai regularization `r` mana yang terbaik?
- [ ] Berapa standar deviasi RMSE untuk seed `0` sampai `9`?
- [ ] Berapa RMSE test final dengan konfigurasi source?

## 8. UCI Bank Marketing

### Status sumber

- Dataset: [UCI Bank Marketing ZIP](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip)
- Question sources: [Classification 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/03-classification/homework.md) dan [Evaluation 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/04-evaluation/homework.md).
- Target resmi: `y`, diubah dari `yes/no` menjadi `1/0`.

### Track A — Classification 2024

- [ ] Apa modus `education`?
- [ ] Dari pasangan yang ditentukan source, pasangan fitur numerik mana yang berkorelasi paling besar?
- [ ] Fitur kategorikal mana yang memiliki mutual information tertinggi terhadap `y`?
- [ ] Berapa accuracy validation logistic regression?
- [ ] Fitur mana yang paling kecil pengaruhnya berdasarkan feature elimination?
- [ ] Nilai `C` mana yang menghasilkan accuracy validation terbaik?

### Track B — Evaluation 2024

- [ ] Di antara `balance`, `day`, `duration`, dan `previous`, fitur mana yang memiliki AUC terbesar?
- [ ] Berapa AUC validation model logistic regression?
- [ ] Pada threshold berapa precision dan recall berpotongan?
- [ ] Pada threshold berapa F1 maksimal?
- [ ] Berapa standar deviasi AUC 5-fold cross-validation?
- [ ] Nilai `C` mana yang menghasilkan mean AUC terbaik?

## 9. Students Performance in 2024 JAMB

### Status sumber

- Dataset listing: [Kaggle Students Performance in 2024 JAMB](https://www.kaggle.com/datasets/idowuadamo/students-performance-in-2024-jamb)
- Download yang dipakai homework: [jamb_exam_results.csv](https://github.com/alexeygrigorev/datasets/raw/refs/heads/master/jamb_exam_results.csv)
- Question source: [Trees 2024](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2024/06-trees/homework.md)
- Target resmi: `jamb_score`; masalah resminya adalah regresi untuk memprediksi performa siswa pada standardized test.

### Pertanyaan resmi

- [ ] Pada decision tree `max_depth=1`, fitur apa yang digunakan untuk split?
- [ ] Berapa RMSE validation random forest baseline?
- [ ] Setelah `n_estimators` berapa RMSE berhenti membaik?
- [ ] Nilai `max_depth` mana yang terbaik berdasarkan mean RMSE?
- [ ] Fitur mana yang paling penting menurut random forest source?
- [ ] Antara `eta=0.3` dan `eta=0.1`, mana yang menghasilkan RMSE XGBoost terbaik?

## 10. Car Fuel Efficiency — `car_fuel_efficiency.csv`

Dataset ini sudah dipakai pada jalur utama:

- [ ] [Modul 1](#modul-1--introduction-to-machine-learning)
- [ ] [Modul 2](#modul-2--machine-learning-for-regression)
- [ ] [Modul 6](#modul-6--decision-trees--ensemble-learning)

Tidak perlu membuat problem statement baru. Tujuan resmi regresi adalah memprediksi `fuel_efficiency_mpg`.

## 11. Course Lead Scoring — `course_lead_scoring.csv`

Dataset ini sudah dipakai pada jalur utama:

- [ ] [Modul 3](#modul-3--machine-learning-for-classification)
- [ ] [Modul 4](#modul-4--evaluation-metrics-for-classification)

Target resminya `converted`: apakah client mendaftar ke platform atau tidak.

## 12. Dogs vs Cats — `train.zip`

### Status sumber

- Dataset: [Dogs & Cats train.zip](https://github.com/alexeygrigorev/large-datasets/releases/download/dogs-cats/train.zip)
- Question source: [Deep Learning 2021](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2021/08-deep-learning/homework.md)
- Masalah resmi: binary classification untuk menentukan apakah gambar berisi anjing atau kucing.

### Pertanyaan resmi

- [ ] Loss function apa yang paling sesuai untuk binary classification ini?
- [ ] Berapa total parameter CNN yang ditentukan source?
- [ ] Berapa median training accuracy baseline?
- [ ] Berapa standar deviasi training loss baseline?
- [ ] Setelah augmentation dan continued training, berapa mean validation loss?
- [ ] Berapa rata-rata validation accuracy pada lima epoch terakhir?

Ikuti pembagian source: 10.000 gambar per kelas untuk train dan 2.500 per kelas untuk validation.

## 13. Dino or Dragon — `dino-dragon.zip`

### Status sumber

- Dataset: [dino-dragon.zip](https://github.com/alexeygrigorev/dino-or-dragon/releases/download/data/dino-dragon.zip)
- Question source: [Deep Learning 2022](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2022/08-deep-learning/homework.md)
- Masalah resmi: binary image classification untuk dino atau dragon.

### Pertanyaan resmi

- [ ] Loss function apa yang sesuai?
- [ ] Berapa total parameter CNN source?
- [ ] Berapa median training accuracy selama baseline training?
- [ ] Berapa standar deviasi training loss?
- [ ] Setelah augmentation dan continued training, berapa mean test loss?
- [ ] Berapa rata-rata test accuracy pada lima epoch terakhir?

## 14. Bee or Wasp — `data.zip`

### Status sumber

- Dataset: [bee-wasp data.zip](https://github.com/SVizor42/ML_Zoomcamp/releases/download/bee-wasp-data/data.zip)
- Question source: [Deep Learning 2023](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2023/08-deep-learning/homework.md)
- Masalah resmi: binary image classification untuk bee atau wasp.

### Pertanyaan resmi

- [ ] Loss function apa yang sesuai?
- [ ] Berapa jumlah parameter pada convolutional layer?
- [ ] Berapa median training accuracy baseline?
- [ ] Berapa standar deviasi training loss baseline?
- [ ] Setelah augmentation dan continued training, berapa mean test loss?
- [ ] Berapa rata-rata test accuracy pada lima epoch terakhir?

## 15. Straight or Curly Hair — `data.zip`

Dataset ini sudah dipetakan lengkap pada [Modul 8 jalur utama](#modul-8--neural-networks--deep-learning). Gunakan problem resmi klasifikasi tipe rambut dan enam pertanyaan homework yang tercantum di sana.

## Cara memilih dataset tanpa mengubah pertanyaan

```text
Ingin belajar dasar Pandas/NumPy?
├── car_fuel_efficiency (2025)
├── laptops (2024)
└── housing (2023)

Ingin belajar regression?
├── car fuel efficiency (2025)
├── laptops price (2024)
├── California housing (2022)
└── NYC Airbnb price (2021)

Ingin belajar classification?
├── course lead scoring (2025)
├── UCI bank marketing (2024)
├── California housing above-average (2022)
└── NYC Airbnb above-average (2021)

Ingin belajar evaluation metrics?
├── course lead scoring (2025)
├── UCI bank marketing (2024)
└── AER credit card (2022)

Ingin belajar tree/ensemble?
├── car fuel efficiency (2025)
├── JAMB student performance (2024)
├── California housing (2022)
├── NYC Airbnb (2021)
└── CreditScoring guided case study

Ingin belajar deep learning?
├── straight/curly hair (2025)
├── bee/wasp (2023)
├── dino/dragon (2022)
└── dogs/cats (2021)

Ingin belajar deployment model yang sudah disediakan?
└── bank credit scoring (2023)
```

---

# Struktur folder kerja yang disarankan

Struktur ini hanya mengorganisasi pekerjaan; tidak menambah pertanyaan.

```text
dataset-others/
├── learning-mindmap.md
├── main.txt
├── goals.txt
├── dataset_mapping.md
├── module-01-intro/
│   └── homework.ipynb
├── module-02-regression/
│   └── homework.ipynb
├── module-03-classification/
│   └── homework.ipynb
├── module-04-evaluation/
│   └── homework.ipynb
├── module-06-trees/
│   └── homework.ipynb
└── module-08-deep-learning/
    └── homework.ipynb
```

## Checklist progres keseluruhan

- [ ] Modul 1 selesai dan seluruh jawaban memiliki bukti.
- [ ] Modul 2 selesai dan test set hanya dipakai pada evaluasi final.
- [ ] Modul 3 selesai dan encoding tidak mengalami leakage.
- [ ] Modul 4 selesai dan threshold dipilih dari validation data.
- [ ] Modul 6 selesai dan seluruh model memakai split yang konsisten.
- [ ] Modul 8 selesai dan history baseline serta augmentation dipisahkan.
- [ ] Semua notebook mencantumkan URL dataset dan question source.
- [ ] Tidak ada pertanyaan atau problem statement yang ditambahkan di luar sumber.

## Catatan hasil belajar

Isi setelah menyelesaikan setiap modul:

```markdown
### Modul ...

- Pertanyaan yang sudah terjawab:
- Konsep yang sudah saya pahami:
- Bukti/output paling penting:
- Kesalahan yang saya perbaiki:
- Bagian sumber yang perlu saya pelajari ulang:
```
