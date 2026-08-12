# W14 — Bayesian Statistics

## World goal

Mampu membangun dan mengevaluasi Bayesian model dari prior, likelihood, posterior, computation, prediction, dan decision.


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
| BAYES-001 | ANCHOR | Bayesian probability and Bayes rule | Memperlakukan uncertainty parameter secara probabilistik | PROB-007, EST-007 |
| BAYES-002 | ANCHOR | Prior, likelihood, posterior | Menyusun posterior dari model dan prior | BAYES-001 |
| BAYES-003 | MAIN | Conjugate models | Menghitung posterior analytic untuk model dasar | DIST-003, DIST-007, DIST-011, DIST-016 |
| BAYES-004 | ANCHOR | Posterior summaries and credible intervals | Menginterpretasikan posterior uncertainty secara benar | BAYES-002 |
| BAYES-005 | ANCHOR | Prior predictive checks | Menilai implikasi prior sebelum melihat data | BAYES-002 |
| BAYES-006 | ANCHOR | Posterior predictive checks | Menilai apakah model dapat mereproduksi fitur data | BAYES-004 |
| BAYES-007 | MAIN | Prior sensitivity and weakly informative priors | Menilai dependence conclusion terhadap prior choices | BAYES-005 |
| BAYES-008 | MAIN | Bayesian decision theory and loss | Memilih action dari posterior dan consequences | BAYES-004 |
| BAYES-009 | MAIN | Bayes factors and model evidence | Membandingkan hypotheses/models dengan prior dependence | BAYES-002 |
| BAYES-010 | ANCHOR | Hierarchical Bayesian models | Melakukan partial pooling lintas groups | LM-005, BAYES-002 |
| BAYES-011 | MAIN | MCMC principle | Mengaproksimasi posterior dengan dependent samples | COMP-001, BAYES-002 |
| BAYES-012 | ADV | Gibbs, Metropolis–Hastings, HMC | Memahami trade-off samplers utama | BAYES-011 |
| BAYES-013 | ANCHOR | MCMC diagnostics | Memeriksa convergence, mixing, ESS, dan divergences | BAYES-011 |
| BAYES-014 | ANCHOR | Bayesian model criticism | Menggabungkan predictive checks, sensitivity, dan residual structure | BAYES-006, BAYES-013 |
| BAYES-015 | MAIN | LOO, WAIC, predictive comparison | Membandingkan expected out-of-sample predictive performance | BAYES-006 |
| BAYES-016 | ADV | Empirical Bayes | Mengestimasi prior/hyperparameters dari ensemble data dan memahami double use | BAYES-010, EST-008 |
| BAYES-017 | ADV | Variational inference | Mengaproksimasi posterior melalui optimization dan menilai underdispersion risk | BAYES-011, COMP-006 |
| BAYES-018 | EXPLORE | Approximate Bayesian computation | Melakukan inference berbasis simulation ketika likelihood sulit dievaluasi | BAYES-002, COMP-001 |
| BAYES-019 | ADV | Bayesian workflow and model expansion | Mengiterasi prior, fit, predictive diagnosis, comparison, dan refinement tanpa overfitting checks | BAYES-005, BAYES-014 |

## Core learning requirement for active concepts

Model yang dipilih harus memiliki prior rationale, prior predictive, posterior computation, convergence diagnostics, posterior predictive, sensitivity, dan decision interpretation.

## Practice menu — choose one at a time

- Hitung beta-binomial dan normal conjugate posterior manual.
- Bandingkan confidence dan credible intervals secara konseptual.
- Buat prior yang terlalu sempit/lebar dan jalankan sensitivity.
- Jalankan MCMC dan diagnosis convergence failure.
- Bangun hierarchical model dan tunjukkan partial pooling.
- Bandingkan models menggunakan predictive performance.

## Boss quest — Bayesian Model Audit

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Bangun Bayesian model untuk masalah nyata dan pertahankan prior, likelihood, computation, diagnostics, predictive checks, sensitivity, dan decision. Sertakan versi model yang gagal.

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
