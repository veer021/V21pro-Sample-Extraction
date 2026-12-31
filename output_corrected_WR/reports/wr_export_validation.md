# Independent Export Validation Report — WR (`untitled #10.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`13/13`)**

Every exported WAV (`41` primary in `WR\` + `3` duplicates in `EXTRA_REVIEW\` = **`44` WAVs**) was independently re-opened from disk, header-parsed, and byte-verified against `E:\samples\untitled #10.pcm`.

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | Source PCM SHA-256 unchanged | `PASS` | `5e704ff63c7b4af10b4fa6d529ce0dda69a7a16a400d86a051d8f3a67e329819` |
| 2 | Exact WR primary file count = 41 (no extra files) | `PASS` | `41/41` |
| 3 | Exact EXTRA_REVIEW file count = 3 (#20, #21, #31) | `PASS` | `3/3` |
| 4 | Skipped incomplete samples absent (WR001, WR004, WR010) | `PASS` | `True` |
| 5 | All 41 primary filenames match WR_sample_names_lowercase.txt | `PASS` | `41/41` |
| 6 | Lowercase snake_case filenames (all 44 WAVs) | `PASS` | `44/44` |
| 7 | 1:1 trigger mapping & non-overlapping boundaries | `PASS` | `unique=True, non_overlap=True` |
| 8 | Non-zero WAV files | `PASS` | `44/44` |
| 9 | Valid 44.1 kHz / 16-bit / 2-ch PCM headers (tag 1) | `PASS` | `44/44` |
| 10 | Bit-exact raw PCM payload vs untitled #10.pcm | `PASS` | `44/44` |
| 11 | Dual-mono stereo preserved (max |R - L| <= 3 LSB) | `PASS` | `44/44` |
| 12 | Zero clipped samples | `PASS` | `44/44` |
| 13 | F-category reference WAV folder untouched (38 WAVs) | `PASS` | `38/38` |

- **Source PCM:** `E:\samples\untitled #10.pcm` (`45,522,944` bytes), SHA-256 unchanged: `5e704ff63c7b4af10b4fa6d529ce0dda69a7a16a400d86a051d8f3a67e329819`
- **Reference WAVs untouched:** `38` WAVs in `F_African_MidEastern_Australian_Other_Percussion`
- **Zero processing applied** (no normalization, EQ, compression, denoising, pitch/time shift, resampling, fades, gating, or reverb).
- **Bad items found:** `0`
