# Independent Export Validation Report — BD (`untitled #2.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`14/14`)**

Every one of the **56 exported WAVs** (`50` primary in `BD\` + `6` in `EXTRA_REVIEW\`) was independently re-opened from disk, header-parsed, and byte-verified against its exact raw PCM slice in `E:\samples\untitled #2.pcm`.

| # | Check | Status | Detail |
| ---: | --- | :---: | --- |
| 1 | Source PCM SHA-256 unchanged | `PASS` | `5cb07338bbdecfa57f6b17b964672382d50701d463478c3b2ef38db786abeede` |
| 2 | BD sample names.txt SHA-256 unchanged | `PASS` | `3e3391a39c59e3e27490cadc4b2e3a06d3e5910e4f726886e498c0d0cd4d8bb9` |
| 3 | All 50 B-category reference WAVs unchanged | `PASS` | `50/50 SHA-256 identical` |
| 4 | Exact BD primary file count = 50/53 | `PASS` | `50/50` |
| 5 | Exact EXTRA_REVIEW file count = 6 | `PASS` | `6/6` |
| 6 | All 50 primary filenames match BD sample names.txt verbatim | `PASS` | `50/50 exact matches` |
| 7 | Missing BD001-BD003 omitted from BD/ (no guessing) | `PASS` | `0.000-3.750s max peak=2 LSB` |
| 8 | Non-overlapping source boundaries across all 56 WAVs | `PASS` | `56/56 non-overlapping` |
| 9 | All 56 WAV files non-zero | `PASS` | `56/56` |
| 10 | All 56 valid 44.1kHz/16-bit/2-ch PCM WAV headers | `PASS` | `56/56` |
| 11 | All 56 bit-exact raw PCM payload match | `PASS` | `56/56` |
| 12 | All 56 exact duration match | `PASS` | `56/56` |
| 13 | All 56 dual-mono stereo preserved (max |L-R| <= 3 LSB) | `PASS` | `56/56` |
| 14 | Zero NEW clipping introduced (only source-baked clips) | `PASS` | `source=4, exported=4, files=[('bd019_b18_deep_kick.wav', 2), ('bd028_b27_reverb_skick.wav', 2)]` |

## Integrity Guarantees

- **Source PCM:** `E:\samples\untitled #2.pcm` (`21,716,992` bytes), SHA-256 unchanged: `5cb07338bbdecfa57f6b17b964672382d50701d463478c3b2ef38db786abeede`
- **Official naming list:** `E:\samples\BD sample names.txt` unchanged: `3e3391a39c59e3e27490cadc4b2e3a06d3e5910e4f726886e498c0d0cd4d8bb9`
- **Reference WAV folder untouched:** `50/50` WAVs in `Roland_SPD-20\b_Bass_Drums`
- **Processing applied:** **NONE** (bit-exact raw PCM slices inside `44,100 Hz` / `16-bit` / `2-ch` dual-mono `RIFF/WAVE` headers)
