# Statistical Universe — Learn Statistics by World Case

## Tujuan

Direktori ini adalah sistem belajar statistik berbasis **world case**. Setiap case memakai satu pertanyaan utama, satu dataset atau simulation, sedikit konsep aktif, dan satu notebook yang dapat dijalankan ulang.

Targetnya adalah membentuk data scientist yang kuat pada tiga sisi sekaligus:

1. **Knowledge:** memahami konsep, matematika, asumsi, dan hubungan antarworld.
2. **Technical:** mampu menulis Python yang reproducible, terstruktur, tervalidasi, dan dapat di-debug.
3. **Analysis:** mampu memilih pendekatan, membaca pola, mendiagnosis kegagalan, dan membatasi conclusion.

Prinsipnya: **scope sempit, execution dalam**. Satu case tidak perlu banyak metode, tetapi konsep yang dipilih harus benar-benar dipahami dan diimplementasikan.

## Scope guard

- Daftar 21 world dan 444 concept nodes adalah **peta referensi**, bukan satu checklist yang harus dikerjakan sekaligus.
- Satu quest mengaktifkan maksimal satu anchor dan dua supporting concepts.
- Satu quest menggunakan satu primary question, satu dataset/simulation, dan satu notebook.
- Practice menu, specialization, dan integration case dikerjakan satu per satu setelah prerequisite relevan.
- Scope berhenti pada analysis, learning evidence, dan review pemahaman learner.

## Technical learning standard

Setiap notebook case harus menunjukkan:

- setup environment, seed, dan data path yang reproducible;
- data types, missingness, duplicates, range, serta consistency checks;
- minimal satu manual calculation atau ground-truth simulation;
- implementasi Python yang dibagi menjadi langkah atau function yang jelas;
- assertion/test sederhana untuk memvalidasi hasil penting;
- satu assumption diagnostic atau failure case;
- perbandingan hasil code dengan teori/intuition;
- interpretation dan reflection dalam kata-kata learner sendiri.

## Cara menggunakan sistem

1. Buka [skill-tree.md](skill-tree.md) dan pilih world aktif.
2. Pilih **satu** case question dan maksimal tiga konsep terkait.
3. Salin [task notebook](templates/task.ipynb), lalu pilih satu dataset dari [datasets.md](datasets.md) atau buat simulation kecil.
4. Ikuti learning loop pada [quest-system.md](quest-system.md): orient → understand → demonstrate → build/apply → diagnose → retrieve/reflect.
5. Jalankan notebook dari awal sampai akhir dan kerjakan closed-note assessment.
6. Perbarui [progress.md](progress.md) setelah hasil direview. Gunakan [mastery notebook](templates/mastery-card.ipynb) hanya jika satu konsep membutuhkan evidence tambahan.

## Tiga jalur penguasaan

| Jalur | Target | Aturan |
|---|---|---|
| Core Case | Fondasi statistik | Ikuti world berurutan; kuasai anchor yang benar-benar dipakai |
| Exploration Case | Mengenali metode lanjutan | Pilih satu branch ketika dibutuhkan, Level 2–3 cukup |
| Deep-dive Case | Mendalami minat | Pilih satu specialization, tidak wajib dua sekaligus |

## Status node

| Simbol | Status | Arti |
|---|---|---|
| `[ ]` | Locked | Prerequisite belum lulus |
| `[○]` | Available | Siap dipelajari |
| `[~]` | In progress | Evidence sedang dibangun |
| `[✓]` | Completed | Core case dan konsep aktif selesai |
| `[★]` | Mastered | Lulus unseen-problem dan diagnostic assessment |
| `[◆]` | Retained | Tetap lulus setelah delayed review |

## Tingkat mastery

| Level | Kemampuan |
|---:|---|
| 0 | Belum mengenali konsep |
| 1 | Mengenali tujuan, input, dan output |
| 2 | Menjelaskan intuisi dan definisi |
| 3 | Menghitung atau menurunkan contoh sederhana |
| 4 | Menerapkan dan menginterpretasikan pada data |
| 5 | Mendiagnosis asumsi, kegagalan, dan alternatif |
| 6 | Mengintegrasikan dengan teori lain pada masalah baru |
| 7 | Mengkritik, mengajarkan, memodifikasi, atau memperluas teori |

## Definisi selesai

XP dan checklist tidak cukup. Sebuah node menjadi `Mastered` hanya jika learner dapat menjelaskan konsep tanpa catatan, mengerjakan contoh kecil, menerapkannya pada case baru, mendiagnosis satu failure mode, dan membatasi interpretasi dengan benar.

## Struktur

```text
statistics-universe/
├── README.md
├── skill-tree.md
├── quest-system.md
├── coverage-registry.md
├── completeness-audit.md
├── datasets.md
├── progress.md
├── worlds/
├── quests/
├── projects/             # optional integration cases
├── portfolio/
└── templates/
```

## Batas klaim kelengkapan

Peta ini luas agar dapat dipakai sebagai referensi jangka panjang. Mulai dari W00–W02, lalu lanjutkan W03–W09 satu world pada satu waktu. W10–W20 dipilih sesuai kebutuhan belajar. Peta tidak mengklaim memuat setiap metode yang pernah diterbitkan.
