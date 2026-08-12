# Dataset Catalog for Statistical Mastery

## Tujuan

Katalog ini membantu memilih dataset berdasarkan world, teori, tingkat kesulitan, dan jenis bukti yang harus dibangun. Dataset bukan sekadar bahan coding; setiap dataset harus digunakan untuk membuktikan statistical reasoning, assumptions, diagnostics, failure cases, dan communication.

## Aturan pemilihan dataset

Pilih satu dataset untuk satu world case. Daftar dan case ideas di bawah adalah menu referensi, bukan rangkaian tugas yang harus diselesaikan semuanya. Jika satu ide menyebut beberapa metode, pilih satu primary method dan paling banyak satu comparison.

Sebelum menggunakan dataset, periksa:

- [ ] Sumber dan dokumentasi dapat dilacak.
- [ ] Arti satu baris dan setiap variabel jelas.
- [ ] Target population dan observed sample dapat dibedakan.
- [ ] Unit of observation sesuai dengan unit of analysis.
- [ ] Lisensi atau aturan penggunaan dipahami.
- [ ] Dataset memiliki kompleksitas yang sesuai dengan world.
- [ ] Pertanyaan dapat dijawab tanpa memaksakan klaim causal.
- [ ] Ada cukup imperfections untuk diagnostics, tetapi tidak terlalu rumit untuk level saat ini.

## Recommended progression

Gunakan urutan dataset berikut agar tidak bingung memilih. `Pertama digunakan` menunjukkan titik masuk yang disarankan secara pedagogis, bukan selalu world bernomor paling kecil yang secara teknis dapat memakai dataset tersebut.

| Step | Dataset | Fokus utama | Pertama digunakan | Digunakan kembali |
|---:|---|---|---|---|
| 1 | Palmer Penguins | Data understanding, descriptive, comparison | W00 | W01, W02, W08, W09, W15 |
| 2 | Student Performance | Measurement, association, bias | W00 | W01, W02, W08–W10, W12, W20 |
| 3 | Wine Quality | Distribution, correlation, regression | W02 | W04, W08–W10, W15, W17 |
| 4 | Bike Sharing | Count outcome, seasonality, time split | W02 | W04, W09, W10, W16, W17 |
| 5 | Adult/Census Income | Missingness, classification, fairness | W01 | W05, W08–W10, W13, W17, W20 |
| 6 | Online Retail | Transactions, aggregation, customer behaviour | W01 | W02, W08–W10, W15–W17 |
| 7 | NHANES | Complex sampling, weighting, inference | W05 | W06–W10, W13, W18, W20 |
| 8 | World Bank Impact Evaluation | Experiment dan causal inference | W11 | W12, W20 |
| 9 | FRED lalu Monash Forecasting | Time-series modelling | W16 | W17, W19 |
| 10 | GeoDa atau survival package data | Specialization branch | W18 | — |

Tidak perlu menggunakan seluruh dataset. Satu dataset dapat dipakai kembali pada beberapa world dengan pertanyaan dan evidence yang semakin dalam.

### Aturan penulisan world

- Urutkan nomor pada `Cocok untuk` dari W00 ke W20.
- Gunakan rentang, misalnya `W08–W10`, hanya jika seluruh world di dalam rentang didukung.
- Pisahkan nama specialization branch dari nomor world agar urutan tetap mudah dibaca.
- Posisi dataset dalam katalog mengikuti fungsi utamanya; `Cocok untuk` mencatat seluruh penggunaan lintas-world.

---

## A. Starter datasets — W00 sampai W04

### 1. Palmer Penguins

- Link: [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/)
- Level: Newbie
- Struktur: tabular; numeric dan categorical; terdapat missing values
- Cocok untuk: W00, W01, W02, W08, W09, W15
- Teori: unit of analysis, measurement, distribution, grouped summaries, correlation, regression, classification, PCA
- Case idea: bandingkan morphological measurements antarspesies tanpa mengubah association menjadi causal claim.
- Perhatian: ukuran sampel relatif kecil dan pengamatan berasal dari lokasi/waktu tertentu.

### 2. Iris

- Link: [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris)
- Level: Newbie
- Struktur: 150 plants, empat numeric features, tiga classes
- Cocok untuk: W02, W08, W15, W17
- Teori: distribution, covariance, correlation, PCA, discriminant/classification
- Case idea: visualisasikan separation antarspesies dan nilai apakah hasil dapat digeneralisasi.
- Perhatian: terlalu bersih dan sederhana untuk menjadi satu-satunya bukti mastery.

### 3. Student Performance

- Link: [UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student%2Bperformance)
- Level: Newbie–Intermediate
- Struktur: mixed categorical/numeric; educational observations
- Cocok untuk: W00–W02, W08–W10, W12, W20
- Teori: measurement, association, regression, ordinal/binary outcomes, confounding
- Case idea: analisis factors associated dengan performance sambil membatasi causal claims.
- Perhatian: beberapa predictors dan final grades memiliki hubungan mekanis/temporal; periksa leakage.

### 4. Wine Quality

- Link: [UCI Wine Quality](https://archive.ics.uci.edu/dataset/186/wine%2Bquality)
- Level: Beginner–Intermediate
- Struktur: multivariate numeric predictors dan ordered quality score
- Cocok untuk: W02, W04, W08–W10, W15, W17
- Teori: distribution, correlation, multiple regression, ordinal modelling, regularization
- Case idea: pilih satu cara merepresentasikan quality, lalu bandingkan dengan satu alternatif sederhana.
- Perhatian: classes tidak seimbang dan dataset tidak memuat seluruh determinants of quality.

### 5. Auto MPG

- Link: [UCI Auto MPG](https://archive.ics.uci.edu/dataset/9/auto%2Bmpg)
- Level: Beginner
- Struktur: numeric dan categorical vehicle attributes
- Cocok untuk: W01, W02, W08, W09
- Teori: missingness, transformations, correlation, multiple regression, interactions
- Case idea: model satu hubungan utama dengan fuel efficiency, lalu pilih satu diagnostic paling relevan.

### 6. Gapminder data

- Link: [Gapminder data downloads](https://www.gapminder.org/data/)
- Level: Beginner–Advanced
- Struktur: country-year indicators
- Cocok untuk: W00–W03, W08, W09, W12, W16, W20
- Teori: aggregation, ecological fallacy, panel structure, correlation, trend
- Case idea: analisis development indicators tanpa menganggap country-level association sebagai individual causal effect.

---

## B. Core inference and modelling datasets — W05 sampai W10

### 7. Adult / Census Income

- Link: [UCI Adult](https://archive.ics.uci.edu/dataset/2/adult)
- Level: Intermediate
- Struktur: 48,842 observations; categorical dan integer variables; missing values
- Cocok untuk: W01, W05, W08–W10, W13, W17, W20
- Teori: sampling/selection, missing data, logistic regression, calibration, fairness
- Case idea: income classification dengan subgroup diagnostics dan ethical limitations.
- Perhatian: data berasal dari census extract lama dengan filtering tertentu; categories sensitif memerlukan fairness review.

### 8. Bank Marketing

- Link: [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank%2Bmarketing)
- Level: Intermediate
- Struktur: campaign/customer records dengan binary response
- Cocok untuk: W01, W08–W10, W17
- Teori: categorical association, logistic regression, imbalance, calibration
- Case idea: predict campaign response menggunakan hanya informasi yang tersedia pada decision time.
- Perhatian: `duration` diketahui setelah contact dan dapat menjadi leakage untuk pre-contact prediction.

### 9. Breast Cancer Wisconsin (Diagnostic)

- Link: [UCI Breast Cancer Wisconsin Diagnostic](https://archive.ics.uci.edu/dataset/17/breast%2Bcancer%2Bwisconsin%2Bdiagnostic)
- Level: Intermediate
- Struktur: numeric measurements dan binary diagnosis
- Cocok untuk: W08–W10, W15, W17, W20
- Teori: correlation, logistic regression, PCA, classification, threshold, calibration
- Case idea: bandingkan discrimination dan calibration serta konsekuensi false negative/positive.
- Perhatian: dataset pendidikan; bukan dasar clinical decision nyata.

### 10. Heart Disease

- Link: [UCI Heart Disease](https://archive.ics.uci.edu/dataset/45/heart%2Bdisease)
- Level: Intermediate
- Struktur: clinical mixed data dengan missingness dan outcome diagnosis
- Cocok untuk: W01, W08–W10, W13, W17, W20
- Teori: missing data, logistic/ordinal models, model validation, calibration
- Case idea: bandingkan complete-case dan imputation strategies sebelum modelling.
- Perhatian: beberapa cohorts/sites digabung; population dan coding perlu diaudit.

### 11. Bike Sharing

- Link: [UCI Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike%2Bsharing%2Bdataset)
- Level: Intermediate–Advanced
- Struktur: hourly/daily counts, weather, calendar, seasonality
- Cocok untuk: W02, W04, W09, W10, W16, W17
- Teori: count distributions, Poisson/negative binomial, interactions, time series, leakage-free validation
- Case idea: forecast rental counts dengan satu baseline dan satu time-aware method.
- Perhatian: `casual + registered = total count`; menggunakan components untuk memprediksi total merupakan leakage.

### 12. Online Retail

- Link: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online%2Bretail)
- Level: Intermediate–Advanced
- Struktur: transaction lines, customers, products, timestamps, cancellations
- Cocok untuk: W01, W02, W08–W10, W15–W17
- Teori: unit/aggregation, skewness, counts, customer clustering, time dependence
- Case idea: definisikan customer-level metrics dari transaction-level data dan audit survivorship/observation-window bias.
- Perhatian: satu row bukan satu customer/order; cancellation dan negative quantity harus diinterpretasikan.

---

## C. Sampling, surveys, and public-data datasets — W05 sampai W13

### 13. NHANES

- Link: [CDC National Health and Nutrition Examination Survey](https://www.cdc.gov/nchs/nhanes/)
- Documentation: [NHANES analytic guidelines](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx)
- Level: Advanced
- Struktur: complex survey, questionnaire, examination, laboratory, weights, strata, clusters
- Cocok untuk: W01, W05–W10, W13, W18, W20
- Teori: complex sampling, weights, design effects, missingness, regression, public-health inference
- Case idea: estimate weighted population prevalence dan bandingkan dengan naive unweighted analysis.
- Perhatian: wajib menggunakan cycle-specific documentation, weights, strata, dan PSU secara benar.

### 14. BRFSS

- Link: [CDC BRFSS annual survey data](https://www.cdc.gov/brfss/annual_data/annual_data.htm)
- Level: Advanced
- Struktur: large behavioural-health telephone survey dengan survey weights
- Cocok untuk: W05–W10, W13, W20
- Teori: sampling, nonresponse, weighting, categorical outcomes, trend
- Case idea: estimate state-level prevalence dan jelaskan coverage/nonresponse limitations.

### 15. World Development Indicators

- Link: [World Bank Open Data](https://data.worldbank.org/)
- Catalog: [World Development Indicators](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators)
- Level: Beginner–Advanced
- Struktur: country-year economic, social, health, dan environmental indicators
- Cocok untuk: W02, W08, W09, W12, W16, W20
- Teori: panel/time structure, ecological association, missingness, trend, causal limitations
- Case idea: compare development trajectories dengan uncertainty dan data-quality notes.

### 16. World Bank Microdata Library

- Link: [World Bank Microdata Library](https://microdata.worldbank.org/home/)
- Level: Advanced
- Struktur: household, enterprise, survey, dan administrative microdata
- Cocok untuk: W01, W05–W13, W18, W20
- Teori: sampling frames, weights, nonresponse, measurement, policy analysis
- Case idea: pilih satu documented survey dan reproduksi satu published descriptive estimate.
- Perhatian: access conditions dan citation requirements berbeda per dataset.

---

## D. Experimental and causal datasets — W11 dan W12

### 17. World Bank Impact Evaluation Surveys

- Link: [Impact Evaluation Data Catalog](https://microdata.worldbank.org/catalog/impact_evaluation)
- Level: Advanced
- Struktur: randomized dan quasi-experimental impact-evaluation datasets
- Cocok untuk: W11, W12, W20
- Teori: randomization, treatment effects, attrition, matching, DiD, RDD, IV
- Case idea: pilih dataset dengan evaluation documentation, nyatakan estimand, lalu reproduksi main effect dan sensitivity analysis.
- Perhatian: baca study design dan documentation sebelum memilih estimator.

### 18. Synthetic experiments generated by simulation

- Link: [Quest system — Simulation Quest](quest-system.md)
- Level: Semua level
- Struktur: learner menentukan ground truth, treatment assignment, confounding, missingness, dan noise
- Cocok untuk: W03, W06–W14, W17
- Teori: power, Type I error, confounding, collider bias, estimator bias, coverage
- Case idea: buat eksperimen dengan known treatment effect lalu bandingkan randomized dan confounded estimates.
- Kelebihan: satu-satunya pilihan di mana ground truth sepenuhnya diketahui.

---

## E. Multivariate and statistical-learning datasets — W15 dan W17

### 19. OpenML

- Link: [OpenML dataset search](https://www.openml.org/search?type=data)
- Documentation: [Using OpenML datasets](https://docs.openml.org/data/use/)
- Level: Intermediate–Master
- Struktur: ribuan uniformly described datasets dan benchmark tasks
- Cocok untuk: W15, W17, W19, W20
- Teori: cross-validation, benchmarking, regularization, calibration, reproducibility
- Case idea: pilih satu dataset, satu baseline, dan satu model untuk mempelajari validation yang benar.
- Perhatian: periksa source, license, target definition, duplicates, dan dataset version.

### 20. UCI Machine Learning Repository

- Link: [UCI dataset catalog](https://archive.ics.uci.edu/datasets)
- Level: Newbie–Advanced
- Struktur: banyak tabular datasets dengan metadata, variable definitions, dan citations
- Cocok untuk: W01–W17
- Teori: EDA, regression, classification, clustering, missingness, validation
- Case idea: pilih dataset berdasarkan statistical question, bukan karena popularitas.

---

## F. Time-series datasets — W16

### 21. FRED

- Link: [Federal Reserve Economic Data](https://fred.stlouisfed.org/)
- Level: Intermediate–Advanced
- Struktur: economic time series dengan berbagai frequencies dan revision histories
- Cocok untuk: W02, W08, W09, W12, W16
- Teori: trend, seasonality, stationarity, lag relationships, forecasting, structural breaks
- Case idea: pilih satu series dan buat forecast dengan time-aware validation.
- Perhatian: publication lag, revisions, transformations, dan differing frequencies dapat menyebabkan leakage.

### 22. Monash Time Series Forecasting Repository

- Link: [Monash Forecasting Repository](https://forecastingdata.org/)
- Archive: [Monash repository on Zenodo](https://zenodo.org/communities/forecasting/)
- Level: Advanced
- Struktur: collections of related time series dari banyak domain
- Cocok untuk: W16, W17, W19
- Teori: baselines, rolling evaluation, probabilistic forecasting, global/local models
- Case idea: bandingkan naive baseline dengan satu forecasting method pada subset kecil.

### 23. NYC Taxi and Limousine Commission trip records

- Link: [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- Documentation: [Trip records user guide](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf)
- Level: Advanced
- Struktur: high-volume trips dengan timestamps, locations, fares, dan providers
- Cocok untuk: W01, W02, W10, W16–W18
- Teori: temporal aggregation, count/rate models, forecasting, spatial-temporal patterns
- Case idea: forecast hourly demand dengan explicit aggregation unit dan time-aware split.
- Perhatian: dataset besar; mulai dari satu bulan dan dokumentasikan policy/schema changes.

---

## G. Specialization datasets — W18

### 24. Survival package datasets

- Link: [CRAN survival package](https://cran.r-project.org/package=survival)
- Example documentation: [Lung cancer survival data](https://search.r-project.org/CRAN/refmans/survival/html/lung.html)
- Level: Advanced
- Struktur: event times, censoring indicators, treatments/covariates
- Cocok untuk: W18
- Branch W18: Survival
- Teori: Kaplan–Meier, log-rank, Cox model, proportional hazards
- Case idea: estimate survival curves dan audit censoring serta PH assumptions.

### 25. GeoDa Data and Lab

- Link: [GeoDa sample datasets](https://geodacenter.github.io/data-and-lab/)
- Level: Advanced
- Struktur: points, areal polygons, spatial weights, socioeconomic/crime/health variables
- Cocok untuk: W15, W18
- Branch W18: Spatial
- Teori: Moran's I, LISA, spatial regression, point patterns, clustering
- Case idea: compare ordinary regression residuals dengan spatially aware analysis.

### 26. Inside Airbnb

- Link: [Inside Airbnb data downloads](https://insideairbnb.com/get-the-data/)
- Level: Intermediate–Advanced
- Struktur: listings, reviews, calendars, locations
- Cocok untuk: W01, W02, W09, W15, W16, W18, W20
- Teori: measurement, spatial association, prices, selection bias, repeated snapshots
- Case idea: analyse spatial distribution dan pricing associations sambil mengaudit scraped-data limitations.
- Perhatian: listing availability bukan confirmed occupancy dan scraped snapshots tidak merepresentasikan seluruh market activity.

### 27. SNAP Network Data

- Link: [Stanford Large Network Dataset Collection](https://snap.stanford.edu/data/)
- Level: Advanced–Master
- Struktur: social, communication, citation, product, dan temporal networks
- Cocok untuk: W17–W19
- Branch W18: Network
- Teori: degree distribution, sampling dependence, community structure, link prediction
- Case idea: compare conclusions under full-network dan sampled-network views.

### 28. NIST statistical datasets

- Link: [NIST/SEMATECH datasets](https://www.itl.nist.gov/div898/handbook/datasets/)
- Level: Intermediate–Advanced
- Struktur: engineering, calibration, process, regression, dan time-order examples
- Cocok untuk: W06–W10, W13, W18, W19
- Branch W18: Quality
- Teori: estimation, regression diagnostics, process control, calibration, uncertainty
- Case idea: reproduce one NIST analysis lalu buat failure/sensitivity extension.

---

## H. Dataset lokal di workspace

- [Dataset mapping lokal](../dataset-others/dataset_mapping.md)
- Dataset/case yang sudah tersedia mencakup Olist e-commerce, clothing reviews, marketplace, kost, spatial/transit, dan hasil scraping.

Dataset lokal sebaiknya dipakai setelah source, license, unit, dan provenance diaudit. Jangan menganggap file lokal otomatis valid hanya karena sudah pernah digunakan.

---

## Dataset selection matrix

| Kebutuhan teori | Pilihan pertama | Alternatif |
|---|---|---|
| Data understanding | Palmer Penguins | Student Performance |
| Descriptive/EDA | Penguins atau Wine Quality | Online Retail |
| Probability/simulation | Synthetic data | Iris untuk empirical comparison |
| Sampling/weights | NHANES | BRFSS |
| Hypothesis testing | Penguins/Wine | Student Performance |
| Correlation | Wine Quality | Auto MPG |
| Linear regression | Auto MPG/Wine | Bike Sharing |
| Logistic regression | Adult | Heart Disease/Bank Marketing |
| Count/GLM | Bike Sharing | Online Retail |
| Experimental/causal | World Bank Impact Evaluation | Synthetic experiments |
| Multivariate/PCA | Wine/Iris | OpenML |
| Time series | FRED/Bike Sharing | Monash repository |
| Spatial | GeoDa | NYC TLC/Inside Airbnb |
| Survival | `survival` package | Simulated event-time data |
| Statistical learning | Adult/OpenML | Breast Cancer/Wine |
| Quality/reliability | NIST | NHANES instruments |

## Minimum evidence per dataset case

Simpan dalam satu notebook:

1. source, row meaning, population/sample, dan unit;
2. satu primary question dan estimand/target;
3. theory-selection reasoning singkat;
4. reproducible Python analysis dengan data checks dan minimal satu assertion;
5. satu assumption/diagnostic dan satu failure/sensitivity;
6. interpretation yang menghubungkan theory, code output, uncertainty, limitations, dan reflection.

Dataset boleh digunakan kembali pada world lain, tetapi gunakan pertanyaan baru dan tetap batasi satu case pada satu learning goal utama.
