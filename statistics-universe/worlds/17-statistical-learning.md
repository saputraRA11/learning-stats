# W17 — Statistical Learning

## World goal

Mampu membangun dan mengevaluasi predictive models yang generalize, menghasilkan calibrated uncertainty, dan tidak bocor atau overfit.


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
| SL-001 | ANCHOR | Statistical versus algorithmic prediction | Memformulasikan target, population, loss, dan validation context | THINK-004, LM-018 |
| SL-002 | ANCHOR | Generalization, bias-variance, overfitting | Menjelaskan error pada unseen data | EST-003, LM-016 |
| SL-003 | ANCHOR | Train/validation/test and cross-validation | Mengestimasi generalization performance tanpa contaminating test | SAMP-003, SL-002 |
| SL-004 | ANCHOR | Data leakage and pipeline validity | Mencegah informasi masa depan/target masuk proses training | DATA-016, SL-003 |
| SL-005 | MAIN | Loss functions and baselines | Menyelaraskan objective training/evaluation dengan decision | THINK-008, SL-001 |
| SL-006 | ANCHOR | Regression metrics and uncertainty | Menilai magnitude error dan predictive uncertainty | EST-012, SL-005 |
| SL-007 | ANCHOR | Classification metrics and confusion matrix | Menilai error menurut threshold dan class consequences | GLM-014, SL-005 |
| SL-008 | ANCHOR | Calibration, discrimination, threshold selection | Mengubah scores menjadi reliable probabilities dan decisions | GLM-004, SL-007 |
| SL-009 | MAIN | Class imbalance and sampling | Menilai metrics, priors, weighting, dan threshold pada rare events | DIST-003, SL-007 |
| SL-010 | ANCHOR | Ridge, lasso, elastic net | Mengontrol complexity dan melakukan shrinkage/selection | LM-005, COMP-006 |
| SL-011 | MAIN | Feature selection and nested validation | Mencegah optimistic selection bias | TEST-015, SL-003 |
| SL-012 | MAIN | Trees, bagging, random forests | Memodelkan interactions/nonlinearity dan variance reduction | SL-002 |
| SL-013 | MAIN | Boosting | Membangun additive learners untuk mengurangi predictive loss | SL-002 |
| SL-014 | ADV | SVM and kernel methods | Menggunakan margin dan implicit feature spaces | NP-002, SL-005 |
| SL-015 | MAIN | Hyperparameter tuning and nested CV | Memisahkan tuning dari unbiased evaluation | SL-003 |
| SL-016 | MAIN | Model interpretation and partial dependence | Menjelaskan model secara conditional dan mengenali extrapolation | LM-018, SL-012 |
| SL-017 | ADV | Conformal prediction | Membentuk distribution-free predictive sets di bawah exchangeability | EST-012, COMP-002 |
| SL-018 | MAIN | Distribution shift and monitoring | Mendeteksi perubahan population, features, labels, dan calibration | THINK-006, SL-003 |
| SL-019 | MAIN | Fairness across groups | Menilai performance dan harm heterogen | ETH-005, SL-007 |
| SL-020 | MAIN | k-nearest neighbors | Memahami local prediction, scaling, dan dimension sensitivity | SL-002, ASSOC-012 |
| SL-021 | MAIN | Naive Bayes classification | Menggunakan conditional independence model dan mengaudit probability calibration | PROB-005, BAYES-002 |
| SL-022 | MAIN | Learning and validation curves | Mendiagnosis data scarcity, bias, variance, dan model capacity | SL-002, SL-003 |
| SL-023 | ADV | Bootstrap optimism and .632 validation | Mengestimasi internal validation bias melalui resampling | COMP-002, SL-003 |
| SL-024 | ADV | Decision curves, utility, and net benefit | Memilih model/threshold berdasarkan consequences, bukan metric tunggal | SL-008, BAYES-008 |
| SL-025 | ADV | Aleatoric, epistemic, and predictive uncertainty | Membedakan outcome noise, model uncertainty, dan total predictive uncertainty | THINK-005, EST-012 |

## Core learning requirement for active concepts

Predictive model yang dipilih harus dibandingkan dengan baseline pada held-out/valid resampling design. Preprocessing, feature selection, dan tuning harus berada di dalam validation pipeline.

## Practice menu — choose one at a time

- Simulasikan bias-variance trade-off.
- Buat dan perbaiki satu jenis leakage.
- Bandingkan regularized dan unregularized linear models.
- Pilih regression atau classification dan gunakan metrics yang sesuai.
- Buat calibration curve dan threshold decision analysis.
- Gunakan satu validation design yang sesuai dengan case.
- Simulasikan distribution shift dan monitor degradation.

## Boss quest — Blind Prediction Challenge

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan satu prediction case tanpa algorithm requirement. Tetapkan target/loss, baseline, validation, satu model utama, dan generalization limitations.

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
