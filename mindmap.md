# Statistical Concepts: Foundation to Advanced Map

> **Canonical mastery system:** [Statistical Universe: Newbie-to-Master Skill Tree](statistics-universe/README.md)

Dokumen ini tetap menyediakan penjelasan ringkas dan contoh konkret. Peta yang lebih komprehensif—444 concept nodes, prerequisites, goals, quests, evidence, mastery gates, progress, dan specialization branches—berada di direktori `statistics-universe/`.

## Peta Canonical

| World | Domain | Detail |
|---:|---|---|
| W00 | Statistical Thinking | [Buka world](statistics-universe/worlds/00-statistical-thinking.md) |
| W01 | Data and Measurement | [Buka world](statistics-universe/worlds/01-data-measurement.md) |
| W02 | Descriptive Statistics and EDA | [Buka world](statistics-universe/worlds/02-descriptive-eda.md) |
| W03 | Probability | [Buka world](statistics-universe/worlds/03-probability.md) |
| W04 | Distribution Theory | [Buka world](statistics-universe/worlds/04-distributions.md) |
| W05 | Sampling and Surveys | [Buka world](statistics-universe/worlds/05-sampling-surveys.md) |
| W06 | Statistical Estimation | [Buka world](statistics-universe/worlds/06-estimation.md) |
| W07 | Hypothesis Testing | [Buka world](statistics-universe/worlds/07-hypothesis-testing.md) |
| W08 | Association and Correlation | [Buka world](statistics-universe/worlds/08-association.md) |
| W09 | Linear Models | [Buka world](statistics-universe/worlds/09-linear-models.md) |
| W10 | GLM and Categorical Models | [Buka world](statistics-universe/worlds/10-glm-categorical.md) |
| W11 | Experimental Design and A/B Testing | [Buka world](statistics-universe/worlds/11-experimental-design.md) |
| W12 | Causal Inference | [Buka world](statistics-universe/worlds/12-causal-inference.md) |
| W13 | Computational, Nonparametric, Robust, Missing Data | [Buka world](statistics-universe/worlds/13-computational-robust.md) |
| W14 | Bayesian Statistics | [Buka world](statistics-universe/worlds/14-bayesian.md) |
| W15 | Multivariate and Latent Models | [Buka world](statistics-universe/worlds/15-multivariate-latent.md) |
| W16 | Time Series and Longitudinal Data | [Buka world](statistics-universe/worlds/16-time-longitudinal.md) |
| W17 | Statistical Learning | [Buka world](statistics-universe/worlds/17-statistical-learning.md) |
| W18 | Special Data and Applied Branches | [Buka world](statistics-universe/worlds/18-special-data.md) |
| W19 | Mathematical Statistics and Research Theory | [Buka world](statistics-universe/worlds/19-mathematical-statistics.md) |
| W20 | Ethics, Reproducibility and Communication | [Buka world](statistics-universe/worlds/20-ethics-reproducibility.md) |

Gunakan [skill tree](statistics-universe/skill-tree.md) untuk urutan, [quest system](statistics-universe/quest-system.md) untuk aturan gamifikasi, [dataset catalog](statistics-universe/datasets.md) untuk memilih data, [coverage registry](statistics-universe/coverage-registry.md) dan [completeness audit](statistics-universe/completeness-audit.md) untuk audit kelengkapan, serta [progress tracker](statistics-universe/progress.md) untuk mencatat evidence.

---

## Ringkasan Konsep dan Contoh

Dokumen ini merangkum seluruh cabang besar statistik, dari fondasi (basic) sampai topik spesialis tingkat riset (master). Setiap konsep disertai **contoh konkret** agar tidak berhenti di definisi abstrak.

**Level dokumen ini:**
- **Bagian I (Fondasi)** — Basic
- **Bagian II (Inferensi Statistik)** — Basic–Intermediate
- **Bagian III (Statistik Lanjut)** — Intermediate–Advanced
- **Bagian IV (Topik Spesialis)** — Advanced–Master

---

## BAGIAN I — FONDASI

### 0. Tipe Data dalam Statistik
Sebelum masuk ke metode apapun, langkah paling dasar dalam statistik adalah mengenali **jenis data** yang dihadapi — karena jenis data menentukan uji statistik, jenis korelasi, dan visualisasi apa yang valid dipakai. Salah kenali tipe data = salah pilih metode, meski secara teknis kode/rumusnya "jalan".

**A. Berdasarkan Skala Pengukuran (Level of Measurement)**

| Skala | Ciri | Contoh | Operasi yang valid |
|---|---|---|---|
| **Nominal** | Kategori tanpa urutan | Jenis kelamin, warna favorit, merek HP, golongan darah | Hanya bisa dihitung frekuensi/modus; tidak bisa diurutkan atau dikurangkan |
| **Ordinal** | Kategori dengan urutan, tapi jarak antar kategori tidak jelas/tidak sama | Tingkat pendidikan (SD<SMP<SMA<S1), rating kepuasan (1-5 bintang), skala nyeri (ringan/sedang/berat) | Bisa diurutkan/ranking, median & modus valid; mean secara ketat kurang tepat karena jarak antar kategori tidak seragam |
| **Interval** | Punya jarak yang bermakna dan seragam, tapi **tidak punya nol mutlak** | Suhu dalam °C, tahun kalender, skor IQ | Bisa ditambah/dikurang (selisih 20°C-10°C = 10°C punya arti), tapi rasio tidak valid (20°C bukan "2x lebih panas" dari 10°C) |
| **Rasio** | Punya jarak bermakna DAN nol mutlak (nol berarti benar-benar tidak ada) | Berat badan, tinggi badan, umur, pendapatan, jumlah anak | Semua operasi matematis valid, termasuk rasio (berat 80kg memang 2x berat 40kg) |

*Cara cepat membedakan interval vs rasio:* tanyakan "apakah 0 di sini berarti 'tidak ada sama sekali'?" Suhu 0°C bukan berarti "tidak ada suhu" (masih ada energi panas, dan skala Celsius nolnya arbitrer — beda dengan Kelvin yang punya nol mutlak). Sedangkan pendapatan Rp0 memang berarti benar-benar tidak berpendapatan → rasio.

**B. Berdasarkan Sifat Nilai**
| Jenis | Ciri | Contoh |
|---|---|---|
| **Diskrit** | Nilai bisa dihitung (countable), biasanya bilangan bulat | Jumlah anak, jumlah mobil terjual, jumlah komplain per hari |
| **Kontinu** | Nilai bisa berupa pecahan tak terhingga dalam suatu rentang | Tinggi badan, berat badan, waktu, suhu |

**C. Berdasarkan Peran dalam Analisis**
| Jenis | Ciri | Contoh |
|---|---|---|
| **Variabel dependen (Y)** | Variabel yang ingin dijelaskan/diprediksi | Harga rumah (dijelaskan oleh luas, lokasi, dll) |
| **Variabel independen (X)** | Variabel yang menjelaskan/memprediksi | Luas bangunan, jumlah kamar |
| **Variabel kontrol** | Variabel yang "dinetralkan" pengaruhnya agar tidak mengaburkan hubungan utama | Usia dikontrol saat meneliti hubungan pengalaman kerja & gaji |
| **Confounding variable** | Variabel tersembunyi yang memengaruhi X dan Y sekaligus, menciptakan hubungan semu | Cuaca panas pada contoh es krim & tenggelam (lihat Bagian II.6) |

**Kenapa ini penting untuk memilih metode**
Tabel di bawah adalah contoh nyata kenapa tipe data menentukan metode — ini akan dipakai berulang kali di bagian Korelasi (II.6) dan Uji Hipotesis (II.5):

| Tipe data | Ukuran pemusatan yang valid | Uji korelasi yang sesuai |
|---|---|---|
| Nominal | Modus | Chi-square, Cramér's V, Phi coefficient |
| Ordinal | Median, modus | Spearman, Kendall's Tau, Gamma, Somers' d |
| Interval/Rasio | Mean, median, modus | Pearson r |
| Campuran (numerik + biner) | — | Point-biserial |
| Campuran (numerik + nominal >2 kategori) | — | Eta / Correlation ratio |

---

### 1. Statistik Deskriptif
Cabang statistik yang bertugas meringkas dan menggambarkan karakteristik data tanpa menarik kesimpulan di luar data itu sendiri.

**Ukuran Pemusatan (Central Tendency)**
- **Mean (rata-rata):** jumlah semua nilai dibagi banyaknya data.
  *Contoh:* nilai ujian 5 mahasiswa: 70, 75, 80, 85, 300 (satu nilai outlier karena bonus). Mean = (70+75+80+85+300)/5 = 122 — angka ini menyesatkan karena ditarik naik oleh satu outlier.
- **Median:** nilai tengah setelah data diurutkan.
  *Contoh:* dari data yang sama (70,75,80,85,300), median = 80 — jauh lebih representatif dibanding mean 122.
- **Modus:** nilai yang paling sering muncul.
  *Contoh:* ukuran sepatu yang terjual di toko: 38,39,39,40,40,40,41 → modus = 40 (paling laku, berguna untuk keputusan stok).

**Ukuran Penyebaran (Dispersion)**
- **Range:** nilai maksimum − minimum.
  *Contoh:* suhu harian 24°C–31°C → range = 7°C.
- **Variance & Standar Deviasi:**
  *Contoh:* dua kelas dengan mean nilai ujian sama-sama 75, tapi Kelas A punya std dev 3 (nilai berkisar 72-78, homogen) sedangkan Kelas B punya std dev 15 (nilai tersebar dari 60-90). Rata-rata sama, tapi keseragaman jauh berbeda — ini yang tidak terlihat kalau hanya lihat mean.
- **IQR:** Q3 − Q1.
  *Contoh:* gaji karyawan dengan Q1 = 5 juta, Q3 = 9 juta → IQR = 4 juta. Nilai di luar Q3 + 1.5×IQR atau Q1 − 1.5×IQR biasanya dicurigai outlier (misal gaji direktur 100 juta akan terdeteksi sebagai outlier).
- **Coefficient of Variation (CV = std dev / mean):**
  *Contoh:* membandingkan variabilitas harga saham (mean Rp10.000, std dev Rp500 → CV=5%) dengan harga rumah (mean Rp1 miliar, std dev Rp50 juta → CV=5%) — meski satuan beda jauh, tingkat variabilitas relatifnya sama.

**Ukuran Posisi**
- **Kuartil/Persentil:** *Contoh:* skor TOEFL Anda di persentil ke-90 berarti Anda mengungguli 90% peserta lain.
- **Z-score:** *Contoh:* nilai ujian 85 dengan mean kelas 70 dan std dev 5 → z = (85-70)/5 = 3. Artinya nilai Anda 3 standar deviasi di atas rata-rata — sangat tinggi (di distribusi normal, ini masuk top ~0.1%).

**Ukuran Bentuk Distribusi**
- **Skewness:** *Contoh:* distribusi gaji biasanya *right-skewed* (positif) — mayoritas orang bergaji menengah-bawah, tapi ada segelintir yang sangat tinggi menarik ekor ke kanan.
- **Kurtosis:** *Contoh:* return harian saham sering punya kurtosis tinggi ("fat tails") dibanding distribusi normal — artinya kejadian ekstrem (crash/lonjakan) lebih sering terjadi dari yang diprediksi model normal biasa.

---

### 2. Teori Probabilitas

**Konsep Dasar**
- **Ruang sampel & peristiwa:** *Contoh:* melempar dadu, ruang sampel = {1,2,3,4,5,6}, peristiwa "angka genap" = {2,4,6}.
- **Probabilitas bersyarat P(A|B):** *Contoh:* P(hujan besok | mendung hari ini) jauh lebih tinggi dari P(hujan besok) tanpa syarat apapun.
- **Independensi:** *Contoh:* hasil lemparan koin pertama tidak memengaruhi hasil lemparan koin kedua — keduanya independen. Sebaliknya, "punya payung" dan "hujan" tidak independen.

**Teorema Bayes**
*Contoh klasik:* tes penyakit dengan akurasi 99%, tapi prevalensi penyakit di populasi cuma 1 dari 10.000 orang. Meski hasil tes positif, Teorema Bayes menunjukkan peluang orang itu benar-benar sakit tetap rendah (sekitar 1%) — karena jumlah false positive dari populasi sehat yang sangat besar jauh melebihi true positive dari populasi sakit yang kecil. Ini alasan kenapa tes skrining penyakit langka sering butuh tes konfirmasi kedua.

**Distribusi Probabilitas**

*Diskrit:*
- **Bernoulli:** *Contoh:* satu kali lempar koin (sukses = muncul gambar, p=0.5).
- **Binomial:** *Contoh:* peluang tepat 7 dari 10 pasien sembuh, jika peluang sembuh tiap pasien 0.8 (independen).
- **Poisson:** *Contoh:* jumlah komplain pelanggan yang masuk ke call center per jam, rata-rata 5/jam — Poisson menghitung peluang tepat 8 komplain masuk dalam satu jam tertentu.

*Kontinu:*
- **Normal:** *Contoh:* tinggi badan orang dewasa, skor IQ, error pengukuran alat.
- **Uniform:** *Contoh:* waktu tunggu bus yang datang setiap 10 menit tepat — waktu tunggu Anda uniform antara 0-10 menit.
- **Eksponensial:** *Contoh:* waktu antar kedatangan pelanggan ke kasir, atau waktu sampai komponen elektronik rusak.
- **t-distribution:** *Contoh:* menguji rata-rata dari sampel kecil (n=15) tanpa tahu variance populasi — pakai t-distribution, bukan normal, karena ekornya lebih tebal (lebih toleran terhadap ketidakpastian sampel kecil).
- **Chi-square & F-distribution:** dipakai sebagai dasar uji (dijelaskan di bagian uji hipotesis).

**Ekspektasi dan Variance**
*Contoh:* dalam judi lempar dadu, jika menang Rp60.000 saat keluar angka 6 dan rugi Rp10.000 lainnya, expected value = (1/6×60.000) + (5/6×−10.000) = −Rp1.667 → secara rata-rata jangka panjang, permainan ini merugikan pemain.

---

## BAGIAN II — INFERENSI STATISTIK

### 3. Sampling

**Metode Sampling**
- **Simple random sampling:** *Contoh:* mengundi 200 nomor mahasiswa dari total 5000 mahasiswa secara acak murni.
- **Stratified sampling:** *Contoh:* survei kepuasan mahasiswa yang membagi populasi berdasarkan fakultas dulu, lalu sampel diambil proporsional dari tiap fakultas — memastikan fakultas kecil tetap terwakili.
- **Cluster sampling:** *Contoh:* survei nasional yang memilih beberapa kecamatan secara acak, lalu mensurvei SEMUA rumah tangga di kecamatan terpilih (bukan mengacak rumah tangga se-Indonesia — terlalu mahal secara logistik).
- **Systematic sampling:** *Contoh:* mengambil setiap pelanggan ke-10 dari daftar pelanggan untuk disurvei.

**Central Limit Theorem**
*Contoh:* distribusi lama waktu pengiriman e-commerce sangat skewed (banyak cepat, sedikit sangat lambat). Tapi kalau Anda ambil 1000 sampel berisi 50 pesanan dan hitung rata-rata tiap sampel, distribusi dari 1000 rata-rata tersebut akan mendekati bentuk lonceng normal — inilah kenapa CLT memungkinkan uji statistik standar tetap valid meski data mentahnya tidak normal.

**Standard Error**
*Contoh:* survei dengan n=100 menghasilkan SE lebih besar (kurang presisi) dibanding survei serupa dengan n=1000 — memperbesar sampel 4x hanya mengurangi SE menjadi setengahnya (SE berbanding terbalik dengan akar n).

---

### 4. Estimasi

- **Estimasi titik:** *Contoh:* dari survei 500 pemilih, 52% mendukung kandidat A → 52% adalah taksiran titik untuk seluruh populasi pemilih.
- **Confidence interval:** *Contoh:* "52% ± 3%, dengan tingkat kepercayaan 95%" berarti kita 95% yakin dukungan sebenarnya di populasi ada di antara 49%-55%. Ini yang biasa muncul di survei elektabilitas dengan margin of error.
- **MLE:** *Contoh:* menaksir probabilitas sukses koin yang bias dari 100 lemparan menghasilkan 70 gambar — MLE akan menaksir p=0.7, karena nilai itulah yang memaksimalkan peluang munculnya hasil pengamatan tersebut.

---

### 5. Uji Hipotesis

**Kerangka Dasar**
*Contoh kasus:* perusahaan mengklaim rata-rata baterai HP bertahan 10 jam. H0: rata-rata = 10 jam. H1: rata-rata ≠ 10 jam. Sampel 40 unit menunjukkan rata-rata 9.2 jam dengan p-value 0.02 (< α=0.05) → tolak H0, ada bukti klaim tersebut tidak akurat.

**Jenis Error**
*Contoh Error Tipe I:* pengadilan memvonis bersalah orang yang sebenarnya tidak bersalah (H0 = tidak bersalah, ditolak padahal benar).
*Contoh Error Tipe II:* pengadilan membebaskan orang yang sebenarnya bersalah (gagal menolak H0 padahal H0 salah).
*Contoh Power:* uji klinis dengan sampel terlalu kecil mungkin gagal mendeteksi obat yang sebenarnya efektif — power rendah karena n kecil.

**Uji Parametrik**
- **t-test satu sampel:** *Contoh:* menguji apakah rata-rata IPK jurusan Informatika (sampel 30 mahasiswa) berbeda signifikan dari standar 3.0.
- **t-test dua sampel independen:** *Contoh:* membandingkan rata-rata gaji lulusan Kampus A vs Kampus B.
- **Paired t-test:** *Contoh:* mengukur tekanan darah pasien sebelum dan sesudah minum obat — subjeknya sama, jadi dipasangkan.
- **ANOVA:** *Contoh:* membandingkan rata-rata skor kepuasan pelanggan dari 4 cabang toko berbeda sekaligus — kalau pakai t-test berpasangan satu-satu, risiko error tipe I menumpuk.
- **Chi-square goodness of fit:** *Contoh:* menguji apakah dadu yang dipakai casino adil (distribusi hasil lemparan sesuai ekspektasi 1/6 tiap sisi).
- **Chi-square independence:** *Contoh:* apakah preferensi merek HP berhubungan dengan kelompok usia? (tabel kontingensi merek × usia).

**Uji Non-Parametrik**
*Contoh:* membandingkan waktu penyembuhan dua kelompok pasien dengan data sangat skewed dan n kecil (n=8 per grup) — pakai Mann-Whitney U, bukan t-test, karena asumsi normalitas tidak terpenuhi dan sampel terlalu kecil untuk CLT menyelamatkan.

---

### 6. Korelasi dan Regresi

**Korelasi Pearson**
Mengukur **kekuatan dan arah hubungan linear** antara dua variabel numerik, nilainya antara -1 sampai +1.
- **r = +1:** hubungan linear positif sempurna. *Contoh:* jarak tempuh vs jumlah bensin terpakai (mobil sama, kondisi sama) — makin jauh, makin banyak bensin, naik secara linear sempurna.
- **r = -1:** hubungan linear negatif sempurna. *Contoh:* ketinggian di atas permukaan laut vs suhu udara — makin tinggi lokasi, makin dingin, secara konsisten.
- **r = 0:** tidak ada hubungan linear. *Contoh:* nomor sepatu vs nilai ujian matematika — dua hal ini secara logis tidak berkaitan, r akan mendekati 0.
- **r = 0.7 (contoh realistis):** *Contoh:* jam belajar per minggu vs nilai ujian pada sekelompok mahasiswa — hubungan positif cukup kuat tapi tidak sempurna (masih ada faktor lain seperti bakat, kualitas belajar, dll yang memengaruhi nilai).
- **Interpretasi kekuatan (aturan umum, bukan mutlak):**
  | Nilai \|r\| | Interpretasi |
  |---|---|
  | 0.0–0.2 | Sangat lemah / diabaikan |
  | 0.2–0.4 | Lemah |
  | 0.4–0.6 | Sedang |
  | 0.6–0.8 | Kuat |
  | 0.8–1.0 | Sangat kuat |

**Kenapa korelasi bisa menipu — Anscombe's Quartet**
Ada empat set data berbeda yang punya nilai r Pearson **persis sama (r=0.82)**, mean sama, variance sama — tapi kalau divisualisasikan, bentuknya sangat berbeda: satu benar-benar linear, satu melengkung (kuadratik, bukan linear!), satu linear sempurna tapi dirusak satu outlier, satu lagi hampir konstan dengan satu titik ekstrem. **Pelajaran:** selalu plot scatter plot data sebelum percaya begitu saja pada angka korelasi.

**Korelasi ≠ Kausalitas**
*Contoh klasik:* penjualan es krim berkorelasi positif dengan jumlah kasus tenggelam. Bukan berarti es krim menyebabkan tenggelam — keduanya sama-sama disebabkan oleh variabel ketiga (confounding variable): cuaca panas/musim panas, yang membuat orang lebih banyak makan es krim SEKALIGUS lebih banyak berenang.

**Spearman & Kendall (korelasi berbasis ranking)**
- **Spearman:** *Contoh:* hubungan antara ranking kepuasan pelanggan (1=sangat puas...5=sangat tidak puas, data ordinal) dengan lama waktu jadi pelanggan — data ordinal begini tidak cocok untuk Pearson, tapi cocok untuk Spearman karena berbasis rank bukan nilai mentah.
- **Contoh perbedaan Pearson vs Spearman:** hubungan antara "jam olahraga per minggu" dan "tingkat kebugaran" yang polanya monotonik tapi tidak linear (naik cepat di awal, lalu melandai/diminishing returns) — Pearson bisa memberi nilai lebih rendah dari yang seharusnya karena hubungan tidak linear sempurna, sementara Spearman menangkap tren monotonik tersebut lebih baik karena hanya peduli arah kenaikan/penurunan rank, bukan bentuk kurvanya.
- **Kendall's Tau:** *Contoh:* dipakai saat sampel kecil (misal n=10 juri menilai ranking 8 kontestan) — lebih robust dibanding Spearman untuk data kecil dengan banyak ranking yang seri (tied ranks).

**Korelasi Parsial**
*Contoh:* korelasi antara "jumlah pemadam kebakaran yang dikirim" dan "kerusakan kebakaran" ternyata positif (makin banyak dikirim, makin besar kerusakan) — tapi ini menyesatkan karena keduanya dipengaruhi oleh "besar kebakaran" (confounder). Korelasi parsial mengontrol variabel besar kebakaran, dan hubungan sebenarnya jadi negatif seperti dugaan awal (lebih banyak pemadam dikirim untuk kebakaran besar → hasilnya kerusakan bisa lebih terkendali).

**Heatmap Korelasi**
*Contoh:* dalam analisis dataset dengan 10 variabel numerik, heatmap korelasi (biasa dibuat dengan Seaborn) membantu melihat sekilas pasangan variabel mana yang paling berhubungan — berguna untuk deteksi awal multikolinearitas sebelum membangun model regresi.

**Peta Lengkap: Metode Korelasi Berdasarkan Tipe Data**
Ini bagian yang sering terlewat: **Pearson bukan satu-satunya cara mengukur korelasi** — ia hanya cocok untuk data numerik interval/rasio yang berhubungan linear. Untuk tipe data lain, dibutuhkan metode berbeda:

| Metode | Tipe data yang cocok | Penjelasan singkat |
|---|---|---|
| **Pearson r** | Numerik interval/rasio, keduanya | Mengukur kekuatan hubungan **linear**. Sudah dibahas di atas. |
| **Spearman rho** | Ordinal, atau numerik yang tidak berdistribusi normal / hubungannya monotonik non-linear | Mengubah data jadi ranking dulu, baru dihitung korelasinya — jadi tahan terhadap outlier dan tidak butuh hubungan linear sempurna, cukup monotonik (konsisten naik/turun). |
| **Kendall's Tau** | Ordinal/data ranking, terutama sampel kecil | Mengukur konkordansi — dari semua pasangan data, berapa proporsi pasangan yang urutannya **konsisten** (concordant) dibanding yang berlawanan (discordant). Lebih robust dari Spearman untuk n kecil dan banyak nilai seri (tied ranks). *Contoh:* 5 juri meranking 8 kontestan lomba — Kendall's Tau mengukur seberapa sepakat dua juri dalam urutan penilaian mereka. |
| **Gamma (Goodman-Kruskal Gamma)** | Ordinal, terutama tabel kontingensi ordinal x ordinal | Mirip konsep dengan Kendall's Tau (rasio concordant vs discordant pairs), tapi **mengabaikan seluruh pasangan yang seri (tied)** — sehingga nilainya cenderung lebih tinggi dari Tau pada data dengan banyak tied ranks. *Contoh:* hubungan antara tingkat pendidikan (SD/SMP/SMA/S1) dan tingkat kepuasan kerja (rendah/sedang/tinggi) yang disusun dalam tabel silang. |
| **Somers' d** | Ordinal/tabel kontingensi ordinal, saat ada arah sebab-akibat yang jelas (asimetris) | Varian dari Gamma yang **memperhitungkan arah** — berguna kalau salah satu variabel jelas berperan sebagai variabel independen (X) dan lainnya dependen (Y), tidak seperti Gamma yang simetris. *Contoh:* pengaruh tingkat pendidikan (X) terhadap tingkat kepuasan kerja (Y) — arahnya jelas, pendidikan mendahului kepuasan kerja. |
| **Chi-square (χ²)** | Nominal x nominal (tabel kontingensi) | Menguji apakah dua variabel kategorikal **saling independen atau berhubungan** — tapi hanya memberi tahu "ada hubungan atau tidak" (signifikansi), bukan seberapa kuat hubungannya. *Contoh:* apakah pilihan platform streaming (Netflix/Disney+/lainnya) berhubungan dengan kelompok usia? |
| **Cramér's V** | Nominal x nominal (tabel kontingensi) | Turunan dari Chi-square yang dinormalisasi ke rentang 0-1, sehingga bisa menjawab "**seberapa kuat**" hubungannya — melengkapi kelemahan Chi-square murni. *Contoh:* dari hasil Chi-square di atas yang signifikan, Cramér's V=0.15 menunjukkan hubungannya signifikan tapi lemah secara praktis. |
| **Phi coefficient (φ)** | Nominal biner x nominal biner (tabel 2x2) | Kasus khusus Cramér's V ketika kedua variabel sama-sama hanya punya 2 kategori. *Contoh:* hubungan antara "merokok (ya/tidak)" dan "punya penyakit jantung (ya/tidak)". |
| **Point-Biserial** | Satu variabel numerik kontinu + satu variabel biner (nominal 2 kategori) | Kasus khusus Pearson ketika salah satu variabel biner. *Contoh:* hubungan antara nilai ujian (numerik) dengan status lulus/tidak lulus (biner) — secara matematis setara dengan Pearson r di mana variabel biner di-encode 0/1. |
| **Eta (η) / Correlation Ratio** | Satu variabel numerik + satu variabel nominal dengan >2 kategori | Mengukur seberapa besar variasi variabel numerik bisa dijelaskan oleh kategori nominal (mirip semangat R² pada ANOVA). *Contoh:* seberapa besar variasi gaji (numerik) dijelaskan oleh jurusan kuliah (nominal: Teknik/Ekonomi/Hukum/dst). |

**Kenapa daftar ini penting secara praktis:** kesalahan yang sangat umum di kalangan pemula adalah langsung memakai Pearson r ke semua jenis data — termasuk data ordinal (misal rating survei 1-5) atau data kategorikal yang di-encode jadi angka. Ini bisa memberi kesimpulan salah karena Pearson mengasumsikan data numerik dengan jarak antar nilai yang seragam (lihat kembali Bagian 0 soal tipe data) dan hubungan linear — dua asumsi yang sering dilanggar tanpa disadari.

**Regresi Linear**
- **Sederhana:** *Contoh:* memprediksi harga rumah (Y) dari luas bangunan (X) — setiap tambahan 1 m², harga naik rata-rata Rp8 juta (ini koefisien regresinya).
- **Berganda:** *Contoh:* harga rumah diprediksi dari luas bangunan, jumlah kamar, jarak ke pusat kota, dan usia bangunan sekaligus.
- **R²:** *Contoh:* R²=0.75 pada model harga rumah berarti 75% variasi harga rumah bisa dijelaskan oleh variabel-variabel dalam model, sisanya (25%) dipengaruhi faktor lain di luar model.
- **Adjusted R²:** *Contoh:* menambah variabel "warna cat rumah" (tidak relevan) ke model akan tetap menaikkan R² sedikit meski tidak berguna — adjusted R² mengoreksi ini dan bisa saja malah turun, memberi sinyal variabel itu tidak layak dipakai.
- **Multikolinearitas:** *Contoh:* memasukkan "luas tanah" dan "luas bangunan" yang sangat berkorelasi satu sama lain ke model yang sama — koefisien masing-masing jadi tidak stabil dan sulit diinterpretasi individual, meski prediksi keseluruhan model masih oke.
- **Heteroskedastisitas:** *Contoh:* di model prediksi pengeluaran rumah tangga dari pendapatan, rumah tangga berpendapatan rendah punya pengeluaran yang seragam (sedikit pilihan), tapi rumah tangga berpendapatan tinggi punya variasi pengeluaran jauh lebih besar (sebagian hemat, sebagian sangat konsumtif) — variance error membesar seiring X membesar, ini heteroskedastisitas.

**Regresi Logistik**
*Contoh:* memprediksi apakah nasabah akan gagal bayar kredit (Ya/Tidak) berdasarkan penghasilan, riwayat kredit, dan jumlah tanggungan — output berupa peluang (misal 73% kemungkinan gagal bayar), diinterpretasi lewat odds ratio (misal: setiap kenaikan riwayat kredit buruk 1 poin, odds gagal bayar naik 2.1 kali).

---

## BAGIAN III — STATISTIK LANJUT

### 7. Statistik Multivariat

- **PCA:** *Contoh:* dataset survei kepribadian dengan 50 pertanyaan direduksi jadi 5 "komponen utama" yang menangkap sebagian besar variasi jawaban — memudahkan visualisasi dan mengurangi redundansi antar pertanyaan yang sebenarnya mengukur hal serupa.
- **Analisis Faktor:** *Contoh:* dari 20 item kuesioner kepuasan kerja, analisis faktor mengelompokkan item-item tersebut menjadi 3 faktor laten: "kepuasan gaji", "kepuasan lingkungan kerja", "kepuasan hubungan dengan atasan" — faktor ini tidak diukur langsung tapi disimpulkan dari pola korelasi item.
- **Cluster Analysis:** *Contoh:* segmentasi pelanggan e-commerce ke dalam 4 kelompok (hemat, royal, sesekali beli, loyal) berdasarkan pola belanja — dipakai untuk strategi marketing yang berbeda tiap segmen.
- **MANOVA:** *Contoh:* menguji apakah metode pengajaran berbeda (A, B, C) memengaruhi SEKALIGUS nilai matematika DAN nilai bahasa secara bersamaan (dua variabel dependen).
- **Discriminant Analysis:** *Contoh:* mengklasifikasikan pasien ke kategori "berisiko tinggi" vs "berisiko rendah" penyakit jantung berdasarkan kombinasi kolesterol, tekanan darah, dan usia.

### 8. Analisis Deret Waktu

- **Trend:** *Contoh:* penjualan smartphone yang terus naik dari tahun ke tahun secara umum.
- **Seasonality:** *Contoh:* penjualan payung yang selalu naik tiap musim hujan, berulang tiap tahun.
- **Stasioneritas:** *Contoh:* harga saham mentah biasanya non-stasioner (trennya naik terus/turun terus), tapi *return* harian saham (persentase perubahan) cenderung lebih stasioner (berfluktuasi di sekitar nilai tetap).
- **Autokorelasi:** *Contoh:* suhu hari ini sangat berkorelasi dengan suhu kemarin (lag 1) — dipakai untuk menentukan berapa banyak "history" yang relevan untuk peramalan.
- **ARIMA:** *Contoh:* meramalkan permintaan listrik bulan depan berdasarkan pola historis 5 tahun terakhir.
- **Exponential Smoothing:** *Contoh:* peramalan stok gudang yang memberi bobot lebih besar pada penjualan minggu-minggu terakhir dibanding data lama.

### 9. Statistik Bayesian

*Contoh menyeluruh:* seorang dokter punya **prior** keyakinan bahwa 5% pasien dengan gejala tertentu punya penyakit langka X (berdasarkan pengalaman/literatur). Setelah pasien menjalani tes dengan hasil tertentu (**likelihood** — seberapa mungkin hasil tes itu muncul jika pasien benar sakit vs sehat), dokter memperbarui keyakinannya menjadi **posterior**: misal naik jadi 40% kemungkinan sakit. Proses update keyakinan berdasarkan bukti baru inilah inti pendekatan Bayesian — berbeda dari pendekatan frequentist yang tidak memasukkan keyakinan awal (prior) secara eksplisit.

- **Credible interval:** *Contoh:* "ada 95% peluang rata-rata sebenarnya berada di antara 60-70" — ini interpretasi langsung yang lebih intuitif dibanding confidence interval frequentist.
- **Bayes Factor:** *Contoh:* membandingkan seberapa kuat data mendukung "obat baru lebih efektif" dibanding "obat baru sama saja dengan obat lama" — Bayes Factor 10 berarti data 10x lebih mendukung hipotesis pertama.

### 10. Desain Eksperimen

- **RCT:** *Contoh:* uji klinis vaksin — peserta diacak masuk kelompok vaksin vs plasebo, agar perbedaan hasil kesehatan bisa disimpulkan disebabkan vaksin, bukan faktor lain.
- **Factorial design:** *Contoh:* menguji efek dosis obat (rendah/tinggi) DAN waktu pemberian (pagi/malam) sekaligus dalam satu eksperimen — bisa mendeteksi apakah efek dosis berbeda tergantung waktu pemberian (efek interaksi).
- **Blocking:** *Contoh:* eksperimen pertanian yang mengelompokkan petak tanah berdasarkan kesuburan sebelum mengacak jenis pupuk — mengurangi noise dari variasi kesuburan tanah yang bukan jadi fokus penelitian.
- **A/B Testing:** *Contoh:* perusahaan e-commerce menguji tombol "Beli Sekarang" warna merah vs hijau ke dua kelompok pengguna acak, mengukur mana yang menghasilkan lebih banyak klik.
- **Power analysis:** *Contoh:* sebelum eksperimen dijalankan, dihitung dulu perlu minimal berapa peserta agar mampu mendeteksi perbedaan efek 5% dengan power 80% — mencegah eksperimen yang "sia-sia" karena sampel terlalu kecil.

---

## BAGIAN IV — TOPIK SPESIALIS (Advanced–Master)

### 11. Generalized Linear Models (GLM)
*Contoh:* rumah sakit ingin memodelkan jumlah kunjungan pasien ke UGD per hari (data hitungan, bukan kontinu) — pakai Poisson regression (salah satu bentuk GLM), bukan regresi linear biasa yang mengasumsikan data kontinu dan bisa negatif (padahal jumlah kunjungan tidak mungkin negatif).

### 12. Model Campuran & Data Bertingkat
*Contoh:* penelitian efektivitas metode belajar pada 500 siswa dari 20 sekolah berbeda. Siswa dalam sekolah yang sama cenderung lebih mirip satu sama lain (guru sama, fasilitas sama) dibanding siswa dari sekolah berbeda. Mixed-effects model memisahkan efek metode belajar (fixed effect, berlaku umum) dari variasi antar sekolah (random effect, spesifik tiap sekolah) — kalau diabaikan, hasil bisa salah menyimpulkan signifikansi.

### 13. Metode Resampling
- **Bootstrap:** *Contoh:* dari satu sampel 50 data gaji karyawan, ambil 1000 resample (dengan pengembalian) dari 50 data itu, hitung median tiap resample → dari 1000 median tersebut, kita bisa menaksir confidence interval median tanpa perlu rumus matematis rumit atau asumsi distribusi.
- **Permutation test:** *Contoh:* menguji apakah kampanye marketing A menghasilkan penjualan lebih tinggi dari kampanye B, dengan cara mengacak label "A"/"B" pada data penjualan ribuan kali dan melihat seberapa sering perbedaan hasil acakan sebesar atau lebih besar dari perbedaan asli.

### 14. Survival Analysis
*Contoh:* penelitian onkologi mengikuti 200 pasien kanker selama 5 tahun. Sebagian meninggal (event teramati), sebagian masih hidup di akhir studi (**censored** — belum tahu kapan mereka akan meninggal), sebagian pindah kota dan hilang kontak (juga censored). Kaplan-Meier dipakai untuk memplot kurva survival dari waktu ke waktu, dan Cox Proportional Hazards dipakai untuk melihat apakah jenis terapi tertentu menurunkan risiko kematian, sambil menangani data yang censored ini dengan benar (bukan sekadar dibuang).

### 15. Statistik Spasial
*Contoh:* pemetaan kasus demam berdarah di suatu kota — apakah kasus mengelompok di area tertentu (positive spatial autocorrelation, misal dekat genangan air) atau tersebar acak? Moran's I dipakai untuk mengukur ini secara formal, bukan sekadar "kelihatannya mengelompok" di peta.

### 16. Regresi & Model Non-Parametrik Lanjut
*Contoh:* hubungan antara usia dan pendapatan biasanya tidak linear (naik saat muda, plateau di usia menengah, turun mendekati pensiun) — LOESS dipakai untuk membuat kurva smoothing yang mengikuti pola data apa adanya tanpa memaksakan bentuk garis lurus atau kuadratik.

### 17. Teori Statistik Matematis
*Contoh Fisher Information:* dalam menaksir rata-rata populasi dari data normal, semakin besar Fisher Information (biasanya karena n besar atau variance kecil), semakin presisi (variance kecil) taksiran mean yang bisa didapat — konsep ini yang mendasari kenapa "makin banyak data, makin presisi" secara matematis, bukan cuma intuisi.
*Contoh KL Divergence:* dipakai untuk mengukur seberapa jauh distribusi prediksi model machine learning dari distribusi sebenarnya — dasar dari loss function seperti cross-entropy yang dipakai melatih model klasifikasi.

### 18. Statistik untuk Data Khusus
- **Ordinal regression:** *Contoh:* memodelkan rating kepuasan pelanggan (1-5 bintang) berdasarkan waktu pengiriman dan kualitas produk — beda dari regresi linear biasa karena jarak antar rating (1 ke 2 vs 4 ke 5) belum tentu setara secara psikologis.
- **Multiple imputation:** *Contoh:* survei kesehatan dengan 15% data pendapatan hilang (responden enggan menjawab) — daripada membuang seluruh baris data tersebut (kehilangan informasi berharga), multiple imputation mengisi nilai hilang berdasarkan pola dari variabel lain yang tersedia, dilakukan berkali-kali untuk menangkap ketidakpastian.

### 19. Metodologi & Etika Statistik
*Contoh multiple comparison:* peneliti menguji 20 kemungkinan efek obat terhadap 20 gejala berbeda sekaligus tanpa koreksi — pada α=0.05, secara peluang murni sekitar 1 dari 20 uji akan "signifikan" meski sebenarnya tidak ada efek nyata (false positive). Bonferroni correction menurunkan ambang α per uji (misal jadi 0.05/20=0.0025) agar peluang error keseluruhan tetap terkendali.
*Contoh p-hacking:* peneliti mencoba berbagai kombinasi variabel kontrol sampai menemukan satu kombinasi yang menghasilkan p<0.05, lalu hanya melaporkan itu — praktik ini merusak validitas kesimpulan meski secara teknis "prosedur" uji hipotesisnya benar.

### 20. Causal Inference
*Contoh confounding:* penelitian observasional menemukan orang yang minum kopi punya risiko penyakit jantung lebih tinggi. Tapi perokok cenderung juga peminum kopi berat (confounding oleh kebiasaan merokok) — tanpa mengontrol variabel ini, kesimpulan "kopi menyebabkan penyakit jantung" bisa keliru.
*Contoh propensity score matching:* menaksir efek program beasiswa terhadap nilai akademik tanpa RCT (karena tidak etis mengacak siapa dapat beasiswa) — mencocokkan penerima beasiswa dengan non-penerima yang punya karakteristik latar belakang mirip (nilai sebelum beasiswa, ekonomi keluarga, dll), untuk meniru kondisi eksperimen semu.
*Contoh instrumental variable:* menaksir efek pendidikan terhadap gaji, padahal keduanya sama-sama dipengaruhi kemampuan bawaan (ability bias) — peneliti memakai variabel instrumen seperti "jarak rumah ke sekolah terdekat" yang memengaruhi pendidikan tapi tidak memengaruhi gaji secara langsung, untuk mengisolasi efek kausal pendidikan yang sebenarnya.

---

## Dua Paradigma Besar

| Aspek | Frequentist | Bayesian |
|---|---|---|
| Definisi probabilitas | Frekuensi jangka panjang dari kejadian berulang | Derajat kepercayaan subjektif |
| Parameter populasi | Dianggap tetap tapi tidak diketahui | Dianggap sebagai variabel random dengan distribusi |
| Output inferensi | p-value, confidence interval | Posterior distribution, credible interval |
| Kebutuhan data | Tidak butuh prior | Butuh prior (bisa jadi kelebihan atau kelemahan) |
| Tools Python | scipy.stats, statsmodels | PyMC, ArviZ |

---

## Cara Menavigasi Peta Ini untuk Belajar

**Level Basic** (fondasi wajib, urutan disarankan)
1. Statistik deskriptif → dasar untuk memahami data
2. Probabilitas → dasar matematis untuk semua yang berikutnya
3. Sampling & CLT → jembatan antara data sampel dan populasi

**Level Intermediate**
4. Estimasi & uji hipotesis → inti statistik inferensial klasik
5. Korelasi & regresi (termasuk regresi logistik) → paling banyak dipakai di dunia nyata/data science

**Level Advanced**
6. Statistik multivariat, time series, Bayesian, desain eksperimen
7. GLM, model campuran, metode resampling (bootstrap, permutation test)

**Level Master** (spesialisasi, pilih sesuai bidang)
8. Survival analysis (biostatistik/kesehatan), statistik spasial (geografi/lingkungan), causal inference (ekonometrika/kebijakan/riset sosial), teori statistik matematis (jalur akademis/riset)
9. Metodologi & etika statistik (multiple comparison, p-hacking, reproducibility) — penting di jenjang manapun begitu mulai publikasi/pengambilan keputusan berbasis data

Kalau mau, saya bisa bedah salah satu bagian ini jauh lebih dalam (misal dengan notasi matematis lengkap atau implementasi Python untuk tiap contoh).
