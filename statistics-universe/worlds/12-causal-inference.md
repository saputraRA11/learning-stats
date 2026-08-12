# W12 — Causal Inference

## World goal

Mampu menyatakan causal estimand, mengidentifikasi assumptions, memilih design/estimator, dan membatasi klaim dari eksperimen maupun observational data.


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
| CAUS-001 | ANCHOR | Counterfactuals and potential outcomes | Mendefinisikan causal effect sebagai perbandingan potential outcomes | THINK-007, EXP-001 |
| CAUS-002 | ANCHOR | ATE, ATT, CATE and target population | Memilih causal estimand dan population yang tepat | CAUS-001, THINK-003 |
| CAUS-003 | ANCHOR | Consistency, positivity, exchangeability | Menyatakan assumptions untuk causal identification | CAUS-001, EXP-002 |
| CAUS-004 | ANCHOR | DAGs and structural causal reasoning | Memetakan causal assumptions secara grafis | THINK-006, CAUS-001 |
| CAUS-005 | ANCHOR | Confounder, mediator, collider | Memilih adjustment set tanpa membuka bias path | CAUS-004 |
| CAUS-006 | MAIN | Backdoor adjustment and standardization | Mengidentifikasi effect melalui covariate adjustment | CAUS-003, CAUS-005 |
| CAUS-007 | MAIN | Matching and propensity scores | Membangun comparability pada observed covariates | CAUS-003 |
| CAUS-008 | MAIN | Inverse-probability weighting | Membentuk pseudo-population dari treatment probabilities | CAUS-007 |
| CAUS-009 | ADV | Doubly robust estimation | Menggabungkan treatment dan outcome models | CAUS-006, CAUS-008 |
| CAUS-010 | ANCHOR | Instrumental variables | Mengidentifikasi effect melalui exogenous variation | CAUS-003 |
| CAUS-011 | ANCHOR | Regression discontinuity | Menggunakan assignment cutoff dan continuity | CAUS-003, LM-008 |
| CAUS-012 | ANCHOR | Difference-in-differences | Mengidentifikasi effect dari perubahan kelompok dan waktu | CAUS-003, DATA-005 |
| CAUS-013 | MAIN | Interrupted time series | Menilai perubahan level/trend setelah intervention | DATA-005, LM-014 |
| CAUS-014 | ADV | Synthetic control | Membentuk counterfactual aggregate dari donor units | CAUS-012 |
| CAUS-015 | MAIN | Mediation analysis | Memisahkan direct dan indirect pathways dengan asumsi eksplisit | CAUS-005 |
| CAUS-016 | ANCHOR | Sensitivity to unmeasured confounding | Mengukur seberapa kuat pelanggaran yang membatalkan conclusion | CAUS-003 |
| CAUS-017 | MAIN | Heterogeneous treatment effects | Menilai variation of effects tanpa indiscriminate subgroup mining | CAUS-002, TEST-015 |
| CAUS-018 | MAIN | Transportability | Memindahkan causal effect ke target population lain | SAMP-015, CAUS-002 |
| CAUS-019 | MAIN | G-formula and outcome standardization | Mengestimasi counterfactual means melalui adjusted outcome models | CAUS-006, LM-005 |
| CAUS-020 | ADV | Target-trial emulation | Menyelaraskan eligibility, treatment, time zero, outcome, dan analysis pada observational data | CAUS-001, CAUS-003 |
| CAUS-021 | MAIN | Negative controls, placebo, and falsification | Menguji implausible implications dari identification strategy | CAUS-003, CAUS-016 |
| CAUS-022 | ADV | Time-varying treatments and marginal structural models | Menangani time-varying confounding affected by prior treatment | CAUS-008, LONG-001 |

## Core learning requirement for active concepts

Metode causal yang dipilih harus dimulai dari estimand dan identification assumptions, bukan estimator. Buat DAG, falsification/placebo test jika relevan, dan sensitivity analysis.

## Practice menu — choose one at a time

- Gambarkan DAG untuk satu case dan pilih adjustment set.
- Buat collider-bias dan omitted-confounding simulations.
- Bandingkan regression, matching, weighting, dan doubly robust estimates.
- Audit validity sebuah instrument dan RDD cutoff.
- Simulasikan pelanggaran parallel trends pada DiD.
- Jalankan sensitivity analysis terhadap unmeasured confounding.

## Boss quest — Observational Causal Trial

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan observational dataset dan causal claim. Tentukan estimand, identification strategy, DAG, assumptions, estimator, diagnostics, placebo/falsification, sensitivity, dan alternative explanations.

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
