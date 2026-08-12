# W00 — Statistical Thinking

## World goal

Mampu mengubah masalah nyata menjadi pertanyaan statistik, membedakan jenis klaim, menentukan estimand, dan memahami peran uncertainty sebelum memilih metode.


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
| THINK-001 | ANCHOR | Statistical problem formulation | Mengubah kebutuhan nyata menjadi pertanyaan yang dapat dianalisis | — |
| THINK-002 | ANCHOR | Population, sample, unit, variable | Mendefinisikan siapa/apa yang dipelajari dan diukur | THINK-001 |
| THINK-003 | ANCHOR | Parameter, statistic, estimand | Memisahkan target ilmiah dari ringkasan sampel | THINK-002 |
| THINK-004 | MAIN | Description, inference, prediction, causation | Mengklasifikasikan tujuan analisis dan batas klaim | THINK-001 |
| THINK-005 | MAIN | Variability, randomness, uncertainty | Menjelaskan mengapa hasil data tidak identik dengan kebenaran populasi | THINK-002 |
| THINK-006 | ANCHOR | Data-generating process | Menelusuri proses yang menghasilkan observasi dan bias | THINK-002 |
| THINK-007 | MAIN | Association versus causation | Mencegah interpretasi hubungan sebagai efek intervensi | THINK-004 |
| THINK-008 | MAIN | Statistical versus practical significance | Memisahkan evidence statistik dari pentingnya efek | THINK-003 |
| THINK-009 | MAIN | Bias, variance, noise, and error | Membedakan sumber kesalahan sistematis dan acak | THINK-005 |
| THINK-010 | ADV | Identifiability | Menentukan apakah target dapat dipelajari dari data dan asumsi | THINK-003, THINK-006 |
| THINK-011 | MAIN | Model as approximation | Memperlakukan model sebagai representasi terbatas, bukan realitas | THINK-006 |
| THINK-012 | MAIN | Reproducibility and auditability | Membuat reasoning dan hasil dapat diperiksa ulang | THINK-001 |
| THINK-013 | MAIN | Frequentist, Bayesian, likelihood, and algorithmic perspectives | Membedakan pertanyaan, parameter, uncertainty, dan output tiap paradigma | THINK-003, THINK-011 |

## Core learning requirement for active concepts

Untuk konsep yang aktif pada case ini: buat concept card, satu counterexample, satu application example, dan closed-note explanation. Untuk node `ANCHOR`, tambahkan unseen-problem assessment dan hubungan dengan sedikitnya dua node lain.

## Practice menu — choose one at a time

- Klasifikasikan 20 pertanyaan sebagai descriptive, inferential, predictive, atau causal.
- Ubah satu pertanyaan kabur menjadi population, unit, outcome, exposure/predictor, dan estimand.
- Gambarkan data-generating process untuk tiga dataset nyata.
- Temukan kasus ketika hasil statistically significant tidak practically significant.
- Kritik satu laporan yang mencampur association dan causation.

## Boss quest — Question Before Calculation

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan satu dataset dengan case question yang ambigu. Hasilkan question charter berisi population, unit, estimand, jenis klaim, data-generating process, sumber uncertainty, dan pertanyaan yang tidak dapat dijawab.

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
