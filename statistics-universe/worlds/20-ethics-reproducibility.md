# W20 — Ethics, Reproducibility and Communication

## World goal

Mampu menghasilkan analisis yang auditable, jujur, aman, adil, dan dapat dipahami tanpa menyembunyikan uncertainty atau analytical choices.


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
| ETH-001 | ANCHOR | Reproducible workflow and provenance | Menghubungkan raw data, decisions, code, output, dan environment | THINK-012, DATA-016 |
| ETH-002 | ANCHOR | Researcher degrees of freedom and p-hacking | Menemukan analysis flexibility yang menginflasi evidence | TEST-015 |
| ETH-003 | MAIN | Preregistration and registered analysis plans | Memisahkan confirmatory dari exploratory decisions | EXP-001, ETH-002 |
| ETH-004 | ANCHOR | Publication and selective-reporting bias | Menilai evidence yang hilang atau hanya dilaporkan ketika menarik | TEST-015 |
| ETH-005 | ANCHOR | Privacy, consent, fairness, and harm | Menilai dampak pengumpulan dan penggunaan data terhadap manusia | DATA-016 |
| ETH-006 | MAIN | Data minimization and disclosure risk | Mengurangi exposure data sensitif | ETH-005 |
| ETH-007 | ANCHOR | Honest statistical visualization | Menghindari scale, encoding, dan selection yang menyesatkan | DESC-016 |
| ETH-008 | ANCHOR | Uncertainty and limitation communication | Menjelaskan estimate, interval, assumptions, dan unknowns | EST-011, THINK-011 |
| ETH-009 | MAIN | Technical reporting standards | Membuat methods/results dapat diaudit dan direplikasi | ETH-001 |
| ETH-010 | MAIN | Clear learning communication | Menjelaskan evidence tanpa menghapus nuance | THINK-008, ETH-008 |
| ETH-011 | MAIN | Model cards and datasheets | Mendokumentasikan intended use, data, performance, dan risks | DATA-016, SL-018 |
| ETH-012 | ADV | Open science and reproducibility audits | Menilai computational dan inferential reproducibility | ETH-001, ETH-004 |
| ETH-013 | MAIN | Fabrication, falsification, and analytical misconduct | Mengenali pelanggaran integritas di luar p-hacking | ETH-002, ETH-009 |
| ETH-014 | MAIN | Data governance, retention, and access control | Menetapkan ownership, minimization, retention, security, dan accountable access | ETH-005, ETH-006 |

## Core learning requirement for active concepts

W20 selalu aktif secara ringan. Setiap notebook cukup menyertakan provenance, reproducibility record, limitations, dan honest visualization yang relevan dengan case.

## Practice menu — choose one at a time

- Reproduce analysis dari clean environment atau documented setup.
- Pilih satu reproducibility atau ethics check yang relevan.
- Contoh: audit analysis flexibility, redesign satu misleading visualization, atau periksa privacy risk jika data sensitif.

## Boss quest — Auditable Learning Notebook

Batasi pada satu primary question dan satu primary concept. Pilih hanya calculation, diagnostic, atau sensitivity yang relevan dengan case.

Ambil satu world case sebelumnya. Jalankan ulang dari clean kernel, audit provenance dan satu ethical/reproducibility risk, lalu perbaiki uncertainty statement dan limitations.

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
