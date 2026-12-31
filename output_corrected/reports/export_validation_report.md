# Final Export Validation Report — `output_corrected`

> **Overall Status: PASS (14 / 14 Checks Passed)**  
> Bit-exact corrected export created cleanly in [`E:\samples\output_corrected\`](file:///E:/samples/output_corrected/). Source PCM, naming list, and previous `output/` directory were **not modified**.

## 1. Export Structure & Counts

```text
E:\samples\output_corrected\
├── AN\              19 WAV files (an001..an019 — byte-exact match to output/AN/)
├── DC\              50 WAV files (dc001..dc034, dc036..dc051; DC035 MISSING)
├── EXTRA_REVIEW\     2 WAV files (extra_trigger_20_dup_dc001.wav, extra_trigger_29_dup_dc008.wav)
└── reports\
    ├── final_export_manifest.csv
    ├── export_validation_report.md
    └── export_summary.txt
```

- **Total exported WAV files:** **`71`** (`27,033,960` bytes, `153.24 s` combined duration)
- **Format (verified on all 71 files):** `RIFF/WAVE`, uncompressed PCM (`format_tag = 1`), `44,100 Hz`, `16-bit signed LE`, `2-channel stereo` (dual-mono preserved), `176,400 B/s` (`1,411.2 kbps`)
- **Processing applied:** **NONE** (no pitch correction, resampling, normalization, compression, mono conversion, EQ, or fades)

## 2. Integrity & Validation Checks

| Check | Result |
| --- | :---: |
| `AN_count_19_exact_names` | **PASS** |
| `AN_byte_exact_match_previous_output` | **PASS** |
| `DC_count_50_exact_names_DC035_omitted` | **PASS** |
| `EXTRA_REVIEW_count_2_exact_names` | **PASS** |
| `DC001_mapped_to_trig_21` | **PASS** |
| `DC008_mapped_to_trig_28` | **PASS** |
| `DC035_documented_MISSING` | **PASS** |
| `PRO_only_8_samples_preserved` | **PASS** |
| `all_71_headers_PCM_44100_16bit_stereo` | **PASS** |
| `all_71_bit_exact_raw_pcm_match` | **PASS** |
| `no_stray_wavs` | **PASS** |
| `source_pcm_sha256_unchanged` | **PASS** |
| `naming_list_intact` | **PASS** |
| `old_output_dir_unchanged` | **PASS** |

## 3. Source & Legacy Preservation Verification

- Original PCM `untitled #13.pcm`: `35,897,344` bytes · SHA-256 `8fab642c4bf75b148457511f18c5942bc9c89dc2c945a8698967196487f2c667` (**UNCHANGED**)
- Naming list `SPD20_AN_DC_Sample_Names.txt`: `1,452` bytes (**UNCHANGED**)
- Previous `E:\samples\output\`: `AN=19`, `DC=51`, `EXTRA_REVIEW=1` (**UNCHANGED**)

## 4. Key Mapping Decisions & `MISSING` Documentation

- **`DC001`** (`dc001_d01_hand_clap_1.wav`) → Trigger **`#21`** (`#20` saved to `EXTRA_REVIEW/extra_trigger_20_dup_dc001.wav`).
- **`DC008`** (`dc008__claps.wav`) → Trigger **`#28`** (`#29` saved to `EXTRA_REVIEW/extra_trigger_29_dup_dc008.wav`).
- **`DC031–DC034`** (`d24–d27`) → Triggers **`#52A, #52B, #53, #54`** (`wf = 0.956–0.990`).
- **`DC035`** (`dc035_d28_techno_scene` / `d28`) → **`MISSING`** (omitted from `DC/`; no substitute trigger used).
- **8 SPD-20 PRO-only DC samples preserved:** `DC006` (`#26`), `DC007` (`#27`), `DC008` (`#28`), `DC009` (`#30`), `DC010` (`#31`), `DC011` (`#32`), `DC012` (`#33`), `DC050` (`#69`).

Complete per-file manifest (filenames, trigger IDs, frame boundaries, durations, peak dBFS, payload SHA-256, and full-file SHA-256) is in [final_export_manifest.csv](final_export_manifest.csv).
