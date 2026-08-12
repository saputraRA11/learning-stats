# W16 — Time Series and Longitudinal Data

## World goal

Mampu memodelkan dependence antarwaktu atau pengukuran berulang, melakukan validation tanpa leakage, dan mengkuantifikasi forecast/parameter uncertainty.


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
| TIME-001 | ANCHOR | Time index, dependence, temporal leakage | Menghormati urutan waktu dalam analysis dan validation | DATA-005, ASSOC-010 |
| TIME-002 | ANCHOR | Trend, seasonality, cycles, decomposition | Memisahkan komponen utama series | DESC-010, TIME-001 |
| TIME-003 | ANCHOR | Stationarity and differencing | Menilai kestabilan distributional behaviour sepanjang waktu | TIME-001, PROB-012 |
| TIME-004 | ANCHOR | ACF, PACF, white noise | Mendiagnosis serial dependence dan residual structure | ASSOC-010, TIME-003 |
| TIME-005 | MAIN | AR, MA, ARMA processes | Memodelkan linear serial dependence | TIME-004, LM-001 |
| TIME-006 | ANCHOR | ARIMA and SARIMA | Memodelkan integrated dan seasonal series | TIME-002, TIME-005 |
| TIME-007 | ANCHOR | Exponential smoothing and ETS | Memodelkan level, trend, dan seasonality recursively | TIME-002 |
| TIME-008 | MAIN | Forecast uncertainty and intervals | Mengkuantifikasi uncertainty yang melebar dengan horizon | EST-012, TIME-006 |
| TIME-009 | ANCHOR | Rolling-origin evaluation and baselines | Menilai forecasts secara time-respecting | TIME-001, TIME-008 |
| TIME-010 | MAIN | Dynamic regression and exogenous variables | Menggabungkan predictors dengan autocorrelated errors | LM-014, TIME-005 |
| TIME-011 | ADV | State-space models and Kalman filter | Memodelkan latent state yang berubah waktu | TIME-007, BAYES-010 |
| TIME-012 | ADV | VAR, cointegration, error correction | Memodelkan beberapa series dan long-run relation | MULTI-001, TIME-003 |
| TIME-013 | ADV | ARCH/GARCH volatility | Memodelkan conditional variance time-varying | LM-011, TIME-004 |
| TIME-014 | ADV | Change-point and intervention analysis | Mendeteksi perubahan regime/level/trend | TIME-002, CAUS-013 |
| TIME-015 | EXPLORE | Spectral analysis | Menganalisis periodicity pada frequency domain | TIME-004 |
| LONG-001 | ANCHOR | Repeated measures and within-unit dependence | Memisahkan within- dan between-unit variation | DATA-005, LM-005 |
| LONG-002 | ANCHOR | Mixed-effects models | Memodelkan fixed effects dan random heterogeneity | LONG-001, PROB-012 |
| LONG-003 | MAIN | Random intercepts, slopes, ICC | Menginterpretasikan multilevel variation dan clustering | LONG-002, SAMP-011 |
| LONG-004 | MAIN | GEE and marginal models | Mengestimasi population-average effects dengan working correlation | LONG-001, GLM-013 |
| LONG-005 | ADV | Growth curves and longitudinal missingness | Memodelkan trajectories dan dropout | LONG-002, DATA-011 |
| TIME-016 | MAIN | Unit-root and stationarity tests | Menggunakan ADF/KPSS bersama graphical/process reasoning | TIME-003, TEST-002 |
| TIME-017 | ADV | Granger predictability and temporal causality limits | Menguji incremental lag prediction tanpa menyamakannya dengan intervention causality | TIME-010, THINK-007 |
| TIME-018 | ANCHOR | Panel fixed-effects and random-effects models | Mengontrol time-invariant unit heterogeneity dan memilih estimand | LONG-001, LM-005 |
| TIME-019 | ADV | Dynamic panel models | Menangani lagged outcomes, short panels, dan endogenous dynamics | TIME-018, CAUS-010 |
| LONG-006 | ADV | Multilevel centering and contextual effects | Memisahkan within-cluster, between-cluster, dan contextual associations | LONG-002, LM-007 |

## Core learning requirement for active concepts

Time-series node wajib memakai temporal split, baseline, residual diagnostics, dan interval. Longitudinal node wajib membedakan within/between effects dan unit dependence.

## Practice menu — choose one at a time

- Decompose beberapa series dan identifikasi temporal patterns.
- Simulasikan stationary dan nonstationary processes.
- Gunakan ACF/PACF lalu audit residual white noise.
- Bandingkan naive, ETS, dan ARIMA menggunakan rolling origin.
- Buat contoh temporal leakage.
- Simulasikan clustered repeated measures dan bandingkan naive versus mixed/GEE.

## Boss quest — Dependence Across Time

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Pilih salah satu: forecasting challenge dengan leakage-free backtest dan intervals, atau longitudinal study dengan multilevel dependence, missingness, dan effect interpretation.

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
