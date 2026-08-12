# W09 — Linear Models

## World goal

Mampu memformulasikan, mengestimasi, menginterpretasikan, dan mendiagnosis linear models untuk explanation dan prediction.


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
| LM-001 | ANCHOR | Conditional mean and simple linear model | Memodelkan conditional expectation secara linear | ASSOC-002, EST-001 |
| LM-002 | ANCHOR | Ordinary least squares | Menurunkan coefficient melalui squared-error minimization | LM-001, EST-008 |
| LM-003 | MAIN | Matrix formulation | Menulis multiple regression sebagai linear algebra | LM-002 |
| LM-004 | ANCHOR | Coefficient and intercept interpretation | Menginterpretasikan conditional differences dengan unit yang benar | LM-002 |
| LM-005 | ANCHOR | Multiple regression and adjustment | Mengestimasi conditional association dengan beberapa predictors | LM-003, ASSOC-009 |
| LM-006 | MAIN | Categorical predictors and contrasts | Mengodekan group differences dan reference levels | DATA-003, LM-005 |
| LM-007 | ANCHOR | Interactions and effect modification | Memodelkan effect yang berubah menurut predictor lain | LM-005 |
| LM-008 | MAIN | Polynomial terms and splines | Memodelkan conditional mean nonlinear | LM-005, DESC-012 |
| LM-009 | ANCHOR | Error assumptions and Gauss–Markov | Memisahkan asumsi untuk unbiasedness, efficiency, dan inference | LM-002, PROB-005 |
| LM-010 | ANCHOR | Residual diagnostics | Memeriksa functional form, variance, dependence, dan unusual cases | LM-009 |
| LM-011 | MAIN | Heteroskedasticity and robust SE | Menangani nonconstant conditional variance untuk inference | LM-010 |
| LM-012 | MAIN | Multicollinearity and VIF | Mendiagnosis weakly identified coefficient combinations | LM-005 |
| LM-013 | ANCHOR | Leverage, influence, Cook's distance | Menemukan observasi yang mengubah fit dan conclusion | DATA-014, LM-010 |
| LM-014 | MAIN | Autocorrelated errors | Menemukan dependence residual dan konsekuensinya | ASSOC-010, LM-010 |
| LM-015 | ANCHOR | Confidence and prediction intervals | Memisahkan uncertainty conditional mean dan future outcome | EST-011, EST-012, LM-002 |
| LM-016 | MAIN | R², adjusted R², error metrics | Menilai fit tanpa menyamakannya dengan validity | LM-002 |
| LM-017 | MAIN | Model comparison and nested tests | Membandingkan specification dengan evidence dan tujuan | TEST-011, LM-005 |
| LM-018 | ANCHOR | Explanation, prediction, causal interpretation | Membatasi makna coefficient berdasarkan design | THINK-004, LM-005 |
| LM-019 | ADV | Weighted and generalized least squares | Memodelkan unequal variance atau covariance structure | LM-011, LM-014 |
| LM-020 | ANCHOR | One/two-way ANOVA and ANCOVA as linear models | Menyatukan group comparisons, factors, covariates, dan interactions | TEST-011, LM-006, LM-007 |
| LM-021 | MAIN | Response/predictor transformations and Box–Cox | Memilih scale untuk functional form, variance, dan interpretation | DESC-012, LM-010 |
| LM-022 | ADV | Nonlinear least squares | Mengestimasi parameter pada scientifically nonlinear mean functions | LM-002, COMP-006 |
| LM-023 | MAIN | AIC, BIC, adjusted fit, and validation | Membandingkan candidate specifications tanpa data dredging | LM-016, EST-007 |
| LM-024 | ADV | Errors-in-variables and endogeneity | Menilai bias ketika predictors noisy atau correlated dengan errors | DATA-010, LM-009 |

## Core learning requirement for active concepts

Node jangkar wajib memiliki derivasi atau matrix explanation, simulation, diagnostic failure, dan unseen-data application. Coefficient interpretation harus diuji pada interaction dan transformed predictors.

## Practice menu — choose one at a time

- Turunkan simple OLS coefficients dan reproduksi manual.
- Bangun multiple model dengan numeric, categorical, dan interaction terms.
- Simulasikan omitted nonlinearity, heteroskedasticity, multicollinearity, dan influential points.
- Bandingkan classical dan robust standard errors.
- Interpretasikan confidence dan prediction intervals.
- Bedakan explanatory, predictive, dan causal claims dari model identik.

## Boss quest — The Model That Looked Perfect

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan model dengan R² tinggi. Temukan specification errors, leakage atau invalid interpretation, residual problems, influential points, dan uncertainty. Perbaiki model atau tolak penggunaannya.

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
