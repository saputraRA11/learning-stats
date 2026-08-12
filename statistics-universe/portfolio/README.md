# Notebook Evidence Guide

## Default: notebook-first

Gunakan satu `.ipynb` sebagai **single source of truth** untuk setiap world case. Notebook berfokus pada learning goal, problem formulation, theory/reasoning, data audit, implementation, diagnostics, failure case, interpretation, reflection, dan assessment checklist dalam urutan yang mudah direview.

```text
notebooks/
└── QUEST-ID-short-title.ipynb
```

File `.py` boleh digunakan sebagai alternatif ketika latihan lebih cocok sebagai simulation runner atau reproducible analysis script. Dalam kasus itu, sertakan entry point dan output review yang jelas.

Folder per concept ID dan pecahan file Markdown bersifat opsional, bukan default. Gunakan hanya jika satu notebook sudah terlalu besar, ada artefak yang memang perlu dipakai ulang, atau reviewer meminta format terpisah.

Evidence harus menunjukkan reasoning, bukan hanya output software. Jangan menyimpan data mentah sensitif di notebook.
