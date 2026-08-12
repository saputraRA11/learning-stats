# W05 — Sampling and Surveys

## World goal

Mampu merancang dan mengevaluasi proses sampling yang menghubungkan observed sample dengan target population.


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
| SAMP-001 | ANCHOR | Target population and sampling frame | Menilai coverage antara populasi target dan daftar sampling | THINK-002, DATA-015 |
| SAMP-002 | ANCHOR | Probability versus nonprobability sampling | Menentukan dasar generalisasi dan selection mechanism | SAMP-001 |
| SAMP-003 | ANCHOR | Simple random sampling | Memahami equal-probability selection dan sampling variance | PROB-005, SAMP-002 |
| SAMP-004 | MAIN | Sampling with/without replacement and FPC | Menyesuaikan dependence dan finite population | SAMP-003, DIST-006 |
| SAMP-005 | MAIN | Systematic sampling | Mendesain interval selection dan mendeteksi periodicity risk | SAMP-003 |
| SAMP-006 | ANCHOR | Stratified sampling | Meningkatkan representasi dan precision melalui strata | SAMP-003 |
| SAMP-007 | ANCHOR | Cluster and multistage sampling | Mengelola biaya dan intracluster dependence | SAMP-003 |
| SAMP-008 | ADV | PPS and unequal-probability sampling | Menggunakan inclusion probabilities tidak sama | SAMP-007 |
| SAMP-009 | ANCHOR | Sampling distribution and standard error | Menghubungkan repeated samples dengan uncertainty estimator | PROB-015, PROB-016 |
| SAMP-010 | MAIN | Survey weights and calibration | Mengoreksi unequal selection dan population margins | SAMP-006, SAMP-008 |
| SAMP-011 | MAIN | Design effect and effective sample size | Mengukur konsekuensi complex design terhadap precision | SAMP-007, SAMP-009 |
| SAMP-012 | ANCHOR | Coverage, nonresponse, response bias | Menilai nonsampling error yang tidak hilang dengan n besar | SAMP-001, DATA-015 |
| SAMP-013 | MAIN | Sample-size and precision planning | Menentukan n dari uncertainty dan design | SAMP-009 |
| SAMP-014 | ADV | Post-stratification and raking | Menyesuaikan sample ke auxiliary margins | SAMP-010 |
| SAMP-015 | MAIN | Generalizability and transportability | Membatasi klaim dari sample ke target population | SAMP-001, SAMP-012 |
| SAMP-016 | MAIN | Questionnaire sampling and field operations | Menghubungkan instrument, contact protocol, callbacks, dan quality control | DATA-018, SAMP-012 |
| SAMP-017 | ADV | Two-phase and double sampling | Menggunakan auxiliary information dari phase awal untuk efisiensi | SAMP-003, SAMP-008 |
| SAMP-018 | ADV | Ratio, regression, and Horvitz–Thompson estimators | Mengestimasi population quantities di bawah unequal designs | SAMP-008, EST-001 |
| SAMP-019 | ADV | Paradata and responsive survey design | Menggunakan process data untuk memonitor dan menyesuaikan collection | SAMP-012, DATA-016 |

## Core learning requirement for active concepts

Design yang dipilih harus memiliki inclusion mechanism, estimator, variance intuition, cost trade-off, dan bias risk. Bandingkan hasil naive dengan design-aware analysis.

## Practice menu — choose one at a time

- Desain SRS, stratified, dan cluster samples untuk populasi yang sama.
- Simulasikan sampling distribution dan standard error.
- Tunjukkan design effect akibat clustering.
- Buat dan gunakan survey weights sederhana.
- Analisis nonresponse scenario yang tidak diperbaiki dengan sample besar.
- Rancang sample size berdasarkan target precision.

## Boss quest — National Survey Design

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Rancang survey untuk populasi luas dengan batas biaya. Tentukan frame, design, strata/cluster, weights, nonresponse strategy, precision target, serta batas generalisasi.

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
