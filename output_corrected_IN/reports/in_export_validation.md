# Independent Export Validation Report — IN (`untitled #9.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`13/13`)**

Every exported WAV (`130` primary in `IN\` + `9` in `EXTRA_REVIEW\` = **`139` WAVs**) was independently re-opened from disk, header-parsed, and byte-verified against `E:\samples\untitled #9.pcm`.

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | Source PCM SHA-256 unchanged | `PASS` | `8a7b8d6cca5014190239a78c8cac5ad86410aa6e1c1a4f74e2f294b6de5a72fa` |
| 2 | Exact IN primary file count = 130 (no extra files) | `PASS` | `130/130` |
| 3 | Exact EXTRA_REVIEW file count = 9 | `PASS` | `9/9` |
| 4 | Skipped unresolved samples absent from IN/ (IN045, IN091–IN098) | `PASS` | `True` |
| 5 | All 130 primary filenames match IN_sample_names_lowercase.txt | `PASS` | `130/130` |
| 6 | Lowercase snake_case filenames (all 139 WAVs) | `PASS` | `139/139` |
| 7 | Non-overlapping source boundaries | `PASS` | `True` |
| 8 | Non-zero WAV files | `PASS` | `139/139` |
| 9 | Valid 44.1 kHz / 16-bit / 2-ch PCM headers (tag 1) | `PASS` | `139/139` |
| 10 | Bit-exact raw PCM payload vs untitled #9.pcm | `PASS` | `139/139` |
| 11 | Dual-mono stereo preserved (max |R - L| <= 3 LSB) | `PASS` | `139/139` |
| 12 | Zero NEW clipping introduced (only pre-existing source clips) | `PASS` | `pre-existing clipped files=[('in079__khanjira_fuh.wav', 2), ('in109__udukai_1.wav', 4), ('in110__udukai_2.wav', 2)]` |
| 13 | i-category reference WAV folder untouched (34 WAVs) | `PASS` | `34/34` |

- **Source PCM:** `E:\samples\untitled #9.pcm` (`86,564,864` bytes), SHA-256 unchanged: `8a7b8d6cca5014190239a78c8cac5ad86410aa6e1c1a4f74e2f294b6de5a72fa`
- **Reference WAVs untouched:** `34` WAVs in `i_Indian_Percussion`
- **Zero processing applied** (bit-exact raw PCM slices inside valid `44,100 Hz` 16-bit 2-ch dual-mono WAVs).
- **Bad items found:** `0`
