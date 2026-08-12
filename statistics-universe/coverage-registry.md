# Coverage Registry

## Tujuan audit

Registry ini memastikan setiap keluarga besar statistik memiliki tempat, goal, prerequisite, quest contract, evidence, dan mastery gate. Detail setiap concept ID berada di world file terkait.

Registry adalah indeks referensi, bukan learning checklist. Dalam satu case, learner hanya membuka konsep yang relevan; coverage yang luas tidak menambah scope notebook.

## Ringkasan coverage

| World | Domain | Nodes | Goal | Prerequisites | Tasks | Evidence | Boss | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| W00 | Statistical Thinking | 13 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W01 | Data and Measurement | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W02 | Descriptive Statistics and EDA | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W03 | Probability | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W04 | Distribution Theory | 25 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W05 | Sampling and Surveys | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W06 | Statistical Estimation | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W07 | Hypothesis Testing | 23 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W08 | Association and Dependence | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W09 | Linear Models | 24 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W10 | GLM and Categorical Models | 17 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W11 | Experimental Design | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W12 | Causal Inference | 22 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W13 | Computational, Nonparametric, Robust, Missing | 21 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W14 | Bayesian Statistics | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W15 | Multivariate and Latent Models | 20 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W16 | Time Series and Longitudinal Data | 25 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W17 | Statistical Learning | 25 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W18 | Special Data and Applied Branches | 38 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W19 | Mathematical Statistics and Research Theory | 19 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| W20 | Ethics, Reproducibility and Communication | 14 | ✓ | ✓ | ✓ | ✓ | ✓ | Mapped |
| **Total** | **21 domains** | **444** | ✓ | ✓ | ✓ | ✓ | ✓ | **Mapped** |

## Family-level completeness checklist

### Foundation and reasoning

- [x] Statistical questions, estimands, DGP, uncertainty, identifiability
- [x] Data structures, measurement, validity, reliability, provenance
- [x] Missingness, censoring, truncation, outlier, and selection bias
- [x] Descriptive summaries, robust summaries, EDA, and visualization integrity

### Probability and inference

- [x] Probability axioms, conditioning, independence, Bayes, random variables
- [x] Expectation, variance, covariance, joint distributions, transformations
- [x] Inequalities, generating functions, stochastic processes, Markov chains, Poisson processes
- [x] LLN, CLT, convergence, and common distribution families
- [x] Sampling designs, surveys, weights, design effects, generalizability
- [x] Estimator properties, likelihood, MLE, intervals, information, identifiability
- [x] Tests, power, effect size, nonparametric tests, multiplicity, sequential looks
- [x] Goodness-of-fit, scale, paired categorical, stratified categorical, and repeated-rank tests

### Association and modelling

- [x] Numeric, ordinal, nominal, nonlinear, temporal association measures
- [x] Correlation failure modes, confounding, aggregation, and causal limits
- [x] Linear models, ANOVA, interactions, splines, diagnostics, robust SE
- [x] ANCOVA, nonlinear least squares, information criteria, measurement error/endogeneity
- [x] Binary, nominal, ordinal, count, overdispersed, zero-inflated, additive models
- [x] Repeated/clustered outcomes through GEE and mixed models

### Design, causality, and computation

- [x] Randomized, blocked, factorial, crossover, cluster, sequential experiments
- [x] A/B metrics, MDE, SRM, peeking, attrition, noncompliance, spillover
- [x] Potential outcomes, DAGs, adjustment, matching, weighting, IV, RDD, DiD
- [x] Monte Carlo, bootstrap, permutation, optimization, EM
- [x] Robust estimation, nonparametric density/regression, missing-data methods

### Advanced paradigms and structures

- [x] Bayesian modelling, prediction, hierarchy, MCMC, diagnostics, comparison
- [x] Multivariate distributions, PCA, factors, clustering, latent models, SEM
- [x] Time series, forecasting, state space, multivariate series, volatility
- [x] Longitudinal, multilevel, GEE, and growth models
- [x] Statistical learning, validation, regularization, calibration, shift
- [x] Survival, spatial, meta-analysis, quality, reliability, extremes
- [x] Epidemiologic frequency/effect measures, diagnostic accuracy, and study designs
- [x] Compositional, functional, network, circular, and linkage structures
- [x] Mathematical statistics, decision theory, asymptotics, information theory
- [x] Ethics, preregistration, publication bias, privacy, fairness, reproducibility

## Coverage status definitions

- `Mapped`: concept family, goal, prerequisites, tasks, evidence, dan boss tersedia.
- `Quested`: individual node telah memiliki quest instance, bukan hanya quest contract.
- `Validated`: node dan task telah dicoba serta dinilai pada learner.
- `Retained`: learner tetap lulus pada delayed assessment.

Saat ini taxonomy berstatus `Mapped`. Status `Quested`, `Validated`, dan `Retained` bertambah selama perjalanan belajar; status tersebut tidak boleh dipalsukan di awal.

## Aturan penambahan teori baru

Sebuah teori baru hanya masuk registry jika memiliki:

1. concept ID unik;
2. family dan world;
3. goal yang observable;
4. prerequisites dan unlocks;
5. node type dan target mastery;
6. Technical ORBIT quest contract ketika concept menjadi aktif;
7. required evidence;
8. failure case;
9. assessment gate;
10. hubungan dengan teori yang sudah ada.
