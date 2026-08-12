# W10 — Generalized Linear and Categorical Models

## World goal

Mampu memilih outcome distribution dan link function, menginterpretasikan model pada skala yang tepat, dan mendiagnosis categorical/count models.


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
| GLM-001 | ANCHOR | Exponential family, linear predictor, link | Memahami tiga komponen GLM | EST-007, LM-005 |
| GLM-002 | ANCHOR | Binary logistic regression | Memodelkan event probability melalui log-odds | DIST-003, GLM-001 |
| GLM-003 | ANCHOR | Odds, odds ratio, probability, marginal effect | Menghindari salah interpretasi coefficient logit | GLM-002 |
| GLM-004 | MAIN | Logistic diagnostics and calibration | Menilai specification, discrimination, dan probability reliability | GLM-002, LM-010 |
| GLM-005 | MAIN | Multinomial logistic regression | Memodelkan nominal outcome multikategori | DIST-008, GLM-001 |
| GLM-006 | MAIN | Ordinal regression | Memodelkan ordered outcome dan proportional-odds assumption | DATA-003, GLM-001 |
| GLM-007 | ANCHOR | Poisson regression and exposure offsets | Memodelkan counts/rates dengan log link | DIST-007, GLM-001 |
| GLM-008 | MAIN | Overdispersion and negative-binomial regression | Menangani count variance melebihi mean | DIST-005, GLM-007 |
| GLM-009 | ADV | Zero-inflated and hurdle models | Memisahkan structural zeros dan count process | GLM-007, GLM-008 |
| GLM-010 | MAIN | Quasi-likelihood | Membuat inference dari mean-variance relation tanpa full distribution | GLM-001 |
| GLM-011 | ANCHOR | Deviance, likelihood ratio, residual diagnostics | Menilai relative fit dan unusual observations | EST-007, GLM-001 |
| GLM-012 | MAIN | Generalized additive models | Memodelkan smooth nonlinear effects | LM-008, GLM-001 |
| GLM-013 | ADV | GEE and correlated outcomes | Mengestimasi population-average effects pada repeated/clustered data | GLM-001, SAMP-007 |
| GLM-014 | MAIN | Prediction uncertainty and decision threshold | Menghubungkan probability predictions dengan decisions | GLM-002, EST-012 |
| GLM-015 | MAIN | Log-linear models for contingency tables | Memodelkan expected cell counts dan interactions kategorikal | TEST-009, GLM-007 |
| GLM-016 | ADV | Conditional logistic regression | Memodelkan matched/stratified binary outcomes dengan nuisance strata removed | GLM-002, EXP-005 |
| GLM-017 | MAIN | Probit and complementary log-log links | Memilih binary link berdasarkan latent/process interpretation | GLM-001, GLM-002 |

## Core learning requirement for active concepts

Model yang dipilih harus mencantumkan support outcome, distribution, link, coefficient scale, estimand, diagnostics, dan alternative. Count models wajib memeriksa exposure, overdispersion, dan zero process.

## Practice menu — choose one at a time

- Turunkan logit likelihood sederhana dan interpretasikan odds ratio.
- Ubah log-odds menjadi probabilities untuk beberapa baselines.
- Bandingkan Poisson dan negative binomial melalui simulation.
- Uji proportional-odds dan overdispersion assumptions.
- Bandingkan discrimination dan calibration.
- Gunakan GAM untuk nonlinear pattern dan bandingkan linear term.

## Boss quest — Choose the Outcome Family

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan binary, ordinal, nominal, count, dan rate outcomes. Formulasikan model, pilih distribution/link, lakukan diagnostics, dan komunikasikan hasil pada skala yang dapat dipahami.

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
