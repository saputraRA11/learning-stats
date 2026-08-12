# W04 — Distribution Theory

## World goal

Mampu memilih, menurunkan, mensimulasikan, dan mengkritik probability distribution berdasarkan proses pembentuk data, support, parameter, dan asumsi.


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
| DIST-001 | ANCHOR | Distribution selection framework | Memilih keluarga distribusi dari support dan DGP | PROB-008, PROB-009 |
| DIST-002 | MAIN | Bernoulli | Memodelkan satu binary trial | DIST-001 |
| DIST-003 | ANCHOR | Binomial | Memodelkan jumlah sukses dari trials independen | DIST-002, PROB-005 |
| DIST-004 | MAIN | Geometric | Memodelkan jumlah trial/waktu diskrit menuju sukses | DIST-002 |
| DIST-005 | MAIN | Negative binomial | Memodelkan waiting/count dan overdispersed counts | DIST-004 |
| DIST-006 | MAIN | Hypergeometric | Memodelkan sampling tanpa replacement | DIST-003 |
| DIST-007 | ANCHOR | Poisson | Memodelkan event count dengan rate tertentu | DIST-001 |
| DIST-008 | MAIN | Multinomial | Memperluas binomial ke beberapa kategori | DIST-003 |
| DIST-009 | MAIN | Discrete uniform | Memodelkan hasil diskrit equiprobable | DIST-001 |
| DIST-010 | MAIN | Continuous uniform | Memodelkan nilai kontinu dengan density konstan | DIST-001 |
| DIST-011 | ANCHOR | Normal | Memodelkan additive variation dan standardized sums | PROB-016 |
| DIST-012 | MAIN | Log-normal | Memodelkan positive multiplicative variation | DIST-011, PROB-013 |
| DIST-013 | ANCHOR | Exponential | Memodelkan waiting time memoryless | DIST-007 |
| DIST-014 | MAIN | Gamma | Memodelkan positive waiting time dan shape fleksibel | DIST-013 |
| DIST-015 | MAIN | Weibull | Memodelkan waiting/failure dengan hazard fleksibel | DIST-013 |
| DIST-016 | ANCHOR | Beta | Memodelkan probability atau proportion pada 0–1 | DIST-001 |
| DIST-017 | ANCHOR | Student's t | Memodelkan standardized mean dengan variance terestimasi | DIST-011 |
| DIST-018 | MAIN | Chi-square | Memodelkan sum of squared standard normals | DIST-011 |
| DIST-019 | MAIN | F distribution | Memodelkan ratio of scaled variances | DIST-018 |
| DIST-020 | MAIN | Multivariate normal | Memodelkan joint Gaussian structure | PROB-012, DIST-011 |
| DIST-021 | ADV | Mixture distributions | Memodelkan populasi heterogen dan latent subgroups | DIST-001 |
| DIST-022 | EXPLORE | Heavy-tailed and extreme-value families | Mengenali tail risk di luar Gaussian | DIST-001, DESC-008 |
| DIST-023 | MAIN | Dirichlet distribution | Memodelkan probability vectors dan compositional proportions | DIST-016, PROB-012 |
| DIST-024 | ADV | Cauchy, Pareto, and stable heavy tails | Memahami distributions dengan moments tidak finite atau tail sangat berat | DIST-001, DESC-008 |
| DIST-025 | ADV | Noncentral and sampling distributions | Memahami distributions test statistics di bawah alternatives | DIST-017, DIST-018, DIST-019 |

## Core learning requirement for active concepts

Untuk distribusi yang dipilih: identifikasi support, parameters, mean, variance, shape, DGP, simulation, dan misuse case. Node jangkar wajib memiliki derivasi PMF/PDF property atau hubungan ke distribusi lain.

## Practice menu — choose one at a time

- Buat distribution decision table berdasarkan jenis outcome dan DGP.
- Pilih satu distribusi jangkar dan simulasikan variasi parameternya.
- Bandingkan binomial, hypergeometric, Poisson, dan negative binomial.
- Bandingkan normal, log-normal, t, dan heavy-tailed distribution.
- Tunjukkan hubungan Poisson–exponential dan normal–chi-square–t–F.

## Boss quest — Unknown Distribution Challenge

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan beberapa skenario dan sampel tanpa label. Pilih distribution family, pertahankan DGP, estimasikan parameter dasar, lakukan diagnostic, dan jelaskan alternatif.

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
