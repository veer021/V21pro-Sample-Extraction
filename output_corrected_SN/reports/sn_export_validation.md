# Independent Export Validation Report — SN (`untitled #3.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`14/14`)**

Every one of the **108 exported WAVs** (`101` primary in `SN\` + `7` in `EXTRA_REVIEW\`) was independently re-opened from disk, header-parsed, and byte-verified against its exact raw PCM slice in `E:\samples\untitled #3.pcm`.

| # | Check | Status | Detail |
| ---: | --- | :---: | --- |
| 1 | Source PCM SHA-256 unchanged | `PASS` | `f21d5168cd011c06210e0db924597133f21269902ea0e492769bb71d91b239ea` |
| 2 | SN sample names.txt SHA-256 unchanged | `PASS` | `7af9e0b4e371a54b285e9aa5262978c2604871b1c7b8164eb23d82351cddfafa` |
| 3 | All 86 S-category reference WAVs unchanged | `PASS` | `86/86 SHA-256 identical` |
| 4 | Exact SN primary file count = 101/102 | `PASS` | `101/101` |
| 5 | Exact EXTRA_REVIEW file count = 7 | `PASS` | `7/7` |
| 6 | All 101 primary filenames match SN sample names.txt verbatim | `PASS` | `101/101 exact matches` |
| 7 | Unresolved sn053_s41_brshswish_sn omitted from SN/ (no guessing) | `PASS` | `Held as O052-O056 in EXTRA_REVIEW/` |
| 8 | Non-overlapping source boundaries across all 108 WAVs | `PASS` | `108/108 non-overlapping` |
| 9 | All 108 WAV files non-zero | `PASS` | `108/108` |
| 10 | All 108 valid 44.1kHz/16-bit/2-ch PCM WAV headers | `PASS` | `108/108` |
| 11 | All 108 bit-exact raw PCM payload match | `PASS` | `108/108` |
| 12 | All 108 exact duration match | `PASS` | `108/108` |
| 13 | All 108 dual-mono stereo preserved (max |L-R| <= 3 LSB) | `PASS` | `108/108` |
| 14 | Zero NEW clipping introduced (only source-baked clips) | `PASS` | `source=40, exported=40, files_count=11` |

## Integrity Guarantees

- **Source PCM:** `E:\samples\untitled #3.pcm` (`37,019,648` bytes), SHA-256 unchanged: `f21d5168cd011c06210e0db924597133f21269902ea0e492769bb71d91b239ea`
- **Official naming list:** `E:\samples\SN sample names.txt` unchanged: `7af9e0b4e371a54b285e9aa5262978c2604871b1c7b8164eb23d82351cddfafa`
- **Reference WAV folder untouched:** `86/86` WAVs in `Roland_SPD-20\S_Snare_Drum`
- **Processing applied:** **NONE** (bit-exact raw PCM slices inside `44,100 Hz` / `16-bit` / `2-ch` dual-mono `RIFF/WAVE` headers)
