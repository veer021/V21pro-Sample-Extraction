# V21 Pro Sample Extraction

Analysis scripts, sample counting metadata, reference-matching outputs, manifests, and validation reports for extracting individual samples from headerless raw PCM recordings into bit-exact `RIFF/WAVE` files (`44,100 Hz`, 16-bit signed little-endian, 2-channel dual-mono).

> **Audio files excluded:** All `*.pcm` and `*.wav` files (including source recordings, `Roland_SPD-20/` reference WAVs, and exported WAV folders) are excluded from version control via [`.gitignore`](.gitignore). This repository tracks the Python scripts, sample name lists, JSON/CSV manifests, PNG diagnostics, and Markdown reports.

## Source Format & Extraction Principles

- **Raw PCM format:** Headerless 16-bit signed little-endian (`s16le`), 2-channel interleaved stereo (dual-mono), `44,100 Hz` (verified in [`analysis/analysis_report.md`](analysis/analysis_report.md)).
- **Export format:** Uncompressed `RIFF/WAVE` (`format_tag = 1`), `44,100 Hz`, 16-bit signed LE, 2-channel stereo (`1,411.2 kbps`).
- **Processing applied:** None — exported slices are bit-exact raw PCM payloads with no normalization, EQ, compression, denoising, resampling, pitch correction, fades, or mono conversion.
- **Safety:** Source PCM files and SPD-20 reference WAV folders were treated strictly read-only, with SHA-256 checksum verification before and after export.

## Processed Categories Summary

Totals across the 8 corrected export folders: **626** primary WAVs + **27** `EXTRA_REVIEW` WAVs (**653** total exported WAVs).

| Categories | Source PCM | Naming List | Output Directory | Primary | `EXTRA_REVIEW` | Total WAVs | Missing / Skipped | Validation | Key Report |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | :---: | --- |
| **AN / DC** | `untitled #13.pcm` | [`SPD20_AN_DC_Sample_Names.txt`](SPD20_AN_DC_Sample_Names.txt) | `output_corrected/` | 69 (19 AN, 50 DC) | 2 | 71 | 1 missing (`DC035`) | 14/14 PASS | [`export_validation_report.md`](output_corrected/reports/export_validation_report.md) |
| **ES / NT** | `untitled #14.pcm` | [`ES_NT_SAMPLE_names.txt`](ES_NT_SAMPLE_names.txt) | `output_corrected_ES_NT/` | 89 (57 ES*, 32 NT) | 4 | 93 | 0 missing | 8/8 PASS | [`export_validation_report.md`](output_corrected_ES_NT/reports/export_validation_report.md) |
| **OC / ML** | `untitled #12.pcm` | [`OC_ML sample names.txt`](OC_ML%20sample%20names.txt) | `output_corrected_OC_ML/` | 91 (33 OC, 58 ML**) | 1 | 92 | 1 missing (`ML025`) | 15/15 PASS | [`oc_ml_final_summary.md`](output_corrected_OC_ML/reports/oc_ml_final_summary.md) |
| **EA** | `untitled #11.pcm` | [`EA_sample_names_lowercase.txt`](EA_sample_names_lowercase.txt) | `output_corrected_EA/` | 55 | 1 | 56 | 0 missing | 15/15 PASS | [`ea_export_validation.md`](output_corrected_EA/reports/ea_export_validation.md) |
| **WR** | `untitled #10.pcm` | [`WR_sample_names_lowercase.txt`](WR_sample_names_lowercase.txt) | `output_corrected_WR/` | 41 | 3 | 44 | 3 skipped (`WR001`, `WR004`, `WR010`) | 13/13 PASS | [`wr_export_validation.md`](output_corrected_WR/reports/wr_export_validation.md) |
| **IN** | `untitled #9.pcm` | [`IN_sample_names_lowercase.txt`](IN_sample_names_lowercase.txt) | `output_corrected_IN/` | 130 | 9 | 139 | 9 skipped (`IN045`, `IN091–IN098`) | 13/13 PASS | [`in_export_validation.md`](output_corrected_IN/reports/in_export_validation.md) |
| **LT** | `untitled #8.pcm` | [`LT_sample names.txt`](LT_sample%20names.txt) | `output_corrected_LT/` | 109 | 5 | 114 | 0 missing | 14/14 PASS | [`lt_final_summary.md`](output_corrected_LT/reports/lt_final_summary.md) |
| **CR** | `cyramble.pcm` | [`CR sample names.txt`](CR%20sample%20names.txt) | `output_corrected_CR/` | 42 | 2 | 44 | 1 missing (`CR014`) | 15/15 PASS | [`cr_final_summary.md`](output_corrected_CR/reports/cr_final_summary.md) |

\* `ES/` includes 55 expected samples plus 2 unlisted samples (`es053_e42_can_drum`, `es054_e43_wah_g_down_1`).  
\*\* `ML/` includes 4 unlisted samples (`ml031_m31_glass`, `ml032_m32_iron_hammer`, `ml053_m53_acoustic_bass`, `ml054_m54_fingered_bass`).

`output/` contains the earlier legacy AN/DC export validation report ([`output/reports/export_validation.md`](output/reports/export_validation.md)) and is superseded by `output_corrected/`.

## Repository Layout

```text
.
├── .gitignore                        # Excludes *.pcm and *.wav
├── *_sample_names*.txt               # Target sample naming lists per category
├── analysis/                         # Detection, reference matching, and audit scripts/reports
│   ├── *.py, *.json, *.png, *.md     # Initial untitled #13.pcm (AN/DC) analysis & plots
│   ├── CR_COUNTING/
│   ├── EA_COUNTING/
│   ├── ES_NT_COUNTING/
│   ├── IN_COUNTING/
│   ├── LT_COUNTING/
│   ├── OC_ML_COUNTING/
│   └── WR_COUNTING/
├── output/reports/                   # Legacy AN/DC validation report
├── output_corrected/reports/         # Corrected AN/DC manifests & audit reports
├── output_corrected_CR/reports/      # CR manifests & audit reports
├── output_corrected_EA/reports/      # EA manifests & audit reports
├── output_corrected_ES_NT/reports/   # ES/NT manifests & audit reports
├── output_corrected_IN/reports/      # IN manifests & audit reports
├── output_corrected_LT/reports/      # LT manifests & audit reports
├── output_corrected_OC_ML/reports/   # OC/ML manifests & audit reports
└── output_corrected_WR/reports/      # WR manifests & audit reports
```

## Source PCM Checksums (SHA-256)

| Source File | SHA-256 |
| --- | --- |
| `untitled #13.pcm` | `8fab642c4bf75b148457511f18c5942bc9c89dc2c945a8698967196487f2c667` |
| `untitled #14.pcm` | `6d009eef09ac28876e14668c62f720c8b127a43e6a2ee9e2f8735ede7d98d71b` |
| `untitled #12.pcm` | `28e00f53a4eb4253a7d26ff955188a1d691b6ea77fb0a2a80a921c4f07619988` |
| `untitled #11.pcm` | `c6e43cb99dcac8feb1998b3697256e3f3a5227af4094471f038e30dac4696a1b` |
| `untitled #10.pcm` | `5e704ff63c7b4af10b4fa6d529ce0dda69a7a16a400d86a051d8f3a67e329819` |
| `untitled #9.pcm` | `8a7b8d6cca5014190239a78c8cac5ad86410aa6e1c1a4f74e2f294b6de5a72fa` |
| `untitled #8.pcm` | `b296441a167befb4e58b0fef08edb9b04f618531dfe1024307c5e15ab3b43d8d` |
| `cyramble.pcm` | `7e784d2cc298de7f701e0e8f7d43b7287a696f7f71d94d87e91d37a6758fb3d5` |
