# W02 — Descriptive Statistics and EDA

## World goal

Mampu merangkum, memvisualisasikan, dan mengeksplorasi data dengan ukuran yang sesuai tanpa membuat klaim inferensial atau kausal yang tidak didukung.


## Learning scope

Concept table adalah peta referensi, bukan satu assignment. Dalam satu quest:

- gunakan satu primary case question;
- aktifkan maksimal satu anchor dan dua supporting concepts;
- gunakan satu dataset atau simulation dan satu notebook;
- pilih satu item practice menu; item lain disimpan untuk review berikutnya.

Untuk konsep aktif, bangun jalur lengkap **theory → manual/simulation → Python implementation → assertion/check → diagnostic → interpretation**. Kedalaman technical lebih penting daripada jumlah metode.

## Concept nodes

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| DESC-001 | ANCHOR | Frequency and empirical distribution | Menggambarkan bagaimana nilai tersebar dalam sampel | DATA-003 |
| DESC-002 | ANCHOR | Mean, median, mode | Memilih pusat distribusi sesuai bentuk dan tujuan | DESC-001 |
| DESC-003 | MAIN | Weighted, geometric, harmonic, trimmed means | Memilih rata-rata untuk bobot, growth, rate, atau robustness | DESC-002 |
| DESC-004 | ANCHOR | Variance and standard deviation | Mengukur squared deviation dan skala penyebaran | DESC-002 |
| DESC-005 | MAIN | Range, IQR, MAD, coefficient of variation | Memilih ukuran penyebaran dan robustness | DESC-004 |
| DESC-006 | MAIN | Quantiles, percentiles, ranks | Menentukan posisi relatif observasi | DESC-001 |
| DESC-007 | MAIN | Standardization and z-score | Menyatakan nilai pada skala deviasi standar | DESC-002, DESC-004 |
| DESC-008 | MAIN | Skewness, kurtosis, tails | Mendeskripsikan asimetri dan perilaku ekor | DESC-001 |
| DESC-009 | MAIN | ECDF, histogram, density, box plot | Memilih representasi distribusi dan memahami distorsinya | DESC-001 |
| DESC-010 | ANCHOR | Univariate, bivariate, multivariate EDA | Menyusun eksplorasi dari satu hingga banyak variabel | DATA-002, DESC-001 |
| DESC-011 | MAIN | Robust descriptive statistics | Mengurangi sensitivitas terhadap kontaminasi dan outlier | DATA-014, DESC-005 |
| DESC-012 | MAIN | Transformations and re-expression | Mengubah skala untuk interpretasi, stabilitas, atau bentuk | DESC-008 |
| DESC-013 | MAIN | Grouped and conditional summaries | Membandingkan distribusi bersyarat tanpa kehilangan konteks | DESC-010 |
| DESC-014 | ANCHOR | Simpson's paradox and aggregation bias | Menemukan pembalikan atau distorsi akibat agregasi | DESC-013, THINK-007 |
| DESC-015 | ADV | Ecological and atomistic fallacy | Membatasi perpindahan klaim antarlevel analisis | DATA-001, DESC-013 |
| DESC-016 | MAIN | Visualization integrity | Membuat grafik dengan skala, encoding, dan konteks yang jujur | DESC-009 |
| DESC-017 | MAIN | Rates, ratios, proportions, indexes, growth | Memilih denominator dan transformasi yang benar untuk perbandingan | DATA-003, DESC-002 |
| DESC-018 | MAIN | Contingency tables and mosaic displays | Mendeskripsikan joint categorical distributions dan conditional proportions | DATA-003, DESC-013 |
| DESC-019 | MAIN | Uncertainty visualization | Menampilkan intervals, sampling variation, dan distribution tanpa false precision | DESC-009, THINK-005 |

## Core learning requirement for active concepts

Ukuran yang dipilih harus dihitung manual, dibandingkan dengan alternatif, dan diuji pada distribusi simetris, skewed, serta data ber-outlier. Visual yang dibuat harus disertai pertanyaan, encoding, dan failure example.

## Practice menu — choose one at a time

- Pilih satu ukuran lokasi dan satu ukuran sebaran pada dataset kecil.
- Simulasikan dampak skewness dan outlier pada pusat serta penyebaran.
- Bandingkan histogram, density, dan ECDF pada data yang sama.
- Buat satu misleading visualization lalu perbaiki.
- Buat contoh Simpson's paradox.
- Lakukan EDA pada data numerik, kategorikal, dan temporal.

## Boss quest — Descriptive Report Under Adversarial Review

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Buat laporan EDA yang kemudian diuji dengan perubahan grouping, transformasi, outlier, dan missingness. Pertahankan hanya kesimpulan yang stabil dan jelaskan yang berubah.

## Required evidence

Semua evidence berada dalam notebook yang sama:

- question, estimand/target, dan concept-selection reasoning;
- satu manual calculation atau simulation;
- satu reproducible application;
- satu assumption check dan failure/sensitivity;
- interpretation, limitation, dan reflection;
- closed-note review status.

## Unlock

World dinyatakan `Completed` setelah satu core/boss case lulus dan konsep aktif mencapai target case. Node lain tetap tersedia untuk spiral review; tidak harus diselesaikan sekaligus.
