# W11 — Experimental Design and A/B Testing

## World goal

Mampu merancang eksperimen yang mengidentifikasi treatment effect sebelum data dikumpulkan serta menganalisisnya sesuai unit randomization.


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
| EXP-001 | ANCHOR | Experimental unit, treatment, outcome | Menentukan unit intervensi, pengukuran, dan estimand | THINK-003, DATA-001 |
| EXP-002 | ANCHOR | Randomization and exchangeability | Membentuk comparable treatment groups secara probabilistik | PROB-005, EXP-001 |
| EXP-003 | MAIN | Control, replication, local control | Memisahkan treatment signal dari noise | EXP-002 |
| EXP-004 | ANCHOR | Completely randomized and blocked designs | Memilih assignment dan mengurangi variance melalui blocks | EXP-002, SAMP-006 |
| EXP-005 | MAIN | Matched-pair and repeated-measures designs | Menggunakan within-unit comparison dengan dependence benar | TEST-007, EXP-004 |
| EXP-006 | ANCHOR | Factorial designs and interactions | Mengestimasi main dan interaction effects efisien | LM-007, EXP-004 |
| EXP-007 | ADV | Fractional factorial and response surface | Mengeksplorasi banyak factors dengan run terbatas | EXP-006 |
| EXP-008 | MAIN | Latin square and crossover designs | Mengendalikan blocking dimensions atau treatment sequence | EXP-004 |
| EXP-009 | ANCHOR | Power, MDE, sample size | Merencanakan precision dan detection capability | TEST-017, EXP-001 |
| EXP-010 | ANCHOR | A/B test metrics and guardrails | Mendefinisikan primary, secondary, dan harm metrics sebelum test | THINK-008, EXP-001 |
| EXP-011 | MAIN | Unit of randomization versus analysis | Menghindari unit mismatch dan underestimated SE | EXP-002, SAMP-007 |
| EXP-012 | MAIN | Sample-ratio mismatch and instrumentation | Mendeteksi kegagalan assignment atau logging | EXP-002, DATA-016 |
| EXP-013 | MAIN | Multiple variants, metrics, and peeking | Mengontrol multiplicity dan repeated looks | TEST-015, TEST-018 |
| EXP-014 | ADV | Sequential and adaptive experiments | Mengubah stopping/allocation dengan valid inference | TEST-018 |
| EXP-015 | ANCHOR | ITT, noncompliance, attrition | Mempertahankan estimand randomization dan menilai missing outcomes | EXP-002, DATA-011 |
| EXP-016 | MAIN | Interference, spillover, cluster randomization | Menangani treatment satu unit memengaruhi unit lain | SAMP-007, EXP-011 |
| EXP-017 | MAIN | Internal and external validity | Memisahkan validitas causal internal dari transportability | SAMP-015, EXP-002 |
| EXP-018 | ADV | Split-plot, nested, and incomplete-block designs | Menangani restrictions on randomization dan hierarchical factors | EXP-004, EXP-006 |
| EXP-019 | ADV | Optimal designs | Memilih design points melalui information criteria ketika standard designs tidak efisien | EXP-006, EST-014 |
| EXP-020 | MAIN | Calibration and measurement-system experiments | Memisahkan repeatability, reproducibility, bias, dan calibration uncertainty | DATA-009, EXP-004 |

## Core learning requirement for active concepts

Design yang dipilih harus ditulis sebelum outcome dilihat dan memuat estimand, assignment, unit, power, analysis plan, threats, dan stopping rule.

## Practice menu — choose one at a time

- Rancang randomized, blocked, paired, dan factorial experiments.
- Simulasikan randomization dan covariate balance.
- Hitung power/MDE untuk beberapa baseline rates.
- Buat contoh unit mismatch dan pseudoreplication.
- Simulasikan peeking dan multiple-metric false positives.
- Audit SRM, attrition, noncompliance, dan interference.

## Boss quest — Pre-analysis Experiment Protocol

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Rancang eksperimen produk atau kebijakan lengkap sebelum data tersedia: hypothesis, estimand, units, randomization, metrics, MDE, sample size, analysis, diagnostics, stopping, dan validity threats.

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
