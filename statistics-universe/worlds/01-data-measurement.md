# W01 — Data and Measurement

## World goal

Mampu menilai apakah data merepresentasikan konstruk, populasi, waktu, dan unit yang dimaksud serta menemukan ancaman kualitas dan bias sebelum analisis.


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
| DATA-001 | ANCHOR | Observation and unit of analysis | Menentukan arti satu baris dan level klaim | THINK-002 |
| DATA-002 | ANCHOR | Variable roles | Membedakan outcome, predictor, treatment, control, confounder, mediator, dan ID | DATA-001 |
| DATA-003 | MAIN | Nominal, ordinal, interval, ratio | Memahami informasi yang dipertahankan skala pengukuran | DATA-002 |
| DATA-004 | MAIN | Discrete and continuous data | Menyesuaikan representasi dengan proses pembentukan nilai | DATA-002 |
| DATA-005 | MAIN | Cross-sectional, time-series, panel, longitudinal | Mengenali struktur ketergantungan observasi | DATA-001 |
| DATA-006 | MAIN | Structured, semi-structured, unstructured | Menentukan unit ekstraksi dan pengukuran | DATA-001 |
| DATA-007 | ANCHOR | Construct and operational definition | Menghubungkan konsep abstrak dengan ukuran teramati | THINK-003 |
| DATA-008 | MAIN | Measurement validity | Menilai apakah instrumen mengukur konstruk yang dimaksud | DATA-007 |
| DATA-009 | MAIN | Reliability | Menilai konsistensi pengukuran | DATA-007 |
| DATA-010 | MAIN | Measurement error and misclassification | Menjelaskan dampak error pengukuran pada estimasi | DATA-007 |
| DATA-011 | ANCHOR | Missing data: MCAR, MAR, MNAR | Membedakan mekanisme missing dan konsekuensi analisis | THINK-006 |
| DATA-012 | MAIN | Censoring and truncation | Membedakan nilai belum teramati dari observasi yang tidak masuk sampel | DATA-001 |
| DATA-013 | MAIN | Duplicates, invalid values, inconsistent units | Menemukan pelanggaran integritas data | DATA-001 |
| DATA-014 | MAIN | Outlier, anomaly, influential observation | Menyelidiki nilai ekstrem tanpa penghapusan otomatis | DATA-003, DATA-004 |
| DATA-015 | ANCHOR | Selection, coverage, nonresponse, survivorship bias | Menilai siapa yang tidak terwakili dan dampaknya | THINK-006 |
| DATA-016 | MAIN | Data lineage and provenance | Melacak sumber, transformasi, waktu, dan versi data | THINK-012 |
| DATA-017 | MAIN | Observational, experimental, administrative, sensor data | Mengenali cara collection menentukan bias dan validitas klaim | THINK-006, DATA-001 |
| DATA-018 | MAIN | Questionnaire and instrument design | Merancang wording, response options, ordering, dan mode untuk mengurangi measurement error | DATA-007, DATA-010 |
| DATA-019 | ADV | Total survey error framework | Mengintegrasikan coverage, sampling, nonresponse, measurement, dan processing errors | DATA-010, DATA-015 |

## Core learning requirement for active concepts

Setiap konsep aktif harus memakai satu contoh valid dan satu failure case. Node measurement harus menyertakan operationalization critique; node bias harus menyertakan diagram mekanisme masuknya observasi.

## Practice menu — choose one at a time

- Buat data dictionary untuk dua dataset berbeda.
- Temukan perbedaan unit of observation dan unit of analysis.
- Audit validity dan reliability sebuah ukuran nyata.
- Buat simulasi measurement error atau misclassification.
- Analisis pola missing dan bandingkan MCAR, MAR, serta MNAR secara konseptual.
- Buat bias map untuk selection, nonresponse, dan survivorship.

## Boss quest — Data Generating Process Audit

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Audit dataset nyata dari sumber hingga tabel analisis. Tentukan construct, operational definition, units, time index, missing mechanism, measurement errors, selection mechanism, dan klaim yang masih defensible.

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
