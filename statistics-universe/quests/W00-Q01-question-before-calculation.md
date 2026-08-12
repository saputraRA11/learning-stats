# W00-Q01 — Question Before Calculation

## Metadata

- Active concept IDs: `THINK-001`, `THINK-004`, `THINK-006`
- Supporting prerequisites used but not assessed here: `THINK-002`, `THINK-003`
- Quest type: Main Quest
- Difficulty: Newbie
- Maximum XP: 120
- Prerequisites: Tidak ada
- Unlocks: Concept nodes W00 lainnya

## Goal

Membuktikan bahwa learner mampu memahami konteks dan membentuk pertanyaan statistik sebelum menggunakan rumus atau software.

## Scenario

Pilih satu dataset yang sudah tersedia di workspace atau gunakan rekomendasi pertama dari [dataset catalog](../datasets.md). Jangan melakukan modelling. Perlakukan dataset sebagai world case untuk melatih pembentukan pertanyaan statistik sebelum calculation.

## Required work

### Orient — 20 XP

- [ ] Jelaskan konteks dataset dan siapa yang membuatnya.
- [ ] Definisikan arti satu baris.
- [ ] Tentukan target population dan observed sample.
- [ ] Identifikasi unit of observation dan unit of analysis.
- [ ] Buat data dictionary ringkas.

### Reason — 25 XP

- [ ] Tulis minimal dua descriptive questions.
- [ ] Tulis minimal dua inferential questions.
- [ ] Tulis minimal dua predictive questions.
- [ ] Tulis minimal dua causal questions.
- [ ] Pilih satu pertanyaan utama dan nyatakan estimand/target dengan tepat.
- [ ] Jelaskan mengapa statistic sampel tidak identik dengan parameter populasi.

### Build — 20 XP

- [ ] Gambarkan data-generating process dari dunia nyata sampai tabel.
- [ ] Buat contoh kecil lima baris untuk menunjukkan unit dan variable roles.
- [ ] Identifikasi sumber variability dan uncertainty.

### Interrogate — 30 XP

- [ ] Temukan minimal tiga sumber bias atau measurement risk.
- [ ] Jelaskan siapa/apa yang tidak masuk dataset.
- [ ] Tentukan pertanyaan yang tidak dapat dijawab.
- [ ] Buat satu contoh klaim association yang salah diubah menjadi causation.

### Transfer and communication — 25 XP

- [ ] Tulis learning summary maksimal dua halaman.
- [ ] Tulis technical appendix yang memuat population, sample, unit, estimand, DGP, uncertainty, dan limitations.
- [ ] Jelaskan hasil tanpa catatan selama lima menit.

## Required evidence

Satu notebook `W00-Q01-<dataset>.ipynb` sebagai single source of truth. Notebook wajib memuat section berikut:

- question charter;
- data dictionary;
- DGP diagram;
- bias and limitations;
- learning summary;
- technical appendix;
- closed-note self-assessment dan review status.

File Markdown terpisah boleh dibuat jika diminta reviewer, tetapi bukan requirement default.

## Mastery rubric

| Dimension | Fail | Pass |
|---|---|---|
| Question | Kabur atau langsung memilih metode | Population, unit, target, dan claim type jelas |
| Estimand | Hanya menyebut kolom | Quantity dan target population terdefinisi |
| DGP | Hanya menjelaskan file | Menjelaskan proses selection dan measurement |
| Bias | Daftar generik | Terhubung dengan mekanisme dataset |
| Claim | Association dianggap causation | Batas descriptive/inferential/predictive/causal jelas |
| Communication | Hanya jargon | Makna dan limitations dapat dipahami |

Quest lulus hanya jika seluruh dimensi `Pass`. Setelah lulus, tautkan notebook di `../progress.md`. Mastery status per concept dapat dicatat langsung pada review section notebook dan review queue di `progress.md`; mastery-card terpisah bersifat opsional.
