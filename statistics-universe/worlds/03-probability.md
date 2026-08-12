# W03 — Probability

## World goal

Mampu menggunakan probability sebagai bahasa formal untuk randomness, dependence, conditioning, expectation, dan convergence.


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
| PROB-001 | ANCHOR | Sample space, event, probability axioms | Membangun model probabilitas yang konsisten | THINK-005 |
| PROB-002 | MAIN | Set operations and counting | Menghitung kejadian gabungan dan ruang hasil | PROB-001 |
| PROB-003 | MAIN | Permutations and combinations | Menghitung konfigurasi terurut dan tidak terurut | PROB-002 |
| PROB-004 | ANCHOR | Conditional probability | Memperbarui peluang setelah informasi baru | PROB-001 |
| PROB-005 | ANCHOR | Independence and conditional independence | Membedakan tidak berkaitan, tidak berkorelasi, dan independen | PROB-004 |
| PROB-006 | MAIN | Law of total probability | Memecah peluang melalui partisi | PROB-004 |
| PROB-007 | ANCHOR | Bayes' theorem and base rates | Membalik conditioning dengan prior/base rate yang benar | PROB-004, PROB-006 |
| PROB-008 | ANCHOR | Random variables | Memetakan hasil acak menjadi nilai analitis | PROB-001 |
| PROB-009 | MAIN | PMF, PDF, CDF, quantile function | Merepresentasikan distribusi diskrit dan kontinu | PROB-008 |
| PROB-010 | ANCHOR | Expectation and moments | Menghitung nilai rata-rata teoretis dan fungsi RV | PROB-009 |
| PROB-011 | ANCHOR | Variance, covariance, correlation | Mengukur variability dan co-movement populasi | PROB-010 |
| PROB-012 | MAIN | Joint, marginal, conditional distributions | Menavigasi distribusi beberapa variabel | PROB-004, PROB-009 |
| PROB-013 | MAIN | Transformations of random variables | Menurunkan distribusi fungsi dari RV | PROB-009 |
| PROB-014 | MAIN | Conditional expectation and variance | Menguraikan expectation dan variance berdasarkan informasi | PROB-010, PROB-012 |
| PROB-015 | ANCHOR | Law of Large Numbers | Menjelaskan stabilisasi rata-rata sampel | PROB-010 |
| PROB-016 | ANCHOR | Central Limit Theorem | Menjelaskan pendekatan normal untuk standardized sums | PROB-010, PROB-011 |
| PROB-017 | ADV | Modes of convergence | Membedakan almost sure, probability, distribution, dan mean-square convergence | PROB-015, PROB-016 |
| PROB-018 | MAIN | Laws of iterated expectation and total variance | Menguraikan moments melalui conditioning dan between/within variation | PROB-014 |
| PROB-019 | ADV | Markov, Chebyshev, Jensen, and concentration inequalities | Membatasi probabilities dan expectations tanpa full distribution | PROB-010, PROB-011 |
| PROB-020 | ADV | PGF, MGF, and characteristic functions | Mengodekan moments, sums, dan convergence melalui transforms | PROB-009, PROB-010 |
| PROB-021 | ANCHOR | Stochastic processes | Memahami collections of random variables indexed by time/space | PROB-012, DATA-005 |
| PROB-022 | MAIN | Markov chains | Memodelkan state transitions dengan conditional-memory structure | PROB-005, PROB-021 |
| PROB-023 | MAIN | Poisson processes | Memodelkan event arrivals dan waiting times secara kontinu | DIST-007, DIST-013, PROB-021 |
| PROB-024 | ADV | Random walks and martingale intuition | Memahami cumulative randomness dan fair-game conditional expectations | PROB-014, PROB-021 |

## Core learning requirement for active concepts

Node jangkar yang aktif harus memiliki derivasi sederhana, manual probability problem, simulation dengan ground truth, dan counterexample. Independence wajib dibandingkan dengan zero correlation.

## Practice menu — choose one at a time

- Kerjakan conditional-probability dan counting problems manual.
- Simulasikan base-rate neglect dan Bayes update.
- Verifikasi linearity of expectation dan law of total variance.
- Buat contoh zero covariance tetapi dependent.
- Simulasikan LLN pada beberapa distribusi.
- Simulasikan CLT dan kasus ketika convergence lambat.

## Boss quest — Probability Model Laboratory

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Bangun model probabilitas untuk proses nyata, tentukan events dan random variables, turunkan quantities utama, simulasikan hasil, lalu bandingkan teori dengan frekuensi empiris.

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
