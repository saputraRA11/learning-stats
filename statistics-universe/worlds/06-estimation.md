# W06 — Statistical Estimation

## World goal

Mampu membangun, membandingkan, dan menginterpretasikan estimator beserta uncertainty dan sifat finite/asymptotic-nya.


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
| EST-001 | ANCHOR | Estimand, estimator, estimate | Memisahkan target, aturan estimasi, dan hasil numerik | THINK-003, SAMP-009 |
| EST-002 | ANCHOR | Sampling distribution | Menjelaskan variability estimator pada repeated samples | SAMP-009 |
| EST-003 | ANCHOR | Bias, variance, MSE | Membandingkan estimator melalui error decomposition | EST-002, PROB-011 |
| EST-004 | MAIN | Consistency and asymptotic normality | Menilai perilaku estimator ketika n meningkat | PROB-015, PROB-016 |
| EST-005 | ADV | Sufficiency and completeness | Menilai ringkasan data yang mempertahankan informasi parameter | EST-001, PROB-012 |
| EST-006 | MAIN | Efficiency and relative efficiency | Membandingkan precision antar-estimator | EST-003 |
| EST-007 | ANCHOR | Likelihood | Memandang data sebagai fungsi informasi tentang parameter | DIST-001, EST-001 |
| EST-008 | ANCHOR | Maximum likelihood estimation | Menemukan parameter yang memaksimalkan likelihood | EST-007 |
| EST-009 | MAIN | Method of moments | Menyamakan sample moments dengan theoretical moments | PROB-010, EST-001 |
| EST-010 | ANCHOR | Standard error | Mengukur estimated sampling variability | EST-002 |
| EST-011 | ANCHOR | Confidence intervals | Mengonstruksi prosedur interval dengan coverage tertentu | EST-010 |
| EST-012 | MAIN | Prediction intervals | Membedakan uncertainty parameter dan observasi baru | EST-011 |
| EST-013 | MAIN | Bootstrap estimation and intervals | Mengestimasi sampling behaviour melalui resampling | EST-002 |
| EST-014 | ADV | Fisher information and Cramér–Rao bound | Menghubungkan likelihood dengan batas precision | EST-007, EST-006 |
| EST-015 | ADV | Delta method | Mengaproksimasi uncertainty fungsi estimator | EST-004 |
| EST-016 | ANCHOR | Identifiability and sensitivity | Memastikan parameter dapat dipelajari dari data dan asumsi | THINK-010, EST-001 |
| EST-017 | MAIN | Pivotal quantities | Membangun exact intervals/tests dari distribution bebas parameter | EST-002, DIST-017 |
| EST-018 | ADV | Profile likelihood and nuisance parameters | Membuat inference target sambil mengelola parameter pengganggu | EST-007, EST-008 |
| EST-019 | ADV | Simultaneous and tolerance intervals | Membedakan uncertainty banyak targets dari coverage population values | EST-011, TEST-015 |

## Core learning requirement for active concepts

Node jangkar wajib memiliki manual estimator, repeated-sampling simulation, uncertainty calculation, dan interpretation audit. Estimator comparison harus menggunakan bias, variance, dan MSE bersama-sama.

## Practice menu — choose one at a time

- Bandingkan beberapa estimator mean atau proportion melalui simulation.
- Turunkan MLE untuk Bernoulli dan satu model kontinu sederhana.
- Bandingkan MLE dan method of moments.
- Simulasikan coverage beberapa confidence intervals.
- Bedakan confidence dan prediction interval melalui data baru.
- Buat contoh non-identifiable model.

## Boss quest — Estimator Tournament

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Pilih estimator untuk beberapa DGP dan sample sizes. Nilai bias, variance, MSE, coverage, robustness, dan interpretability; pilih pemenang bersyarat, bukan universal.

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
