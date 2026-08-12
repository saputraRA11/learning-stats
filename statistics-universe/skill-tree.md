# Statistical Skill Tree

## Dependency utama

```text
W00 Statistical Thinking
  ↓
W01 Data & Measurement
  ↓
W02 Descriptive Statistics & EDA
  ↓
W03 Probability ──→ W04 Distribution Theory
  ↓                       ↓
W05 Sampling & Surveys ←──┘
  ↓
W06 Estimation
  ↓
W07 Hypothesis Testing
  ↓
W08 Association
  ↓
W09 Linear Models
  ├──→ W10 GLM & Categorical Models
  ├──→ W11 Experimental Design ──→ W12 Causal Inference
  ├──→ W13 Computational, Nonparametric & Robust Statistics
  ├──→ W14 Bayesian Statistics
  ├──→ W15 Multivariate & Latent Models
  ├──→ W16 Time Series & Longitudinal Data
  ├──→ W17 Statistical Learning
  └──→ W18 Special Data & Applied Branches

W03–W09 ──→ W19 Mathematical Statistics & Research Theory
Semua world ──→ W20 Ethics, Reproducibility & Communication
```

## Daftar world

| World | Nama | Jalur | Boss unlock |
|---:|---|---|---|
| 00 | [Statistical Thinking](worlds/00-statistical-thinking.md) | MAIN | Memformulasikan pertanyaan dan estimand |
| 01 | [Data and Measurement](worlds/01-data-measurement.md) | MAIN | Audit data-generating process |
| 02 | [Descriptive Statistics and EDA](worlds/02-descriptive-eda.md) | MAIN | Laporan deskriptif tahan kritik |
| 03 | [Probability](worlds/03-probability.md) | MAIN | Probability simulation lab |
| 04 | [Distribution Theory](worlds/04-distributions.md) | MAIN | Distribution selection challenge |
| 05 | [Sampling and Surveys](worlds/05-sampling-surveys.md) | MAIN | Sampling design challenge |
| 06 | [Estimation](worlds/06-estimation.md) | MAIN | Estimator comparison lab |
| 07 | [Hypothesis Testing](worlds/07-hypothesis-testing.md) | MAIN | Inference audit |
| 08 | [Association](worlds/08-association.md) | MAIN | Misleading-correlation investigation |
| 09 | [Linear Models](worlds/09-linear-models.md) | MAIN | Linear-model diagnostic case |
| 10 | [GLM and Categorical Models](worlds/10-glm-categorical.md) | MAIN | Outcome-family modelling case |
| 11 | [Experimental Design](worlds/11-experimental-design.md) | MAIN | Pre-analysis experiment design |
| 12 | [Causal Inference](worlds/12-causal-inference.md) | ADVANCED | Observational causal audit |
| 13 | [Computational, Nonparametric and Robust Statistics](worlds/13-computational-robust.md) | MAIN | Assumption-resistant inference lab |
| 14 | [Bayesian Statistics](worlds/14-bayesian.md) | ADVANCED | Prior-to-posterior model audit |
| 15 | [Multivariate and Latent Models](worlds/15-multivariate-latent.md) | ADVANCED | Multivariate structure investigation |
| 16 | [Time Series and Longitudinal Data](worlds/16-time-longitudinal.md) | ADVANCED | Leakage-free forecast or longitudinal study |
| 17 | [Statistical Learning](worlds/17-statistical-learning.md) | MAIN | Blind predictive modelling challenge |
| 18 | [Special Data and Applied Branches](worlds/18-special-data.md) | EXPLORATION | One focused specialization case |
| 19 | [Mathematical Statistics and Research Theory](worlds/19-mathematical-statistics.md) | ADVANCED | Reproduce and critique a theorem/method |
| 20 | [Ethics, Reproducibility and Communication](worlds/20-ethics-reproducibility.md) | MAIN | Auditable final report |

## Urutan yang disarankan

Setiap world mengembangkan tiga kemampuan bersama: statistical knowledge, Python implementation, dan analytical diagnostics. Jangan berpindah world hanya karena teori sudah dibaca; pastikan satu case notebook dapat dijalankan dan dijelaskan kembali.

### Newbie

W00 → W01 → W02 → W03 → W04

### Beginner

W05 → W06 → W07 → W08

### Intermediate

W09 → W10 → W11 → W13

### Advanced

W12 → W14 → W15 → W16 → W17

### Optional deepening

- Gunakan W19 hanya ketika case memerlukan teori lebih dalam.
- Pilih satu specialization branch dari W18, satu case pada satu waktu.
- Gunakan prinsip W20 pada setiap notebook.
- Kerjakan integration case kecil yang menghubungkan dua atau tiga world jika fondasi sudah stabil.

## Aturan branching

- World MAIN dipelajari sesuai dependency utama, tetapi hanya anchor yang relevan diaktifkan pada satu case.
- World ADVANCED dapat dikerjakan paralel setelah prerequisite tercapai.
- World EXPLORATION dibuka untuk awareness lebih awal, tetapi mastery menunggu prerequisite.
- Learner boleh kembali ke world lama kapan pun; progress bersifat spiral.
- Sebuah node tidak otomatis terbuka hanya karena world sebelumnya dibaca. Evidence application dan closed-note review harus lulus.
