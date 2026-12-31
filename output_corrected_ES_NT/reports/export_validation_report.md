# Export Validation Report — `output_corrected_ES_NT` (PCM #14)

> **Overall Status: PASS (8/8 Checks Passed)**  
> Source PCM `untitled #14.pcm` untouched (`SHA-256 = 6d009eef09ac28876e14668c62f720c8b127a43e6a2ee9e2f8735ede7d98d71b`).

## 1. Counts Summary

| Category | Expected (TXT) | Exported | Notes |
| --- | ---: | ---: | --- |
| **`ES/`** | `55` | **`57`** | `55` expected + `2` unlisted (`es053_e42_can_drum`, `es054_e43_wah_g_down_1`) |
| **`NT/`** | `32` | **`32`** | Exact 32/32 match to TXT |
| **`EXTRA_REVIEW/`** | `—` | **`4`** | `3` confirmed duplicates (`#50`, `#53`, `#73B`) + `1` possible dup (`#38`) |
| **Missing** | `—` | **`0`** | Zero expected ES or NT samples missing |
| **Total WAVs** | **`87`** | **`93`** | `62,224,236` bytes · `352.72 s` combined audio |

## 2. Format & Payload Integrity Verification

- Container / Encoding: `RIFF/WAVE`, uncompressed PCM (`format_tag = 1`)
- Sample rate / Bit depth / Channels / Bitrate: **`44,100 Hz` · `16-bit signed LE` · `2-ch dual-mono` · `1,411.2 kbps`**
- Processing applied: **NONE** (no normalization, compression, EQ, pitch correction, resampling, or fades)
- Payload equality: **93 / 93 bit-exact raw PCM slice match**
- Source-baked clipping preserved verbatim: **`3` stereo frames (`6` channel samples) total** (`es026_e15_chop.wav`: 1 frame / 2 ch samples at `fr 6,120,275`; `es050_e39_woody_1.wav`: 2 frames / 4 ch samples at `fr 8,822,325–26`); **0 new clips introduced**.

## 3. Automated Checks

| Check | Result |
| --- | :---: |
| `ES_count_57_55txt_plus_es053_es054` | **PASS** |
| `NT_count_32_exact_txt_match` | **PASS** |
| `EXTRA_REVIEW_count_4` | **PASS** |
| `all_93_headers_PCM_44100_16bit_stereo` | **PASS** |
| `all_93_bit_exact_raw_pcm_match` | **PASS** |
| `no_new_clipping_introduced` | **PASS** |
| `source_pcm_sha256_unchanged` | **PASS** |
| `naming_list_intact` | **PASS** |

## 4. Tail Preservation & Overlap Notes

- **`#18`** (`es018_e07_feedbackwave.wav`): End trough=8 LSB, final 10ms pk=15 LSB
- **`#19`** (`es019_e08_atmosphere.wav`): End trough=19 LSB, final 10ms pk=21 LSB
- **`#27A`** (`es027_e16_metal_1.wav`): Hidden overlap: next trigger (#27B) hits at fr 6,234,514; stopped cleanly before attack
- **`#48A`** (`es048_e37_drop.wav`): Hidden overlap: next trigger (#48B) hits at fr 8,733,185; stopped cleanly before attack
- **`#52A`** (`es052_e41_monster_drum.wav`): Hidden overlap: next trigger (#52B) hits at fr 9,133,312; stopped cleanly before attack
- **`#52B`** (`es053_e42_can_drum.wav`): Hidden overlap: next trigger (#52C) hits at fr 9,211,875; stopped cleanly before attack
- **`#59A`** (`nt003_n03_doorbell.wav`): Hidden overlap: next trigger (#59B) hits at fr 11,396,772; stopped cleanly before attack
- **`#59B`** (`nt004_n04_dog_bark.wav`): Hidden overlap: next trigger (#59C) hits at fr 11,476,008; stopped cleanly before attack
- **`#59C`** (`nt005_n05_bird.wav`): End trough=16 LSB, final 10ms pk=17 LSB
- **`#73A`** (`nt019_n19_thunder.wav`): Hidden overlap: next trigger (#73B) hits at fr 14,525,642; stopped cleanly before attack
- **`#73B`** (`extra_trig73B_dup_nt019_n19_thunder.wav`): End trough=16 LSB, final 10ms pk=21 LSB

Full per-file manifest (with start/end frames, timestamps, durations, peak dBFS, and SHA-256 hashes): [es_nt_final_export_manifest.csv](es_nt_final_export_manifest.csv).
