# Independent Export Validation Report — TM (`untitled #4.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`14/14`)**

Every one of the **62 exported WAVs** (`56` primary in `TM\` + `6` in `EXTRA_REVIEW\`) was independently re-opened from disk, header-parsed, and byte-verified against its exact raw PCM slice in `E:\samples\untitled #4.pcm`.

| # | Check | Status | Detail |
| ---: | --- | :---: | --- |
| 1 | Source PCM SHA-256 unchanged | `PASS` | `1156f2218a6888601960eeb1e2c968696186ab16721a08d2283d768e80d8b295` |
| 2 | TM sample names.txt SHA-256 unchanged | `PASS` | `90b75d4e03b0c9e855b7bfe4e88f37d6f36acdcd9ef3250ab8a18ec03a0d8639` |
| 3 | All 40 T-category reference WAVs unchanged | `PASS` | `40/40 SHA-256 identical` |
| 4 | Exact TM primary file count = 56/56 (all TXT entries!) | `PASS` | `56/56` |
| 5 | Exact EXTRA_REVIEW file count = 6 (4 dups + 2 unlisted) | `PASS` | `6/6` |
| 6 | All 56 primary filenames match TM sample names.txt verbatim | `PASS` | `56/56 exact matches` |
| 7 | Unlisted t033 & t034 preserved in EXTRA_REVIEW/ | `PASS` | `2/2 preserved` |
| 8 | Non-overlapping source boundaries across all 62 WAVs | `PASS` | `62/62 non-overlapping` |
| 9 | All 62 WAV files non-zero | `PASS` | `62/62` |
| 10 | All 62 valid 44.1kHz/16-bit/2-ch PCM WAV headers | `PASS` | `62/62` |
| 11 | All 62 bit-exact raw PCM payload match | `PASS` | `62/62` |
| 12 | All 62 exact duration match | `PASS` | `62/62` |
| 13 | All 62 dual-mono stereo preserved (max |L-R| <= 3 LSB) | `PASS` | `62/62` |
| 14 | Zero NEW clipping introduced (all 56 primary TM WAVs clip-free!) | `PASS` | `source=2, exported=2, files=[('extra_dup_o33_tm031_t20_fusion_tom_2_clipped.wav', 2)]` |

## Integrity Guarantees

- **Source PCM:** `E:\samples\untitled #4.pcm` (`56,172,544` bytes), SHA-256 unchanged: `1156f2218a6888601960eeb1e2c968696186ab16721a08d2283d768e80d8b295`
- **Official naming list:** `E:\samples\TM sample names.txt` unchanged: `90b75d4e03b0c9e855b7bfe4e88f37d6f36acdcd9ef3250ab8a18ec03a0d8639`
- **Reference WAV folder untouched:** `40/40` WAVs in `Roland_SPD-20\t_Tom-Tom`
- **Processing applied:** **NONE** (bit-exact raw PCM slices inside `44,100 Hz` / `16-bit` / `2-ch` dual-mono `RIFF/WAVE` headers)
