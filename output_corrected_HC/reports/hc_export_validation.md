# Independent Export Validation Report — HC (`untitled #6.pcm`)

**Overall Result:** **`ALL CHECKS PASSED` (`14/14`)**

Every one of the **23 exported WAVs** (`17` primary in `HC\` + `6` in `EXTRA_REVIEW\`) was independently re-opened from disk, header-parsed, and byte-verified against its exact raw PCM slice in `E:\samples\untitled #6.pcm`.

| # | Check | Status | Detail |
| ---: | --- | :---: | --- |
| 1 | Source PCM SHA-256 unchanged | `PASS` | `5935984aab1887577d91ad22e9fc8fabbd1a655f4a0bbd418be4259f8b23e794` |
| 2 | HC sample name.txt unchanged | `PASS` | `c15c9190168286c3705941e9b0768e44eca6092f690356d9e8dcaa6c45252fa0` |
| 3 | All 33 H-category reference WAVs unchanged | `PASS` | `33/33 SHA-256 identical` |
| 4 | Exact HC primary file count = 17 (no extra files) | `PASS` | `17/17` |
| 5 | Exact EXTRA_REVIEW file count = 6 (no extra files) | `PASS` | `6/6` |
| 6 | All 17 primary filenames match HC sample name.txt verbatim | `PASS` | `17/17 exact case-preserved matches` |
| 7 | Non-overlapping source boundaries across all 23 triggers | `PASS` | `23/23 non-overlapping` |
| 8 | Unresolved HC018-HC020 absent from HC/ (no guessing) | `PASS` | `HC018-HC020 held as O20-O23 in EXTRA_REVIEW/` |
| 9 | All 23 WAV files non-zero | `PASS` | `23/23` |
| 10 | All 23 valid 44.1kHz/16-bit/2-ch PCM WAV headers | `PASS` | `23/23` |
| 11 | All 23 bit-exact raw PCM payload match | `PASS` | `23/23` |
| 12 | All 23 exact duration match | `PASS` | `23/23` |
| 13 | All 23 dual-mono stereo preserved (max |L-R| <= 3 LSB) | `PASS` | `23/23` |
| 14 | Zero clipped samples across all 23 WAVs | `PASS` | `23/23 (source clips=0)` |

## Integrity Guarantees

- **Source PCM:** `E:\samples\untitled #6.pcm` (`18,292,736` bytes), SHA-256 unchanged: `5935984aab1887577d91ad22e9fc8fabbd1a655f4a0bbd418be4259f8b23e794`
- **Official naming list:** `E:\samples\HC sample name.txt` unchanged: `c15c9190168286c3705941e9b0768e44eca6092f690356d9e8dcaa6c45252fa0`
- **Reference WAV folder untouched:** `33` WAVs in `Roland_SPD-20\h_Hi-Hat_Cymbal`
- **Processing applied:** **NONE** (bit-exact raw PCM slices inside `44,100 Hz` / `16-bit` / `2-ch` dual-mono `RIFF/WAVE` headers)
