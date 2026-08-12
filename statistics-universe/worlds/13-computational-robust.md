# W13 — Computational, Nonparametric and Robust Statistics

## World goal

Mampu melakukan inference dan modelling ketika analytic formulas atau standard assumptions tidak cukup, serta menilai robustness terhadap contamination dan specification.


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
| COMP-001 | ANCHOR | Monte Carlo simulation | Mengaproksimasi quantities melalui repeated random draws | PROB-008, PROB-015 |
| COMP-002 | ANCHOR | Bootstrap principle | Mengaproksimasi sampling distribution dari empirical distribution | EST-002, EST-013 |
| COMP-003 | MAIN | Percentile, basic, BCa bootstrap intervals | Memilih interval bootstrap dan memahami keterbatasannya | COMP-002, EST-011 |
| COMP-004 | ANCHOR | Permutation and randomization inference | Membentuk reference distribution dari exchangeability/design | TEST-014 |
| COMP-005 | MAIN | Jackknife and influence approximation | Menilai leave-one-out sensitivity dan bias | EST-003 |
| COMP-006 | MAIN | Numerical optimization | Menemukan estimator ketika closed form tidak tersedia | EST-008 |
| COMP-007 | MAIN | EM algorithm | Mengestimasi latent/missing structure melalui iterative expectation/maximization | COMP-006, DATA-011 |
| ROB-001 | ANCHOR | Robustness, contamination, breakdown | Mengukur ketahanan estimator terhadap data contamination | DESC-011, EST-003 |
| ROB-002 | MAIN | Robust location and scale | Menggunakan median, MAD, trimmed, dan Winsorized summaries | ROB-001 |
| ROB-003 | MAIN | M-estimators and robust regression | Mengurangi pengaruh residual ekstrem melalui loss/weights | LM-013, ROB-001 |
| NP-001 | ANCHOR | Empirical distribution and ranks | Membangun inference minimal-assumption dari order/data | DESC-001, DESC-006 |
| NP-002 | MAIN | Kernel density estimation | Mengestimasi density tanpa parametric family | PROB-009 |
| NP-003 | MAIN | Kernel/local regression and LOESS | Mengestimasi conditional trend fleksibel | LM-008 |
| NP-004 | ADV | Smoothing parameter and bias-variance | Memilih kompleksitas smoother | NP-002, NP-003 |
| MISS-001 | ANCHOR | Complete-case, weighting, imputation | Membandingkan strategies berdasarkan missing mechanism | DATA-011, EST-001 |
| MISS-002 | MAIN | Multiple imputation and Rubin's rules | Mempropagasi uncertainty dari missing values | MISS-001, COMP-007 |
| COMP-008 | MAIN | Random-number generation and reproducibility | Menghasilkan pseudo-random draws, seeds, dan independent streams secara benar | COMP-001, DIST-001 |
| COMP-009 | ADV | Importance sampling and variance reduction | Mengestimasi rare/intractable integrals secara lebih efisien | COMP-001, PROB-010 |
| COMP-010 | ADV | Numerical integration and automatic differentiation | Menghitung integrals/gradients untuk likelihood dan Bayesian models | COMP-006, EST-007 |
| ROB-004 | ADV | Influence functions and sensitivity curves | Menghubungkan infinitesimal contamination dengan estimator robustness | ROB-001, COMP-005 |
| MISS-003 | ADV | MNAR selection and pattern-mixture sensitivity | Membuat sensitivity analysis ketika missingness tidak ignorable | DATA-011, MISS-002 |

## Core learning requirement for active concepts

Node resampling wajib dibandingkan dengan analytic result dan diuji pada sample kecil/skewed/dependent. Robust methods wajib diuji pada contamination ladder. Missing methods wajib dikaitkan dengan MCAR/MAR/MNAR.

## Practice menu — choose one at a time

- Bangun Monte Carlo estimator dan ukur simulation error.
- Bootstrap mean, median, dan regression coefficient.
- Bandingkan permutation dan parametric inference.
- Buat contamination ladder dan bandingkan classical/robust estimates.
- Pilih bandwidth KDE/LOESS dan tunjukkan bias-variance trade-off.
- Simulasikan missing mechanisms dan bandingkan deletion/imputation.

## Boss quest — Assumptions Under Attack

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Pilih satu dataset dan satu primary imperfection—misalnya skewness, outlier, atau missingness. Bandingkan classical baseline dengan satu robust/resampling alternative dan satu diagnostic.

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
