# W08 — Association and Dependence

## World goal

Mampu memilih ukuran hubungan berdasarkan tipe data dan bentuk dependence, menilai uncertainty, serta mengenali hubungan yang spurious atau bukan causal.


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
| ASSOC-001 | ANCHOR | Covariance | Mengukur directional co-movement pada skala asli | PROB-011 |
| ASSOC-002 | ANCHOR | Pearson correlation | Mengukur standardized linear association | ASSOC-001, EST-011 |
| ASSOC-003 | ANCHOR | Spearman rank correlation | Mengukur monotonic rank association | DESC-006, ASSOC-002 |
| ASSOC-004 | MAIN | Kendall's tau and concordance | Mengukur pairwise ordinal concordance | DESC-006 |
| ASSOC-005 | MAIN | Chi-square association, phi, Cramér's V | Menguji dan mengukur nominal association | TEST-009 |
| ASSOC-006 | ADV | Gamma and Somers' d | Mengukur symmetric/asymmetric ordinal association | ASSOC-004 |
| ASSOC-007 | MAIN | Point-biserial correlation | Menghubungkan binary dan continuous variables | ASSOC-002, DIST-002 |
| ASSOC-008 | MAIN | Eta and correlation ratio | Mengukur association nominal-to-numeric nonlinearly | DESC-013 |
| ASSOC-009 | ANCHOR | Partial correlation | Mengukur residual association setelah adjustment | ASSOC-002, THINK-007 |
| ASSOC-010 | MAIN | Autocorrelation and cross-correlation | Mengukur dependence across time/lag | ASSOC-001, DATA-005 |
| ASSOC-011 | ADV | Mutual information | Mengukur general dependence berbasis information | PROB-012 |
| ASSOC-012 | ADV | Distance correlation and nonlinear dependence | Mendeteksi dependence di luar linear/monotonic forms | ASSOC-002 |
| ASSOC-013 | ANCHOR | Sampling inference for correlation | Mengukur uncertainty dan menguji population association | EST-011, ASSOC-002 |
| ASSOC-014 | ANCHOR | Outlier, range restriction, nonlinearity | Mendiagnosis distorsi correlation coefficient | DATA-014, ASSOC-002 |
| ASSOC-015 | ANCHOR | Spurious correlation and confounding | Menemukan common cause dan artefak hubungan | THINK-006, THINK-007 |
| ASSOC-016 | MAIN | Simpson's paradox and ecological association | Menilai perubahan association akibat conditioning/aggregation | DESC-014 |
| ASSOC-017 | ANCHOR | Correlation is not causation | Membatasi klaim association dan prediction | THINK-007, ASSOC-015 |
| ASSOC-018 | ADV | Tetrachoric and polychoric correlation | Mengestimasi latent continuous association di balik binary/ordinal responses | ASSOC-004, MULTI-007 |
| ASSOC-019 | MAIN | Agreement: kappa and intraclass correlation | Membedakan agreement/reliability dari ordinary association | DATA-009, ASSOC-001 |

## Core learning requirement for active concepts

Coefficient yang dipilih harus memiliki definisi populasi/sampel, manual calculation, visual pattern, uncertainty, robustness, dan comparison. Node jangkar wajib memiliki counterexample.

## Practice menu — choose one at a time

- Hitung covariance, Pearson, Spearman, dan Kendall secara manual.
- Buat data linear, monotonic nonlinear, nonmonotonic, dan independent.
- Tunjukkan Pearson r mendekati nol pada hubungan kuat nonlinearly.
- Uji pengaruh satu outlier dan restricted range.
- Bandingkan association measures berdasarkan tipe data.
- Buat spurious correlation dengan confounder dan Simpson's paradox.

## Boss quest — Correlation Crime Scene

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Diberikan correlation dashboard yang menghasilkan klaim besar. Rekonstruksi pola data, pilih ukuran yang valid, periksa uncertainty, outlier, grouping, range restriction, confounding, dan tulis verdict association versus causation.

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
