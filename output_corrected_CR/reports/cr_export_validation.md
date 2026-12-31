# Independent Export Validation Report — CR (`cyramble.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`15/15`)**

Every exported WAV (`42` primary in `CR\` + `2` in `EXTRA_REVIEW\` = **`44` WAVs**) was independently re-opened from disk, header-parsed, and byte-verified against `E:\samples\cyramble.pcm`.

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | Source PCM SHA-256 unchanged | `PASS` | `7e784d2cc298de7f701e0e8f7d43b7287a696f7f71d94d87e91d37a6758fb3d5` |
| 2 | Exact CR primary count = 42 (no extra files) | `PASS` | `42/42` |
| 3 | Exact EXTRA_REVIEW count = 2 | `PASS` | `2/2` |
| 4 | Missing CR014 absent from CR/ | `PASS` | `True` |
| 5 | All 42 primary filenames match CR sample names.txt | `PASS` | `42/42` |
| 6 | No duplicate output filenames (all 44 WAVs) | `PASS` | `44/44` |
| 7 | Lowercase snake_case filenames (all 44 WAVs) | `PASS` | `44/44` |
| 8 | All SPD-20 C ref IDs & WAVs verified on disk | `PASS` | `36/36 (35 primary + 1 dup C20; C12 missing)` |
| 9 | Non-overlapping valid source boundaries | `PASS` | `True` |
| 10 | Non-zero WAV files | `PASS` | `44/44` |
| 11 | Valid 44.1 kHz / 16-bit / 2-ch PCM headers (tag 1) | `PASS` | `44/44` |
| 12 | Bit-exact raw PCM payload vs cyramble.pcm | `PASS` | `44/44` |
| 13 | Dual-mono stereo preserved (max |R - L| <= 3 LSB) | `PASS` | `44/44` |
| 14 | Zero clipping (0 source clips, 0 new clips) | `PASS` | `clipped_files=0` |
| 15 | C-category reference WAV folder untouched (36 WAVs) | `PASS` | `36/36` |

- **Source PCM:** `E:\samples\cyramble.pcm` (`115,290,112` bytes), SHA-256 unchanged: `7e784d2cc298de7f701e0e8f7d43b7287a696f7f71d94d87e91d37a6758fb3d5`
- **Reference WAVs untouched:** `36` WAVs in `C_Crash-Ride_Cymbals\`
- **Zero processing applied** (bit-exact raw PCM slices inside valid `44,100 Hz` 16-bit 2-ch dual-mono WAVs).
- **Bad items:** `0`
