# W19 — Mathematical Statistics and Research Theory

## World goal

Mampu membaca derivasi statistik tingkat lanjut, memahami prinsip optimalitas/asymptotics, dan mengevaluasi metode baru dari paper atau textbook.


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
| MATHSTAT-001 | ADV | Probability spaces and measure intuition | Memformalkan events, measures, dan random variables | PROB-001, PROB-008 |
| MATHSTAT-002 | ANCHOR | Distribution transformations and order statistics | Menurunkan distributions dari functions dan ranks | PROB-013, DESC-006 |
| MATHSTAT-003 | ANCHOR | Likelihood principle and exponential families | Menghubungkan model, natural parameters, dan sufficient statistics | EST-007, DIST-001 |
| MATHSTAT-004 | ANCHOR | Sufficiency, completeness, ancillarity | Menilai informasi dan membangun optimal estimators | EST-005 |
| MATHSTAT-005 | MAIN | Rao–Blackwell and Lehmann–Scheffé | Memperbaiki estimator dan memperoleh UMVU | MATHSTAT-004, EST-003 |
| MATHSTAT-006 | ANCHOR | Statistical decision theory | Memformalkan action, loss, risk, Bayes, dan minimax rules | THINK-008, BAYES-008 |
| MATHSTAT-007 | ANCHOR | Asymptotic theory and Slutsky | Menggabungkan convergence untuk approximations | PROB-017, EST-004 |
| MATHSTAT-008 | MAIN | Advanced delta method and asymptotic transformations | Menurunkan first/higher-order serta multivariate approximations untuk fungsi estimator | EST-015, MATHSTAT-007 |
| MATHSTAT-009 | ANCHOR | Likelihood ratio, Wald, score theory | Memahami tiga test families dan asymptotic equivalence | EST-008, TEST-001, MATHSTAT-007 |
| MATHSTAT-010 | MAIN | M-estimation and estimating equations | Menyatukan estimator sebagai solutions of equations/objectives | ROB-003, MATHSTAT-007 |
| MATHSTAT-011 | MAIN | Information theory: entropy, KL, cross-entropy | Mengukur information dan distribution discrepancy | PROB-010, EST-007 |
| MATHSTAT-012 | ADV | Empirical process intuition | Memahami uniform convergence dan foundations of learning/inference | NP-001, MATHSTAT-007 |
| MATHSTAT-013 | ADV | Identifiability and inverse problems | Menilai uniqueness dan stability solusi statistical models | EST-016 |
| MATHSTAT-014 | ANCHOR | Research-paper reading and method reproduction | Mengekstrak assumptions, theorem, algorithm, simulation, dan claims | Semua core worlds |
| MATHSTAT-015 | ANCHOR | Neyman–Pearson lemma and optimal tests | Membangun most-powerful tests untuk simple hypotheses | TEST-001, EST-007 |
| MATHSTAT-016 | ADV | U-statistics and symmetric estimators | Memahami unbiased estimators built from kernels dan asymptotics | EST-003, MATHSTAT-007 |
| MATHSTAT-017 | ADV | Semiparametric models and efficiency | Memisahkan finite target dari infinite-dimensional nuisance structure | MATHSTAT-006, ROB-004 |
| MATHSTAT-018 | ADV | Nuisance orthogonality and influence functions | Membangun estimators yang locally insensitive terhadap nuisance error | MATHSTAT-017, CAUS-009 |
| MATHSTAT-019 | ADV | Bootstrap consistency and asymptotic validity | Menentukan kapan resampling meniru target distribution dan kapan gagal | COMP-002, MATHSTAT-007 |

## Core learning requirement for active concepts

Node jangkar wajib mencakup statement formal, derivation/proof sketch, simulation verification, counterexample, dan kaitan dengan estimator/test/model terapan.

## Practice menu — choose one at a time

- Turunkan distribution transformations dan order-statistic example.
- Gunakan factorization theorem untuk sufficiency.
- Terapkan Rao–Blackwell pada estimator sederhana.
- Bandingkan likelihood-ratio, Wald, dan score tests melalui simulation.
- Hubungkan KL/cross-entropy dengan likelihood dan prediction.
- Reproduksi theorem simulation atau method dari paper.

## Boss quest — Method Reproduction and Critique

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Pilih satu metode statistik dari paper/textbook lanjutan. Rekonstruksi problem, assumptions, derivation, algorithm, simulation, empirical example, failure case, dan hubungan dengan core theory.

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
