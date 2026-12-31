# Independent Export Validation Report — OC / ML (`untitled #12.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`15/15`)**

Every exported WAV file in `E:\samples\output_corrected_OC_ML\` was **independently re-opened from disk**, parsed byte-by-byte for its 44-byte RIFF/WAVE header, and compared bit-for-bit against its exact raw PCM slice in `E:\samples\untitled #12.pcm`.

## Validation Matrix

| # | Check | Status | Detail |
|---:|---|---|---|
| 1 | Source PCM SHA-256 unchanged | `PASS` | `28e00f53a4eb4253a7d26ff955188a1d691b6ea77fb0a2a80a921c4f07619988` |
| 2 | Exact OC file count = 33 (no extra files) | `PASS` | `33/33` |
| 3 | Exact ML file count = 58 (no extra files) | `PASS` | `58/58` |
| 4 | Exact EXTRA_REVIEW file count = 1 (dup #26) | `PASS` | `1/1` |
| 5 | ML025 (Bonang) NOT exported | `PASS` | `True` |
| 6 | 4 unlisted ML samples exported (M031, M032, M053, M054) | `PASS` | `True` |
| 7 | Trigger #93 (A001 Claves) NOT exported | `PASS` | `True` |
| 8 | 1:1 trigger mapping #1..#92 & non-overlapping boundaries | `PASS` | `unique=True, non_overlap=True` |
| 9 | Lowercase snake_case filenames | `PASS` | `92/92` |
| 10 | Non-zero WAV files | `PASS` | `92/92` |
| 11 | Valid 44.1 kHz / 16-bit / 2-ch PCM WAV headers (tag 1) | `PASS` | `92/92` |
| 12 | Bit-exact raw PCM payload vs untitled #12.pcm | `PASS` | `92/92` |
| 13 | Dual-mono stereo preserved (max |R - L| <= 3 LSB) | `PASS` | `92/92` |
| 14 | Zero clipped samples | `PASS` | `92/92` |
| 15 | SPD-20 reference WAV folders untouched (24 O + 74 M) | `PASS` | `O=24, M=74` |

## Output Folder Breakdown

| Folder | Expected WAVs | Verified WAVs | Notes |
|---|---:|---:|---|
| `output_corrected_OC_ML\OC\` | `33` | `33` | All `OC001`–`OC033` unique samples (`#27` primary for `OC026`) |
| `output_corrected_OC_ML\ML\` | `58` | `58` | `54` TXT + `4` unlisted (`M031, M032, M053, M054`); `ML025` omitted |
| `output_corrected_OC_ML\EXTRA_REVIEW\` | `1` | `1` | Duplicate `OC026` trigger `#26` |
| **Total exported WAVs** | **`92`** | **`92`** | **`91` primary + `1` duplicate** |

## Source & Reference Integrity

- Source PCM: `E:\samples\untitled #12.pcm` (`161,189,888` bytes)
- SHA-256 verified unchanged: `28e00f53a4eb4253a7d26ff955188a1d691b6ea77fb0a2a80a921c4f07619988`
- Reference WAV folders untouched: `o_Orchestral_Percussion` (`24` WAVs), `M_Melodic_Percussion_Melodic_Instruments` (`74` WAVs)
- No normalization, resampling, compression, EQ, noise reduction, pitch correction, mono conversion, or fades applied.
- Bad items found: **`0`**
