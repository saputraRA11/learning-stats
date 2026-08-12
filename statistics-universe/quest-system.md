# Quest and Evidence System

## Prinsip utama

Satu quest adalah satu world case yang kecil dan selesai. Jangan menggabungkan seluruh node, banyak dataset, atau banyak metode dalam satu notebook.

Default scope:

- satu primary question;
- satu dataset atau simulation;
- maksimal satu anchor dan dua supporting concepts;
- satu primary analysis dan satu alternative/sensitivity check;
- satu notebook sebagai evidence.

## Learning loop — Technical ORBIT

1. **Orient — 10 XP:** nyatakan world, konsep aktif, question, population/process, unit, dan estimand/target.
2. **Understand — 15 XP:** jelaskan intuition, definition, formula/mekanisme, prerequisite, dan non-use case.
3. **Demonstrate — 20 XP:** kerjakan satu contoh manual atau simulation dengan ground truth dan cocokkan dengan teori.
4. **Build and Apply — 25 XP:** implementasikan konsep dengan Python yang terstruktur, lalu gunakan pada satu dataset/case.
5. **Diagnose — 20 XP:** tambahkan data checks/assertions, periksa satu assumption, dan buat satu failure/sensitivity check.
6. **Retrieve and Reflect — 10 XP:** jelaskan code serta hasil tanpa catatan, interpretasikan uncertainty, dan tulis apa yang belum dipahami.

Maksimum per case: **100 XP**. XP dicatat hanya setelah evidence knowledge, technical, dan analysis direview.

## Technical evidence minimum

- Notebook dapat di-`Restart Kernel and Run All`.
- Transformasi penting berada dalam step/function yang mudah diperiksa.
- Input utama divalidasi melalui dtype/range/category/shape checks yang relevan.
- Minimal satu hasil penting diverifikasi dengan manual result, simulation truth, assertion, atau alternative calculation.
- Random process memiliki seed; data path dan versions tercatat.
- Output library dijelaskan, bukan hanya ditampilkan.

## Kedalaman menurut node

| Type | Target | Minimum evidence ketika aktif |
|---|---:|---|
| `ANCHOR` | Level 5–6 | seluruh Technical ORBIT, unseen problem, dan delayed review |
| `MAIN` | Level 4–5 | Technical ORBIT; derivasi formal dapat diganti manual mechanism |
| `ADV` | Level 3–4 | orient, understand, satu demonstration, satu application/check |
| `EXPLORE` | Level 2–3 | intuition, use/non-use case, satu demonstration |

Concept table pada world adalah peta. Node yang tidak aktif tidak perlu dipaksa masuk notebook; gunakan waktu untuk memperkuat theory-to-code pada konsep aktif.

## Boss case

Boss case menguji pemilihan konsep dalam satu world, bukan menggabungkan seluruh isi world. Gunakan satu pertanyaan dan satu dataset/simulation. Notebook minimum memuat:

- question dan estimand/target;
- theory-selection reasoning;
- manual example atau simulation;
- reproducible analysis;
- assumptions dan diagnostic;
- failure/sensitivity atau satu alternative;
- interpretation, limitation, dan reflection.

## Anti-grinding rules

- Membaca tanpa retrieval tidak dihitung sebagai mastery.
- Kode yang berjalan tanpa reasoning bukan evidence konsep.
- Code yang panjang tetapi tidak terstruktur atau tidak divalidasi bukan technical mastery.
- Jangan menambah metode hanya agar notebook terlihat kompleks.
- Diagnostic dan interpretation tidak boleh dihilangkan.
- Case baru harus berbeda secara bermakna dari tutorial sebelumnya.

## Mastery gate

Sebuah konsep lulus jika learner dapat:

1. mengenali question yang sesuai;
2. menyatakan estimand/target;
3. menjelaskan mekanisme dan satu formula inti;
4. mengerjakan contoh kecil dan memverifikasinya lewat code;
5. menerapkan pada case baru dengan implementation yang reproducible;
6. membaca output, melakukan assertion/check, dan mengenali satu assumption/failure mode;
7. menginterpretasikan uncertainty dan membatasi claim.

Untuk `ANCHOR`, tambahkan unseen-problem assessment dan retention review setelah jeda.

## Badge utama

Badge adalah penanda review, bukan target yang harus dikejar sekaligus.

| Badge | Syarat ringkas |
|---|---|
| Data Cartographer | Boss case W00–W01 |
| Distribution Explorer | Boss case W02–W04 |
| Sampling Architect | Boss case W05 |
| Inference Investigator | Boss case W06–W07 |
| Correlation Skeptic | Boss case W08 |
| Model Diagnostician | Boss case W09–W10 |
| Experiment Strategist | Boss case W11 |
| Causal Reasoner | Boss case W12 |
| Robustness Engineer | Boss case W13 |
| Predictive Statistician | Boss case W17 |
| Statistical Communicator | Reproducibility and interpretation review W20 |
