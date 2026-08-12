# W15 — Multivariate and Latent-Variable Statistics

## World goal

Mampu menganalisis joint structure banyak variabel, mereduksi dimensi, menemukan latent structure, dan membedakan exploration dari confirmation.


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
| MULTI-001 | ANCHOR | Mean vector and covariance matrix | Merepresentasikan pusat dan dependence multivariat | PROB-012, ASSOC-001 |
| MULTI-002 | MAIN | Multivariate normal distribution | Memahami joint Gaussian geometry dan conditional distributions | DIST-020, MULTI-001 |
| MULTI-003 | MAIN | Mahalanobis distance and multivariate outliers | Mengukur jarak dengan covariance structure | MULTI-001, DATA-014 |
| MULTI-004 | MAIN | Hotelling's T² | Memperluas mean comparison ke vector outcomes | TEST-006, MULTI-002 |
| MULTI-005 | MAIN | MANOVA | Menguji group differences pada beberapa outcomes | TEST-011, MULTI-002 |
| MULTI-006 | ANCHOR | PCA | Mereduksi dimensi melalui variance-maximizing components | MULTI-001 |
| MULTI-007 | ANCHOR | Exploratory factor analysis | Mengestimasi latent factors dari shared covariance | MULTI-001 |
| MULTI-008 | MAIN | Confirmatory factor analysis | Menguji measurement structure yang ditentukan sebelumnya | MULTI-007, DATA-008 |
| MULTI-009 | MAIN | Reliability and measurement invariance | Menilai konsistensi scale dan comparability antar-group | DATA-009, MULTI-008 |
| MULTI-010 | ANCHOR | Cluster analysis | Menemukan grouping tanpa labels dan menilai stability | DESC-010 |
| MULTI-011 | MAIN | Discriminant analysis | Mengklasifikasikan groups dari distributional separation | MULTI-002 |
| MULTI-012 | ADV | Canonical correlation | Menghubungkan dua sets of variables | MULTI-001 |
| MULTI-013 | MAIN | Multidimensional scaling | Merepresentasikan dissimilarity dalam ruang berdimensi rendah | MULTI-001 |
| MULTI-014 | ADV | Correspondence analysis | Mengeksplorasi structure tabel kategorikal | ASSOC-005 |
| MULTI-015 | ADV | Structural equation models | Menggabungkan measurement dan structural relations | MULTI-008, LM-005 |
| MULTI-016 | ADV | Latent class and mixture models | Menemukan unobserved subpopulations secara probabilistik | DIST-021, EST-008 |
| MULTI-017 | MAIN | LDA and QDA | Membandingkan shared versus class-specific covariance classification | MULTI-002, MULTI-011 |
| MULTI-018 | ADV | Covariance regularization | Menstabilkan covariance estimation ketika dimension tinggi | MULTI-001, SL-010 |
| MULTI-019 | ADV | Multiple correspondence analysis | Mereduksi structure banyak categorical variables | MULTI-014, DESC-018 |
| MULTI-020 | ADV | Missing multivariate data | Menilai consequences dan methods ketika multivariate patterns incomplete | MISS-002, MULTI-001 |

## Core learning requirement for active concepts

Node dimension reduction/latent wajib membahas scaling, identifiability, rotation, stability, dan interpretability. Clustering wajib diuji dengan alternative distance/linkage dan external validation jika tersedia.

## Practice menu — choose one at a time

- Hitung covariance matrix dan Mahalanobis distance.
- Turunkan PCA dua dimensi dan reproduksi dengan software.
- Bandingkan PCA dan factor analysis.
- Uji factor structure dan measurement invariance sederhana.
- Bandingkan clustering methods serta stability.
- Tunjukkan bagaimana scaling mengubah PCA/clustering.

## Boss quest — Hidden Structure Investigation

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan high-dimensional dataset. Tentukan apakah tujuan reduction, latent measurement, grouping, atau classification; pilih metode, uji stability/assumptions, dan cegah overinterpretation.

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
