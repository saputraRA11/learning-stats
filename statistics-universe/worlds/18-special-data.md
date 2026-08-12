# W18 — Special Data and Applied Branches

## World goal

Mengenali keluarga metode untuk struktur data khusus sebagai referensi, lalu memilih satu specialization branch ketika dibutuhkan.


## Learning scope

Concept table adalah peta referensi, bukan satu assignment. Dalam satu quest:

- gunakan satu primary case question;
- aktifkan maksimal satu anchor dan dua supporting concepts;
- gunakan satu dataset atau simulation dan satu notebook;
- pilih satu item practice menu; item lain disimpan untuk review berikutnya.

Untuk konsep aktif, bangun jalur lengkap **theory → manual/simulation → Python implementation → assertion/check → diagnostic → interpretation**. Kedalaman technical lebih penting daripada jumlah metode.

## Branch A — Survival and Event History

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| SURV-001 | ADV | Time-to-event, censoring, truncation | Mendefinisikan outcome dan risk set | DATA-012, TIME-001 |
| SURV-002 | ADV | Survival, hazard, cumulative hazard | Menghubungkan tiga representasi event time | SURV-001 |
| SURV-003 | ADV | Kaplan–Meier and log-rank | Mengestimasi/membandingkan survival nonparametrically | EST-011, SURV-002 |
| SURV-004 | ADV | Cox proportional hazards | Memodelkan relative hazard semiparametrically | GLM-001, SURV-002 |
| SURV-005 | ADV | AFT and parametric survival | Memodelkan event-time scale dengan distribution | DIST-015, SURV-002 |
| SURV-006 | EXPLORE | Competing risks and recurrent events | Menangani multiple event types atau repetitions | SURV-002 |

## Branch B — Spatial Statistics

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| SPAT-001 | ADV | Spatial data structures and weights | Merepresentasikan location, neighborhood, distance, dan support | DATA-005, ASSOC-001 |
| SPAT-002 | ADV | Spatial autocorrelation: Moran's I/LISA | Mengukur global dan local spatial dependence | ASSOC-010, SPAT-001 |
| SPAT-003 | ADV | Point processes | Memodelkan location events dan intensity | DIST-007, SPAT-001 |
| SPAT-004 | ADV | Geostatistics, variogram, kriging | Memodelkan spatial field dan interpolation uncertainty | SPAT-001, EST-012 |
| SPAT-005 | ADV | Areal models and spatial regression | Menangani regional outcomes dan spatial residuals | LM-014, SPAT-001 |

## Branch C — Meta-analysis and Evidence Synthesis

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| META-001 | ADV | Effect-size harmonization | Membandingkan study results pada skala bersama | TEST-004, EST-010 |
| META-002 | ADV | Fixed/random-effects meta-analysis | Menggabungkan effects dan heterogeneity | LONG-002, META-001 |
| META-003 | ADV | Heterogeneity and prediction intervals | Mengukur between-study variation | META-002, EST-012 |
| META-004 | ADV | Publication bias and small-study effects | Menilai selective evidence availability | ETH-004, META-002 |
| META-005 | ADV | Meta-regression and subgroup synthesis | Menjelaskan heterogeneity dengan study-level covariates tanpa ecological overclaim | META-003, LM-005 |
| META-006 | EXPLORE | Network meta-analysis | Menggabungkan direct dan indirect treatment comparisons | META-002, MULTI-001 |

## Branch D — Quality, Reliability, and Measurement

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| QUAL-001 | ADV | Statistical process control | Membedakan common dan special-cause variation | TIME-001, TEST-003 |
| QUAL-002 | ADV | Control charts and process capability | Memonitor stability dan specification performance | QUAL-001 |
| REL-001 | ADV | Reliability and agreement | Mengukur consistency, repeatability, dan agreement | DATA-009, ASSOC-001 |
| REL-002 | ADV | Classical test theory and item analysis | Menguraikan observed score menjadi signal dan error | DATA-007, MULTI-007 |
| REL-003 | EXPLORE | Item response theory | Memodelkan latent trait dan item response | GLM-002, MULTI-015 |
| QUAL-003 | ADV | Shewhart, CUSUM, EWMA, and attribute charts | Memilih monitoring chart berdasarkan outcome dan shift | QUAL-001, TIME-004 |
| QUAL-004 | ADV | Measurement-system analysis and Gauge R&R | Mengurai repeatability, reproducibility, part, dan operator variation | EXP-020, LONG-002 |
| REL-004 | ADV | Reliability engineering and life testing | Menghubungkan failure distributions, censoring, acceleration, dan system reliability | SURV-005, EXP-004 |

## Branch E — Epidemiology and Diagnostic Studies

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| EPID-001 | ADV | Prevalence, incidence, risk, rate, person-time | Memilih denominator dan time-at-risk untuk disease frequency | DESC-017, SURV-001 |
| EPID-002 | ADV | Risk difference, risk ratio, odds ratio, rate ratio | Memilih effect measure berdasarkan design dan estimand | TEST-004, GLM-003 |
| EPID-003 | ADV | Sensitivity, specificity, predictive values | Mengevaluasi diagnostic tests dengan prevalence/base rate | PROB-007, TEST-008 |
| EPID-004 | ADV | ROC, likelihood ratios, diagnostic thresholds | Menghubungkan test evidence, discrimination, dan decision thresholds | EPID-003, SL-008 |
| EPID-005 | ADV | Cohort, case-control, cross-sectional designs | Menghubungkan sampling design dengan valid effect measures | SAMP-002, CAUS-001 |
| EPID-006 | ADV | Standardization and attributable effects | Membandingkan populations dan mengukur burden under assumptions | CAUS-019, EPID-002 |
| EPID-007 | EXPLORE | Screening bias and competing events | Mengenali lead-time, length, overdiagnosis, dan competing-risk distortions | SURV-006, EPID-003 |

## Branch F — Other Special Structures

| ID | Type | Concept | Goal | Prerequisite |
|---|---|---|---|---|
| SPEC-001 | EXPLORE | Extreme-value statistics | Memodelkan maxima, exceedances, dan tail risk | DIST-022 |
| SPEC-002 | EXPLORE | Compositional data | Menganalisis proportions yang constrained to a whole | PROB-013, LM-005 |
| SPEC-003 | EXPLORE | Functional data | Menganalisis curves/functions sebagai observations | MULTI-001, TIME-001 |
| SPEC-004 | EXPLORE | Network statistics | Menganalisis nodes, edges, dependence, dan network sampling | PROB-012, SAMP-002 |
| SPEC-005 | EXPLORE | Directional and circular data | Memodelkan angles/directions dengan periodic geometry | DIST-001 |
| SPEC-006 | EXPLORE | Record linkage and measurement error models | Mengelola uncertain identity dan noisy covariates | DATA-010, EST-016 |

## Core learning requirement for active branch

Untuk branch yang sedang dipelajari: pilih satu anchor concept, buat DGP, satu estimand, satu demonstration, dan satu limitation note. Node lain tetap sebagai referensi.

## Practice menu — choose one at a time

- Identifikasi special structure dan mengapa metode biasa dapat gagal.
- Buat satu DGP atau simulation kecil untuk branch yang dipilih.
- Bandingkan satu naive baseline dengan satu appropriate method.

## Boss quest — One Focused Specialization

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Pilih satu branch dan satu case. Gunakan satu method yang menghormati special structure, lalu bandingkan dengan satu naive baseline.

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
