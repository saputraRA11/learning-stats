# Expanded Machine Learning Learning Roadmap

> Daftar keluarga model, prioritas belajar, dan coverage dataset tersedia di [common-models-and-dataset-coverage.md](common-models-and-dataset-coverage.md).

## Tujuan

Roadmap ini memperluas ML Zoomcamp menjadi jalur untuk memahami:

- cara kerja keluarga-keluarga model;
- asumsi dan bias masing-masing model;
- pengaruh bentuk data terhadap hasil model;
- evaluasi dan perbandingan model secara adil;
- leakage, overfitting, imbalance, calibration, dan error analysis;
- pemilihan model berdasarkan kebutuhan, bukan popularitas;
- praktik reproducible dari notebook sampai model final.

Roadmap ini **tidak mengganti pertanyaan atau target resmi dataset**. Problem dan target tetap mengikuti [learning-mindmap.md](learning-mindmap.md). Model tambahan digunakan sebagai eksperimen pembanding terhadap target yang sama.

---

# Kesimpulan audit

## Jawaban singkat

Koleksi awal dari Zoomcamp:

- **cukup** untuk fondasi supervised learning tabular, regresi, binary classification, tree ensemble, evaluasi, dan binary image classification;
- **belum cukup sendirian** untuk menguasai machine learning secara luas karena belum mewakili multiclass tabular secara kuat, text, multilabel, clustering tanpa label, anomaly detection, time series, grouped data, dan distribution shift;
- kekosongan tersebut sekarang ditutup oleh dataset tambahan pada `dataset_mapping.md` Module 9–17.

```text
Dataset awal + perluasan mapping
├── kuat
│   ├── tabular regression
│   ├── binary classification
│   ├── mixed numerical/categorical features
│   ├── missing values
│   ├── class imbalance
│   ├── linear vs tree-based models
│   └── binary image classification
└── ditutup oleh expanded dataset mapping
    ├── multiclass tabular skala besar → Forest Covertypes
    ├── sparse text → 20 Newsgroups
    ├── multilabel → RCV1
    ├── time-aware validation → Bike Sharing
    ├── forecasting → Bike Sharing
    ├── clustering tanpa target → Online Retail
    ├── anomaly detection → KDDCup99 SA/SF
    ├── ranking/recommendation → MovieLens 100K
    ├── grouped/subject-based split → UCI HAR
    └── production drift → Electricity/ELEC2
```

---

# Audit dataset yang tersedia

Audit CSV dilakukan langsung terhadap URL yang sudah ada di `main.txt`. Angka dapat digunakan untuk memilih model dan strategi validasi, bukan sebagai jawaban homework.

| Dataset | Ukuran hasil audit | Target/source task | Karakter penting | Cocok untuk |
|---|---:|---|---|---|
| Car Price | 11.914 × 16 | `MSRP`, regresi | Numerik+kategorikal, high-cardinality, missing, long-tail | Linear model, regularization, categorical encoding, tree boosting |
| NYC Airbnb | 48.895 × 16 | `price` atau `above_average` sesuai homework | Missing besar pada review, lokasi, kategori, price tail | Regresi, klasifikasi, leakage/feature-selection practice |
| CreditScoring | 4.455 × 14 | `Status`, klasifikasi | Kode kategori numerik; satu status `0` perlu dibersihkan sesuai source | Tree, random forest, boosting, interpretability |
| AER Credit Card | 1.319 × 12 | `card`, binary | 1.023 `yes`, 296 `no`; tidak ada missing | Metrics, threshold, imbalance, calibration |
| California Housing | 20.640 × 10 | `median_house_value`, regresi | 207 missing `total_bedrooms`, fitur spasial, target capped | Linear/nonlinear model, residual, spatial split awareness |
| Laptops | 2.160 × 12 | `Final Price`, regresi | Kategori produk, missing besar pada GPU, 4 missing Screen | Encoding, imputation, small-data validation |
| Car Fuel Efficiency | 9.704 × 11 | `fuel_efficiency_mpg`, regresi | Empat kolom missing, numerik+kategori | Linear, KNN, SVR, ensemble comparison |
| Course Lead Scoring | 1.462 × 9 | `converted`, binary | 905 positif, 557 negatif; beberapa kolom missing | Logistic, SVM, tree ensembles, calibration |
| UCI Bank Marketing | 45.211 × 17 | `y`, binary | 5.289 `yes`, 39.922 `no`; imbalance nyata | Imbalance, threshold, PR-AUC, cost-sensitive learning |
| JAMB Student Performance | 5.000 × 17 | `JAMB_Score`, regresi | Numerik+kategori, 891 missing parent education | Tree ensembles, boosting, subgroup error analysis |
| Dogs/Cats | 25.000 gambar menurut source | binary image class | Dua kelas dan split harus dibuat | CNN baseline, augmentation |
| Dino/Dragon | sekitar 3.800 gambar menurut source | binary image class | Folder train/test tersedia | CNN baseline, augmentation |
| Bee/Wasp | sekitar 4.600 gambar menurut source | binary image class | Dataset dibangun ulang dari source Kaggle | CNN baseline, robustness |
| Straight/Curly | sekitar 1.000 gambar menurut source | binary image class | Dataset kecil | Small-data CNN, overfitting, augmentation |

## Apa yang bisa dipelajari dengan baik dari koleksi ini?

- Perbedaan model linear dan nonlinear.
- Efek scaling terhadap KNN, SVM, regularized linear models, dan neural network.
- Efek missing-value strategy.
- Efek one-hot encoding terhadap dimensi data.
- Perbedaan accuracy, ROC-AUC, PR-AUC, precision, recall, dan F1.
- Efek class imbalance dan threshold.
- Bias-variance melalui depth, regularization, dan ensemble size.
- Feature importance dan permutation importance.
- Overfitting pada dataset tabular kecil dan image dataset kecil.

## Apa yang tidak boleh disimpulkan dari koleksi ini?

- Bahwa random split selalu tepat.
- Bahwa model terbaik pada CSV kecil otomatis terbaik di production.
- Bahwa accuracy cukup untuk semua klasifikasi.
- Bahwa feature importance berarti hubungan kausal.
- Bahwa semua dataset mempunyai distribusi yang stabil sepanjang waktu.
- Bahwa performa pada satu dataset membuktikan satu model selalu lebih unggul.

---

# Mindmap kompetensi yang diperluas

```text
MEMAHAMI MACHINE LEARNING
│
├── A. Fondasi data dan eksperimen
│   ├── tipe target dan unit observasi
│   ├── data generating process
│   ├── sampling dan representativeness
│   ├── train/validation/test
│   ├── grouped dan temporal split
│   ├── leakage prevention
│   ├── baseline
│   └── metric sesuai tujuan source
│
├── B. Supervised regression
│   ├── DummyRegressor
│   ├── linear regression
│   ├── Ridge, Lasso, Elastic Net
│   ├── polynomial/spline features
│   ├── KNN regressor
│   ├── SVR
│   ├── decision tree
│   ├── random forest dan Extra Trees
│   ├── gradient boosting
│   ├── XGBoost/LightGBM/CatBoost
│   └── MLP regressor
│
├── C. Supervised classification
│   ├── DummyClassifier
│   ├── logistic regression
│   ├── Naive Bayes
│   ├── KNN classifier
│   ├── linear SVM dan kernel SVM
│   ├── decision tree
│   ├── random forest dan Extra Trees
│   ├── gradient boosting
│   ├── XGBoost/LightGBM/CatBoost
│   ├── MLP classifier
│   └── probability calibration
│
├── D. Unsupervised learning
│   ├── PCA
│   ├── K-Means
│   ├── hierarchical clustering
│   ├── DBSCAN
│   ├── Gaussian mixture
│   └── cluster validation dan profiling
│
├── E. Anomaly detection
│   ├── statistical baseline
│   ├── Isolation Forest
│   ├── Local Outlier Factor
│   └── One-Class SVM
│
├── F. Data modalities
│   ├── tabular
│   ├── image: CNN dan transfer learning
│   ├── text: TF-IDF, NB, linear SVM, transformer
│   ├── time series: baseline, lag, ARIMA/ETS, boosting
│   └── transactional/grouped data
│
└── G. Best practice
    ├── Pipeline dan ColumnTransformer
    ├── cross-validation yang tepat
    ├── hyperparameter search
    ├── learning curve
    ├── error analysis per slice
    ├── interpretability
    ├── calibration
    ├── uncertainty
    ├── reproducibility
    └── monitoring dan drift
```

---

# Prioritas model

Tidak semua model perlu dipelajari dengan kedalaman sama. Urutan berikut lebih efisien daripada mencoba semua estimator sekaligus.

## Tier 1 — wajib dipahami mekanismenya

Pelajari rumus atau algoritma inti dan buat versi sederhana dari awal sebelum memakai library:

1. Linear regression.
2. Logistic regression.
3. K-nearest neighbors.
4. Decision tree split sederhana.
5. Gradient descent.
6. Regularization L1 dan L2.
7. K-Means.
8. PCA melalui covariance/SVD pada data kecil.

Tujuan Tier 1 adalah memahami apa yang sebenarnya dioptimalkan model.

## Tier 2 — wajib dikuasai secara praktis

Gunakan implementasi library dan fokus pada diagnosis serta tuning:

- Ridge, Lasso, Elastic Net.
- Linear SVM dan kernel SVM.
- Random Forest dan Extra Trees.
- Gradient Boosting dan HistGradientBoosting.
- XGBoost; setelah paham, coba LightGBM atau CatBoost bila dependency tersedia.
- Naive Bayes untuk sparse text.
- Isolation Forest.
- CNN dan transfer learning untuk gambar.

## Tier 3 — dipelajari ketika tipe data membutuhkannya

- DBSCAN dan Gaussian Mixture untuk struktur cluster tertentu.
- ARIMA/SARIMA dan exponential smoothing untuk time series.
- Transformer untuk text.
- Recommender systems dan matrix factorization.
- Ranking, survival analysis, causal inference, dan graph ML.

Model Tier 3 tidak perlu dipaksakan pada dataset tabular yang tidak mempunyai struktur sesuai.

---

# Cara mempelajari satu model

Gunakan kartu yang sama untuk setiap model agar pembelajaran tidak berhenti pada `.fit()`.

```markdown
## Model: ...

### 1. Mekanisme
- Apa bentuk input dan output model?
- Fungsi objektif apa yang diminimalkan?
- Bagaimana parameter dipelajari?

### 2. Asumsi dan inductive bias
- Hubungan seperti apa yang mudah dipelajari model?
- Scaling/encoding apa yang diperlukan?
- Bagaimana model menangani nonlinearitas, missing, dan kategori?

### 3. Kompleksitas
- Parameter utama apa yang mengontrol kapasitas?
- Bagaimana biaya training dan inference berubah terhadap jumlah baris/fitur?

### 4. Eksperimen pada target resmi
- Dataset dan target source:
- Split strategy:
- Pipeline preprocessing:
- Hyperparameter yang diuji:
- Metric validation:

### 5. Diagnosis
- Train score:
- Validation score:
- Learning curve:
- Error per slice:
- Residual/confusion matrix:

### 6. Interpretasi
- Coefficient/feature importance/permutation importance:
- Apakah interpretasi stabil antarfold?

### 7. Kesimpulan terbatas
- Kapan model ini bekerja baik pada data ini?
- Kapan model ini gagal pada data ini?
- Bukti output yang mendukung:
```

Pertanyaan pada bagian mekanisme adalah pertanyaan belajar tentang algoritma, bukan problem baru untuk dataset. Target analisis tetap mengikuti source.

---

# Protokol eksperimen best practice

## 1. Kunci target dan unit observasi

Sebelum membaca korelasi atau melatih model, catat:

- satu baris mewakili apa;
- target resmi apa;
- kapan feature diketahui;
- kapan target diketahui;
- apakah satu orang/objek dapat muncul beberapa kali.

Jika informasi ini tidak tersedia dari source, tulis “tidak dijelaskan source”; jangan mengarang.

## 2. Pisahkan test set lebih awal

- Test set tidak digunakan untuk memilih feature, model, threshold, atau hyperparameter.
- EDA untuk pengembangan model berfokus pada training data.
- Validation atau cross-validation digunakan untuk keputusan modeling.
- Test dibuka sekali untuk estimasi final.

## 3. Selalu mulai dari baseline

- Regression: mean/median predictor.
- Classification: majority class dan/atau stratified random baseline.
- Time series: naive last value dan seasonal naive.
- Image/text: majority class sebelum model kompleks.

Model kompleks harus mengalahkan baseline dengan selisih yang bermakna.

## 4. Gunakan pipeline

Semua transformasi yang mempelajari statistik data harus berada dalam pipeline:

- imputasi;
- scaling;
- one-hot encoding;
- text vectorization;
- feature selection;
- dimensionality reduction.

Tujuannya mencegah leakage antarfold dan menyamakan preprocessing saat inference.

## 5. Bandingkan model secara adil

Untuk satu dataset:

- gunakan split/fold yang sama;
- gunakan feature set yang sama kecuali eksperimen memang menguji feature set;
- gunakan metric yang sama;
- catat waktu training dan inference;
- pisahkan tuning budget dari hasil akhir.

## 6. Pilih metric berdasarkan karakter target

| Kondisi | Metric utama yang masuk akal |
|---|---|
| Regression umum | MAE dan RMSE |
| Target long-tail | MAE, RMSLE, residual per quantile |
| Binary relatif seimbang | ROC-AUC, log loss, F1 sesuai kebutuhan |
| Binary imbalanced | PR-AUC, precision/recall, confusion matrix pada threshold |
| Probabilitas digunakan untuk keputusan | Log loss, Brier score, calibration curve |
| Multiclass | Macro-F1, weighted-F1, log loss, per-class recall |
| Forecasting | MAE/RMSE per horizon, rolling backtest |

## 7. Error analysis wajib

Setelah model pertama:

- analisis residual atau kesalahan klasifikasi;
- bandingkan error menurut kategori penting yang sudah ada di data;
- periksa error pada missing vs non-missing;
- periksa error pada nilai target rendah, sedang, dan tinggi;
- periksa probabilitas terlalu percaya diri;
- cari duplikasi atau kelompok yang menyeberang split.

Hasil error analysis boleh menjadi catatan diagnostik. Jangan mengubahnya menjadi problem statement baru tanpa source/domain authority.

## 8. Interpretasi tidak sama dengan kausalitas

- Coefficient menjelaskan hubungan model setelah preprocessing, bukan dampak kausal.
- Tree impurity importance dapat bias terhadap fitur ber-cardinality tinggi.
- Gunakan permutation importance pada validation set sebagai pembanding.
- Periksa stabilitas importance antar-fold.

## 9. Reproducibility

Catat:

- versi Python dan dependency;
- random seed;
- URL serta checksum/snapshot data;
- daftar feature;
- split strategy;
- parameter model;
- metric dan threshold;
- hardware untuk deep learning.

---

# Pemetaan model ke dataset yang sudah tersedia

## Regression track

Gunakan target resmi dari homework masing-masing.

| Tahap | Dataset | Model pembanding |
|---|---|---|
| R1 | Car Fuel Efficiency | Dummy, Linear, Ridge, Lasso, Elastic Net |
| R2 | Car Fuel Efficiency | KNN Regressor dan SVR; fokus scaling |
| R3 | Laptops | Linear/Ridge vs CatBoost atau one-hot + boosting; fokus kategori dan small data |
| R4 | Car Price | Linear/Ridge vs Random Forest/Extra Trees/boosting; fokus long-tail dan high-cardinality |
| R5 | California Housing | Linear vs tree ensembles; fokus nonlinearitas, capped target, dan residual spasial |
| R6 | JAMB | Random Forest, Extra Trees, gradient boosting; fokus subgroup error |

## Classification track

| Tahap | Dataset | Model pembanding |
|---|---|---|
| C1 | Course Lead Scoring | Dummy, Logistic, KNN, linear SVM |
| C2 | AER Credit Card | Logistic, tree, random forest; fokus calibration dan threshold |
| C3 | Bank Marketing | Class-weighted Logistic, Random Forest, boosting; fokus PR-AUC dan imbalance |
| C4 | CreditScoring | Tree, Random Forest, Extra Trees, XGBoost; fokus interpretability |
| C5 | Airbnb `above_average` | Logistic vs tree ensembles; fokus derived target sesuai homework |

## Image track

| Tahap | Dataset | Fokus |
|---|---|---|
| I1 | Straight/Curly | CNN kecil, overfitting, augmentation |
| I2 | Bee/Wasp atau Dino/Dragon | Replikasi CNN pada dataset berbeda |
| I3 | Dogs/Cats | Dataset lebih besar dan learning curves |
| I4 | Clothing dataset dari Module 8 | Multiclass CNN dan transfer learning |

---

# Dataset tambahan yang diperlukan

Dataset berikut mengisi kekosongan koleksi sekarang. Task tidak dibuat sendiri; gunakan target dan task yang ditetapkan dokumentasi sumber.

## 1. Multiclass tabular — Forest Covertypes

- Sumber: [scikit-learn real-world datasets](https://scikit-learn.org/stable/datasets/real_world.html#forest-covertypes).
- Task sumber: memprediksi dominant tree cover type.
- 581.012 sample, 54 feature, 7 kelas.
- Model: multinomial logistic, random forest, HistGradientBoosting, XGBoost/LightGBM.
- Fokus: macro-F1, per-class recall, confusion matrix, computational scaling.

## 2. Multiclass text — 20 Newsgroups

- Sumber: [scikit-learn 20 Newsgroups](https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset).
- Task sumber: klasifikasi post ke 20 topik.
- 18.846 dokumen dan official train/test split berbasis waktu posting.
- Model: TF-IDF + Multinomial Naive Bayes, logistic regression, linear SVM; transformer sebagai tahap lanjutan.
- Best practice source: hapus `headers`, `footers`, dan `quotes` untuk mengurangi shortcut/leakage metadata.

## 3. Binary short text — SMS Spam Collection

- Sumber: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection).
- Task sumber: klasifikasi SMS `ham` atau `spam`.
- 5.574 pesan berlabel.
- Model: TF-IDF + Naive Bayes, logistic regression, linear SVM.
- Fokus: sparse features, imbalance, precision/recall, false-positive inspection.

## 4. Temporal regression/forecasting — Bike Sharing

- Sumber: [UCI Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset).
- Task sumber: regresi jumlah rental sepeda menggunakan data waktu, cuaca, dan musim.
- 17.389 observasi hourly/daily.
- Model: seasonal naive, linear model dengan calendar features, tree boosting dengan lag features, lalu model forecasting klasik.
- Fokus: chronological split, rolling validation, lag leakage, error per forecast horizon.

## 5. Clustering dan transactional data — Online Retail

- Sumber: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail).
- Source menyebut classification dan clustering pada 541.909 transaksi sequential/time-series.
- Gunakan alur studi RFM/customer segmentation yang dirujuk oleh halaman dataset, bukan membuat target baru.
- Model: scaling + K-Means, hierarchical clustering pada sample, DBSCAN bila struktur mendukung.
- Fokus: unit analisis customer, aggregation, cluster stability, profiling, dan kegunaan cluster.

## 6. Multilabel — RCV1, opsional setelah text classification

- Sumber: [scikit-learn RCV1](https://scikit-learn.org/stable/datasets/real_world.html#rcv1-dataset).
- 804.414 dokumen, 47.236 sparse feature, dan 103 topic labels.
- Gunakan setelah menguasai 20 Newsgroups karena ukuran compressed dataset sekitar 656 MB.
- Fokus: one-vs-rest, micro/macro-F1, label imbalance, sparse computation.

---

# Urutan belajar yang disarankan

## Fase 1 — fondasi model dan eksperimen

Dataset: Car Fuel Efficiency, Lead Scoring, AER Credit Card.

- [ ] Dummy baseline.
- [ ] Linear dan logistic regression dari konsep ke library.
- [ ] L1/L2 regularization.
- [ ] KNN dan pentingnya scaling.
- [ ] Decision tree.
- [ ] Pipeline dan leakage-free preprocessing.
- [ ] Validation, cross-validation, dan test final.
- [ ] Residual/confusion matrix dan error analysis.

Kriteria selesai: dapat menjelaskan mengapa suatu model underfit/overfit berdasarkan bukti train-validation, bukan hanya menyebut skor.

## Fase 2 — model tabular yang sering digunakan

Dataset: Car Price, California Housing, Bank Marketing, CreditScoring, JAMB.

- [ ] Ridge/Lasso/Elastic Net.
- [ ] Linear SVM dan SVR.
- [ ] Random Forest dan Extra Trees.
- [ ] Gradient Boosting, HistGradientBoosting, dan XGBoost.
- [ ] CatBoost atau LightGBM sebagai perbandingan opsional.
- [ ] Imbalance, class weights, threshold, PR-AUC.
- [ ] Calibration.
- [ ] Permutation importance dan stability antar-fold.

Kriteria selesai: dapat memilih satu model final dengan mempertimbangkan metric, stability, interpretability, inference cost, dan data constraints.

## Fase 3 — unsupervised dan representasi

Dataset tambahan: Online Retail; gunakan PCA juga pada dataset numerik yang sesuai sebagai latihan transformasi, bukan target bisnis baru.

- [ ] PCA.
- [ ] K-Means.
- [ ] Hierarchical clustering.
- [ ] DBSCAN.
- [ ] Isolation Forest.
- [ ] Cluster stability dan profiling.

Kriteria selesai: tidak menilai cluster hanya dari plot; mampu menjelaskan unit analisis, scaling, stability, dan keterbatasan interpretasi.

## Fase 4 — data modalities

- Image: dataset Zoomcamp yang sudah ada dan Clothing multiclass.
- Text: SMS Spam lalu 20 Newsgroups.
- Time series: Bike Sharing.

Kriteria selesai: mampu menjelaskan mengapa split dan preprocessing berbeda antara tabular i.i.d., image, text, dan time series.

## Fase 5 — production reasoning

- [ ] Pisahkan training code dan inference code.
- [ ] Simpan pipeline lengkap, bukan model tanpa preprocessing.
- [ ] Buat input schema dan validation.
- [ ] Uji batch dan single prediction.
- [ ] Catat latency dan ukuran model.
- [ ] Definisikan data-quality checks.
- [ ] Rancang monitoring distribution, prediction, dan outcome.
- [ ] Tentukan retraining trigger berdasarkan bukti.

---

# Checklist penguasaan

Seseorang belum dianggap memahami model hanya karena bisa menjalankan library. Untuk setiap keluarga model, pastikan dapat menjawab:

- [ ] Apa objective function-nya?
- [ ] Apa parameter yang dipelajari dan hyperparameter yang dipilih?
- [ ] Apa inductive bias-nya?
- [ ] Apakah scaling diperlukan?
- [ ] Bagaimana kategori dan missing values diproses?
- [ ] Bagaimana kompleksitas berubah saat data membesar?
- [ ] Apa tanda underfitting dan overfitting?
- [ ] Metric apa yang relevan untuk target source?
- [ ] Bagaimana error tersebar antar-segmen?
- [ ] Apakah probabilitas terkalibrasi?
- [ ] Apakah interpretasi stabil?
- [ ] Apa risiko leakage pada dataset tersebut?
- [ ] Kapan model yang lebih sederhana lebih layak dipilih?

## Definisi “cukup” untuk tahap pertama

Dataset Anda dianggap cukup untuk fondasi ketika Anda mampu:

1. mengerjakan target resmi tanpa leakage;
2. membangun baseline;
3. membandingkan minimal satu linear/distance-based model dan satu tree-based model secara adil;
4. melakukan cross-validation;
5. menjelaskan error dan ketidakpastian hasil;
6. memilih model final tanpa menyentuh test set selama tuning;
7. menyimpan seluruh preprocessing dan model sebagai pipeline reproducible.

Setelah itu, tambahkan dataset berdasarkan kekosongan tipe masalah—bukan sekadar menambah jumlah CSV.
