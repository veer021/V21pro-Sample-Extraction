# Independent Export Validation Report — LT (`untitled #8.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`14/14`)**

Every exported WAV (`109` primary in `LT\` + `5` in `EXTRA_REVIEW\` = **`114` WAVs**) was independently re-opened from disk, header-parsed, and byte-verified against `E:\samples\untitled #8.pcm`.

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | Source PCM SHA-256 unchanged | `PASS` | `b296441a167befb4e58b0fef08edb9b04f618531dfe1024307c5e15ab3b43d8d` |
| 2 | Exact LT primary count = 109 (no extra files) | `PASS` | `109/109` |
| 3 | Exact EXTRA_REVIEW count = 5 | `PASS` | `5/5` |
| 4 | All 109 primary filenames match LT_sample names.txt | `PASS` | `109/109` |
| 5 | No duplicate output filenames (all 114 WAVs) | `PASS` | `114/114` |
| 6 | Lowercase snake_case filenames (all 114 WAVs) | `PASS` | `114/114` |
| 7 | All SPD-20 L ref IDs & WAVs verified on disk | `PASS` | `80/80 (80 WAVs in L folder untouched)` |
| 8 | Non-overlapping valid source boundaries | `PASS` | `True` |
| 9 | Non-zero WAV files | `PASS` | `114/114` |
| 10 | Valid 44.1 kHz / 16-bit / 2-ch PCM headers (tag 1) | `PASS` | `114/114` |
| 11 | Bit-exact raw PCM payload vs untitled #8.pcm | `PASS` | `114/114` |
| 12 | Dual-mono stereo preserved (max |R - L| <= 3 LSB) | `PASS` | `114/114` |
| 13 | Zero clipping (0 source clips, 0 new clips) | `PASS` | `clipped_files=0` |
| 14 | L-category reference WAV folder untouched (80 WAVs) | `PASS` | `80/80` |

- **Source PCM:** `E:\samples\untitled #8.pcm` (`70,012,928` bytes), SHA-256 unchanged: `b296441a167befb4e58b0fef08edb9b04f618531dfe1024307c5e15ab3b43d8d`
- **Reference WAVs untouched:** `80` WAVs in `L_Latin_Percussion_(Cuban_Brazilian)\`
- **Zero processing applied** (bit-exact raw PCM slices inside valid `44,100 Hz` 16-bit 2-ch dual-mono WAVs).
- **Bad items:** `0`
