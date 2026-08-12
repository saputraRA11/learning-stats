# W07 — Hypothesis Testing

## World goal

Mampu merancang, memilih, menjalankan, dan mengkritik hypothesis test sebagai bagian dari evidence—bukan mesin penentu kebenaran.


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
| TEST-001 | ANCHOR | Null, alternative, test statistic | Menerjemahkan klaim menjadi prosedur pengujian | EST-001, EST-002 |
| TEST-002 | ANCHOR | Null distribution, rejection region, p-value | Menginterpretasikan extremeness di bawah H0 | TEST-001 |
| TEST-003 | ANCHOR | Type I, Type II errors, power | Menilai trade-off keputusan dan kemampuan deteksi | TEST-002 |
| TEST-004 | ANCHOR | Effect size and practical significance | Memisahkan magnitude dari statistical compatibility | THINK-008, TEST-002 |
| TEST-005 | MAIN | One/two-sided and directional tests | Menentukan arah berdasarkan pertanyaan sebelum data | TEST-001 |
| TEST-006 | MAIN | One-sample and two-sample t procedures | Menguji mean dengan variance terestimasi | DIST-017, EST-011 |
| TEST-007 | MAIN | Welch and paired designs | Menangani unequal variance dan dependent pairs | TEST-006 |
| TEST-008 | MAIN | Proportion tests and exact binomial | Menguji binary rates dengan approximation atau exact method | DIST-003, TEST-002 |
| TEST-009 | MAIN | Chi-square goodness-of-fit and independence | Menguji categorical counts dan association | DIST-018, TEST-002 |
| TEST-010 | MAIN | Fisher's exact test | Menguji tabel kecil dengan conditional exact inference | TEST-009 |
| TEST-011 | ANCHOR | ANOVA and omnibus testing | Membandingkan beberapa group means dengan error control | DIST-019, TEST-002 |
| TEST-012 | MAIN | Post-hoc comparisons and contrasts | Menjawab perbandingan spesifik setelah/bersama omnibus test | TEST-011 |
| TEST-013 | MAIN | Rank and nonparametric tests | Menguji distributional/rank hypotheses tanpa asumsi parametrik tertentu | PROB-009, TEST-001 |
| TEST-014 | MAIN | Permutation and randomization tests | Membangun null distribution dari exchangeability/randomization | TEST-001, PROB-005 |
| TEST-015 | ANCHOR | Multiple testing: FWER and FDR | Mengendalikan false discoveries pada banyak pertanyaan | TEST-002, TEST-003 |
| TEST-016 | MAIN | Equivalence and non-inferiority | Menguji apakah efek cukup dekat dengan batas praktis | TEST-004 |
| TEST-017 | MAIN | Power and sample-size analysis | Merencanakan kemampuan deteksi sebelum studi | TEST-003, TEST-004 |
| TEST-018 | ADV | Sequential testing and optional stopping | Mengelola repeated looks tanpa inflasi error | TEST-003 |
| TEST-019 | MAIN | Distribution goodness-of-fit tests | Menggunakan KS, Anderson–Darling, Shapiro–Wilk, dan graphical checks sesuai null | TEST-002, DIST-001 |
| TEST-020 | MAIN | Variance and scale tests | Membandingkan variability melalui chi-square, F, Levene, atau robust alternatives | DIST-018, DIST-019, TEST-002 |
| TEST-021 | MAIN | Paired categorical tests | Menguji perubahan binary/matched outcomes melalui McNemar atau exact variants | TEST-010, EXP-005 |
| TEST-022 | ADV | Stratified categorical association | Menggunakan Cochran–Mantel–Haenszel untuk association across strata | TEST-009, SAMP-006 |
| TEST-023 | MAIN | Sign, Friedman, and repeated-rank tests | Menangani one-sample/paired/repeated ordinal comparisons secara eksplisit | TEST-013, EXP-005 |

## Core learning requirement for active concepts

Test yang dipilih harus dipelajari melalui estimand/hypothesis, statistic, null distribution, assumptions, effect size, uncertainty, power, dan alternative. Jangan memilih test hanya dari hasil normality test.

## Practice menu — choose one at a time

- Hitung satu t-test dan chi-square test secara manual.
- Simulasikan p-value di bawah H0 dan H1.
- Simulasikan Type I error, power, dan optional stopping.
- Pilih test untuk 20 skenario tanpa nama metode.
- Bandingkan parametric, rank, dan permutation approaches.
- Demonstrasikan multiple-testing problem dan FDR control.

## Boss quest — Inference Audit

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan laporan dengan beberapa p-values. Audit estimand, design, assumptions, effect sizes, multiplicity, power, dan interpretasi. Jalankan analisis alternatif dan tulis keputusan yang defensible.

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
