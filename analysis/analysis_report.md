# Raw PCM Analysis Report — `untitled #13.pcm`

> **Safety & Integrity Status:** The original file [`untitled #13.pcm`](file:///e:/samples/untitled%20%2313.pcm) was read strictly **read-only**. No WAV files have been exported, cropped, renamed, or deleted. All analysis outputs are stored in [`e:/samples/analysis/`](file:///e:/samples/analysis/).

---

## Executive Summary

1. **Raw PCM Format (Conclusive):** Headerless **16-bit signed little-endian (`s16le`)**, **2-channel interleaved stereo (`L, R, L, R, ...`)**, **dual-mono** content (`max |R − L| = 3 LSBs` across all `8,974,336` frames — `57.10%` exact zero difference, `40.97%` ±1 LSB).
2. **Sample Rate (Strongly Favored, Still Unconfirmed):** **44,100 Hz** is strongly supported over 48,000 Hz by equal-temperament harmonic tuning across 8 of 9 tested tonal peaks (`< 8 cents` error vs A4=440 Hz at 44.1 kHz, vs `40–48 cents` off at 48 kHz), plus a `128.50 BPM` loop period for the final techno loop (vs `139.86 BPM` at 48 kHz). Because raw PCM has no header, **exact sample rate remains unconfirmed** until verified against the recorder/DAW session.
3. **CRITICAL FINDING — 71 Distinct Triggers vs 70 Expected Names:**
   - A naive silence threshold (`peak > 40 LSB`, `min_gap = 13,230 frames`) falsely yields **70** segments by merging two completely different ~21 s sustained sounds (`52A` and `52B`) into one 42.5 s segment.
   - Spectral and envelope analysis proves there are **71 distinct triggers**:
     - `AN001–AN019` (Triggers `1–19`): **19/19 clean match**
     - `DC001–DC032` (Triggers `20–51`): **32/32 clean match**
     - **Ambiguous Zone (`52A, 52B, 53, 54`)**: **4 distinct ~20–22 s sustained sounds** (all with identical `−2.06 to −2.19 dB/s` exponential decay slopes, `RT60 ≈ 27–29 s @ 44.1 kHz`) for only **3 names** (`dc033_d26_auh_voice`, `dc034_d27_techno_chord`, `dc035_d28_techno_scene`).
     - `DC036–DC051` (Triggers `55–70`): **16/16 clean match**
4. **Recommendation:** Do **not** begin final cropping until you (a) confirm the recording sample rate, (b) listen to **`52A, 52B, 53, 54`** to resolve the 4-for-3 mismatch, and (c) approve tail-trim/overlap handling for long decays and tight transitions.

---

## 1. PCM File Properties

| Property | Measured Value |
| --- | --- |
| File path | `e:\samples\untitled #13.pcm` |
| Exact file size | `35,897,344` bytes (`34.234375 MiB` / `35.897344 MB`) |
| Exact power-of-2 factorization | `2^14 × 2,191` (`16,384 × 2,191` bytes — exact 16 KiB block alignment) |
| Divisibility | `% 2 = 0`, `% 4 = 0`, `% 8 = 0`, `% 16384 = 0`; **`% 3 = 1`**, **`% 6 = 4`** |
| SHA-256 checksum | `8fab642c4bf75b148457511f18c5942bc9c89dc2c945a8698967196487f2c667` |
| Header magic signatures | **None** (`RIFF`, `FORM`, `fLaC`, `OggS`, `ID3`, `MThd`, `caff`, `WAVE`, `AIFF` absent) |
| First 16 bytes (hex) | `03 00 02 00 02 00 02 00 01 00 02 00 01 00 01 00` (`s16le`: `3, 2, 2, 2, 1, 2, 1, 1`) |
| Last 16 bytes (hex) | `00 00 ff ff 00 00 00 00 00 00 01 00 00 00 00 00` (`s16le`: `0, -1, 0, 0, 0, 1, 0, 0`) |
| First / last non-zero byte offset | `0` / `35,897,338` |
| `s16le` sample range (whole file) | min = `-23,581` LSB, max = `+28,985` LSB (**0 clipped samples**; peak = **−1.07 dBFS**) |
| `s16le` exact zero samples | `3,796,260 / 17,948,672` (`21.15%`), vs `18.46%` shifted +1 byte |
| DC offset (`L` / `R`, whole file) | `−0.3116 LSB` / `−0.3116 LSB` (`−0.000951% FS`) |
| Stereo frame count (`4 B/frame`) | `8,974,336` frames (0 remainder) |

### 1.1 Byte-Level & Signal Format Evidence

**Byte-position entropy & zero-extension (repeats strictly every 2 bytes):**

| Position (mod 8) | Mean | `0x00` % | `0xFF` % | Unique values | Entropy (bits) | Role |
| --- | --- | --- | --- | --- | --- | --- |
| `0, 2, 4, 6` (even) | `100.12–100.15` | `21.28–21.30%` | `4.35–4.37%` | `256` | **`6.7405–6.7410`** | **LSB** |
| `1, 3, 5, 7` (odd) | `99.42–99.45` | `46.11–46.13%` | `24.34–24.35%` | `166` (overall `173`) | **`2.9321–2.9325`** | **MSB (signed two's complement)** |

- Odd bytes are dominated by `0x00` (`46.1%`) and `0xFF` (`24.3%`), the unmistakable signature of **signed 16-bit little-endian two's complement (`s16le`)** sign extension.
- `mod 3` shows uniform entropy (`5.1763–5.1767 bits`) and file size `% 3 = 1`, ruling out packed 24-bit PCM.

**Format hypothesis comparison (5 active 24,000-byte windows):**

| Format | Mono `r1` | Stereo `r1` (`L` / `R`) | `L–R` corr | Roughness (mono) | Mean (norm) | Max `\|x\|` | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`s16le`** | **`+0.9920`** | **`+0.9840 / +0.9840`** | **`+1.0000`** | **`0.0704`** | **`-0.00001`** | `0.0310` | **Most plausible (conclusive)** |
| `s32le` | `+0.9840` | `+0.9392 / +0.9391` | `+0.9842` | `0.1383` | `+0.00000` | `0.0310` | Artifact of 2 adjacent `s16le` words sharing MSB |
| `u16le` | `+0.9438` | `+0.8890 / +0.8894` | `+0.9983` | `0.0562` | `+0.01675` | `1.0000` | Ruled out (`0xFFFF` wraps to full-scale spike) |
| `s16be` | `+0.7117` | `+0.4333 / +0.4337` | `+0.9925` | `0.3305` | `-0.00263` | `1.0000` | Ruled out (byte-swapped roughness & spikes) |
| `s24le` / `s24be` | `-0.0002` | `+0.32 / +0.96` | `+0.008` | `1.22` | `-0.0008` | `1.0000` | Ruled out (no alignment; `% 3 = 1`) |
| `u8` / `s8` | `+0.266` / `+0.004` | `+0.71 / +0.96` | `+0.34 / +0.19` | `1.00 / 1.22` | — | `1.0000` | Ruled out |
| `f32le` / `f32be` | NaN/Inf present | — | — | — | — | `3.4e+38` | Ruled out (`37,947` / `69,785` samples `\|x\| > 10`) |

**Whole-file interleaving test (ALL `8,974,336` frame pairs, proving stereo dual-mono vs mono):**

| Pair difference `R[k] − L[k]` | Count | Percentage |
| --- | --- | --- |
| `−3` | `1,142` | `0.0127%` |
| `−2` | `82,553` | `0.9199%` |
| `−1` | `1,844,479` | `20.5528%` |
| **`0`** | **`5,124,134`** | **`57.0976%`** |
| `+1` | `1,832,119` | `20.4151%` |
| `+2` | `88,817` | `0.9897%` |
| `+3` | `1,092` | `0.0122%` |

- **Even-to-odd vs odd-to-even test:** Across the first 2,000,000 `s16le` words, `mean|x[2k+1] − x[2k]| = 0.430 LSB` (`590,437` exact equalities), while `mean|x[2k+2] − x[2k+1]| = 66.082 LSB` (`347,284` exact equalities) — a **154× asymmetry**. Even in the noisiest transient block (`frame 2,424,832`, `mean|L[k+1] − L[k]| = 3,859.68 LSB`), `mean|R[k] − L[k]| = 0.46 LSB`.
- **Conclusion:** This is **unquestionably 2-channel interleaved `s16le` stereo (`L, R, L, R`)** containing **dual-mono audio** (`max |R − L| = 3 LSBs`, ~−80.8 dBFS difference — consistent with a mono input/bus or TPDF-dithered dual-mono export). Note that even `dc015_d08_scratchstreo` has no stereo width in this recording.

![Raw PCM Format and Sample-Rate Diagnostics](06_pcm_format_diagnostics.png)

### 1.2 Duration Under Plausible Format & Sample-Rate Interpretations

| Interpretation | Frames (rem) | `22,050 Hz` | `32,000 Hz` | `44,100 Hz` | `48,000 Hz` | `88,200 Hz` | `96,000 Hz` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **16-bit stereo (4 B/fr) — PRIMARY** | `8,974,336` (0) | `406.999 s` (`6:47.0`) | `280.448 s` (`4:40.4`) | **`203.500 s` (`3:23.5`)** | `186.965 s` (`3:07.0`) | `101.750 s` (`1:41.8`) | `93.483 s` (`1:33.5`) |
| 16-bit mono (2 B/fr) *(ruled out)* | `17,948,672` (0) | `813.999 s` (`13:34.0`) | `560.896 s` (`9:20.9`) | `406.999 s` (`6:47.0`) | `373.931 s` (`6:13.9`) | `203.500 s` (`3:23.5`) | `186.965 s` (`3:07.0`) |
| 24-bit mono (3 B/fr) *(ruled out)* | `11,965,781` (1) | `542.666 s` | `373.931 s` | `271.333 s` | `249.287 s` | `135.666 s` | `124.644 s` |
| 24-bit stereo (6 B/fr) *(ruled out)* | `5,982,890` (4) | `271.333 s` | `186.965 s` | `135.666 s` | `124.644 s` | `67.833 s` | `62.322 s` |
| 32-bit stereo (8 B/fr) *(ruled out)* | `4,487,168` (0) | `203.500 s` | `140.224 s` | `101.750 s` | `93.483 s` | `50.875 s` | `46.741 s` |

### 1.3 Sample-Rate Assessment & Remaining Uncertainty

- **Strongly favored: `44,100 Hz`**
  - **Equal-temperament pitch tuning (A4 = 440 Hz):** High-resolution 32,768-pt FFTs with quadratic peak interpolation show **8 of 9 prominent tonal peaks** land within `0.0–7.5 cents` of exact equal-tempered notes at **`44,100 Hz`**, versus `40.6–48.4 cents` off at `48,000 Hz`:
    - `52A`: `784.01 Hz` (`G5 +0.0c`), `1,175.29 Hz` (`D6 +0.9c`), `1,397.85 Hz` (`F6 +1.2c`)
    - `52B`: `130.35 Hz` (`C3 −6.1c`), `196.19 Hz` (`G3 +1.7c`), `260.61 Hz` (`C4 −6.7c`), `1,563.86 Hz` (`G6 −4.6c`)
    - `53`: `1,393.97 Hz` (`F6 −3.7c`), `693.14 Hz` (`F5 −13.2c`)
    - `17` (`808_cowbell`): `553.37 Hz` (`C#5 −3.1c`), `834.23 Hz` (`G#5 +7.5c`), `1,106.50 Hz` (`C#6 −3.5c`)
    - `50` (`organ_chord`): `526.03 Hz` (`C5 +9.2c`)
  - **Exception to note:** Trigger `54` (`50.19 / 75.39 / 100.60 / 150.77 Hz @ 44.1 kHz`) lands closer to `A1/E2/A2/E3 (−7 to −12c)` at `48 kHz` than at `44.1 kHz` (`+42 to +46c`), likely because it is a detuned sub-harmonic/synth drone around 50 Hz.
  - **Loop tempo (`#70`):** Autocorrelation period = **`82,368` frames** (`r = +0.6729`) → **`128.50 BPM`** (4 beats) @ `44.1 kHz` vs **`139.86 BPM`** @ `48.0 kHz`. Both are plausible techno tempos, so tempo alone does not separate `44.1 kHz` from `48 kHz`.
  - **High-frequency anti-alias rolloff:** Bright noise sounds (`dance_shaker`, `808_maracas`, `909_h_clap`) maintain energy through band 14 (`0.4375–0.46875 cyc/smp`) and drop sharply only in band 15 (`0.46875–0.50 cyc/smp`), consistent with native `44.1 kHz` or `48 kHz` capture (not heavily oversampled 88.2/96 kHz).
  - **Noise floor spectrum:** Quiet tail (`frames 8,840,704–8,974,336`) is flat ~`±1 LSB` digital/dither floor with no obvious 50/60 Hz mains hum peak (highest bin is `0.014 LSB`, ~−127 dBFS).
- **What remains uncertain:**
  - Exact sample rate (`44,100 Hz` vs `48,000 Hz`, or any non-standard rate) cannot be proven 100% from headerless PCM bytes alone. Confirm from your recording software / hardware settings before exporting WAVs.
  - Whether the original SPD-20 PRO sound bank had true stereo panning/width (especially `dc015_d08_scratchstreo`) that was collapsed to dual-mono during capture.

---

## 2. Waveform & Amplitude-Envelope Visualizations

All plots show normalized linear waveform (top, dual-mono `L`) and `dBFS` peak/RMS envelopes (bottom, with dashed `thr = 40 LSB = −58.3 dBFS` line). Primary time axis is seconds at **`44.1 kHz`**; gray values in parentheses show equivalent seconds at **`48.0 kHz`**.

1. **[01_overview_full_waveform_envelope.png](01_overview_full_waveform_envelope.png)** — Full `8,974,336`-frame recording with all 71 triggers and the ambiguous `52A–54` zone shaded in red.
2. **[02_zoom_an001_to_an019.png](02_zoom_an001_to_an019.png)** — `AN001–AN019` (Triggers `1–19`), highlighting tight tail gaps `1→2`, `3→4`, and `7→8`.
3. **[03_zoom_dc001_to_dc032.png](03_zoom_dc001_to_dc032.png)** — `DC001–DC032` (Triggers `20–51`), highlighting dual-transient scratch gestures `#37` & `#38`.
4. **[04_zoom_ambiguous_52a_52b_53_54.png](04_zoom_ambiguous_52a_52b_53_54.png)** — **Critical zoom** of Triggers `52A, 52B, 53, 54`, showing four distinct `~20–22 s` decays and the `+49 dB` jump at `52B` (`frame 3,798,904`).
5. **[05_zoom_dc036_to_dc051.png](05_zoom_dc036_to_dc051.png)** — `DC036–DC051` (Triggers `55–70`), showing jungle rolls (`#67–#68`) and the sister techno loops (`#69` & `#70`).
6. **[06_pcm_format_diagnostics.png](06_pcm_format_diagnostics.png)** — Format autocorrelation, mod-8 byte entropy, whole-file `R − L` histogram, and `44.1 kHz` vs `48.0 kHz` pitch-tuning comparison.

![Full Recording Overview](01_overview_full_waveform_envelope.png)

![Critical Zoom: 52A, 52B, 53, 54](04_zoom_ambiguous_52a_52b_53_54.png)

---

## 3. Event Detection, Multi-Transients & Silence/Gap Analysis

### 3.1 Threshold Sensitivity (256-frame peak envelope)

| Peak Threshold (LSB / dBFS) | `g=4,096` | `g=6,144` | `g=8,192` | `g=10,240` | `g=12,288` | `g=16,384` | `g=20,480` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `15` (−66.8 dBFS) | `72` | `70` | `69` | `69` | `67` | `64` | `63` |
| `20` (−64.3 dBFS) | `74` | `72` | `71` | `71` | `69` | `66` | `63` |
| `40` (−58.3 dBFS) | `77` | `74` | `72` | `71` | `70` | `70` | `69` |
| `60` (−54.7 dBFS) | `80` | `76` | `74` | `72` | `71` | `70` | `70` |
| `100` (−50.3 dBFS) | `82` | `77` | `75` | `73` | `73` | `71` | `71` |

> **Why naive thresholding is misleading:** At `thr = 40, min_gap = 12,288–16,384 frames`, the detector outputs **70** segments purely by accident — because `52A`'s `−2.06 dB/s` tail is still at `48 LSB` when `52B` slams in at `13,408 LSB`, merging them into one 42.5 s block! Splitting `52A`/`52B` yields **71** true distinct audio triggers.

### 3.2 Internal Multi-Transients vs Separate Triggers

- **True separate triggers (NOT single multi-transient sounds):**
  - **`52A` vs `52B` (`frame 3,798,904`, `86.143 s @ 44.1 kHz`):** Spectral cosine similarity = **`0.1436`**; completely different pitches (`G5/D6/F6` vs `C3/G3/C4`), instantaneous **+49 dB** onset jump (`48 → 13,408 LSB`).
- **Single-sample internal multi-transients (do NOT split):**
  - **`#37` (`dc018_d11_scratchpush2`, `0.289 s @ 44.1 kHz`):** Two peaks (`7,817` → dip `1,187` at `+0.104 s` → `7,333` at `+0.163 s`), matching a single scratch push gesture.
  - **`#38` (`dc019_d12_scratchpull2`, `0.292 s @ 44.1 kHz`):** Symmetric two-lobe gesture (`11,307` → dip `2,027` at `+0.139 s` → `7,532` at `+0.186 s`), matching a single scratch pull gesture (`sim(37, 38) = 0.8103`).
  - **`#69` (`dc050__techno_lp_1`, `1.194 s @ 44.1 kHz`) & `#70` (`dc051_d43_techno_lp_2`, `11.240 s @ 44.1 kHz`):** Rhythmic multi-hit loops. `#69` and `#70` have spectral cosine similarity **`0.9947`** and RMS envelope cross-correlation **`+0.9518`** — `#69` resembles a short/choked version of the same loop pattern as `#70` (analogous to sister pairs `#20/#21` `sim=0.9914` and `#28/#29` `sim=0.9910`).

### 3.3 Silence / Gap Regions & Notable Low-Level Artifacts

- **Leading silence:** Frames `0 → 43,033` (`0.000 → 0.976 s @ 44.1 kHz`, `max peak = 38 LSB`, quiet floor `~1–2 LSB`).
- **Trailing silence:** Frames `8,789,504 → 8,974,336` (`199.309 → 203.500 s @ 44.1 kHz`, `4.19 s`). Contains one faint tail/bump peaking at **`40 LSB` (−58.3 dBFS)** around `frame 8,808,448` (`199.74 s`), then drops to `≤ 10 LSB` from `8,840,704` to EOF (`133,632 frames`, longest pure quiet run).
- **Inter-event gaps:** `58` of `70` inter-event gaps fall all the way to **`1 LSB`** (pure digital floor, `−90 dBFS`). Typical inter-onset spacing for `1–51` and `55–66` is **`0.8–1.2 s`** (median `50,432` frames = `1.144 s @ 44.1 kHz`).
- **Largest clean gaps:** Before `#21` (`2.401 s`), before `#53` (`2.676 s`, faint `25 LSB` tail bump at `fr 4,829,184`), before `#55` (`3.494 s`), before `#69` (`1.361 s`).
- **Tight / overlapping tail gaps (peak never reaches `≤ 2 LSB`):**
  - `1 → 2` (`0.549 s`, min `5 LSB`) — `dr_55_claves` tail decaying into `cr78_cowbell`.
  - `3 → 4` (`0.603 s`, min `4 LSB`) — `cr78_mtbeat` tail decaying into `cr78_guiro`.
  - `7 → 8` (`0.437 s`, min **`8 LSB`**) — `cr78_bongo` tail decaying into `cr78_claves`.
  - **`52A → 52B` (`0.009 s` below thr=40, min `48 LSB`)** — hard overlap of `52A` tail (~−56 dBFS) under `52B` onset.
  - **`53 → 54` (`0.983 s`, min `14 LSB`)** — `53` tail (~−67 dBFS) still decaying into `54` onset.

---

## 4. Comparison Against the 70 Ordered Names (`SPD20_AN_DC_Sample_Names.txt`)

- **Acoustic alignment checks confirm ordering:**
  - `an001..an008`: Classic DR-55 claves (`1,453 Hz`), CR-78 cowbell (`786 Hz`), metallic beat (`5,857 Hz`), guiro (`5,706 Hz`), tambourine (`4,414 Hz`), short bright maracas (`0.039 s`, `8,376 Hz`), low bongo (`592 Hz`), short claves (`0.056 s`, `2,326 Hz`).
  - `an012, an013, an014` (`808_cng2_h / m / l`): Dominant frequencies descend monotonically **`431 Hz → 291 Hz → 205 Hz`**.
  - `an015..an017`: `808_claves` (`2,670 Hz`), ultra-short bright `808_maracas` (`0.036 s`, `10,713 Hz`), classic `808_cowbell` (`553 / 834 Hz`).
  - `dc001..dc010` (`#20–#29`): Ten consecutive claps with cohesive mid-range centroid (`3.4–5.5 kHz`, roughness `0.16–0.26`).
  - `dc013..dc020` (`#32–#39`): Eight consecutive scratches (including symmetric dual-transient `#37/#38`).
  - `dc021..dc023` (`#40–#42`): Jungle hat, cymbal, and bright noise shaker (`roughness = 0.91`).
  - `dc032` (`#51`): Short bright distorted noise hit (`0.185 s`, `AIR = 38.5%`, `HI = 30.2%`), consistent with `dist_guitar`.
  - `dc048..dc049` (`#67–#68`): Low tonal roll (`junglerlkick`, `6.64 s`, `rough = 0.02`) and mid-band roll (`junglerlsnr`, `5.61 s`, `rough = 0.20`).
  - `dc050..dc051` (`#69–#70`): Two sister techno loops (`1.19 s` and `11.24 s`).

### 4.1 Critical Discrepancy: `52A, 52B, 53, 54` (4 Triggers vs 3 Names)

Between `#51` (`dc032_d25_dist_guitar`) and `#55` (`dc036_d29_synth_hit`), there are **3 names** (`dc033_d26_auh_voice`, `dc034_d27_techno_chord`, `dc035_d28_techno_scene`), but **4 distinct long-decay triggers**:

| Trigger ID | Onset (frame) | Time @ `44.1k` / `48k` | Dur @ `44.1k` | Peak (dBFS) | Decay Slope (`R²`) | Dominant Bands & Pitch (@ `44.1 kHz`) |
| --- | --- | --- | --- | --- | --- | --- |
| **`52A`** | `2,906,463` | `65.906 s` / `60.551 s` | `20.228 s` | `−4.54` | `−2.06 dB/s` (`0.982`) | **MID `85.6%`**: `G5` (`784 Hz`), `D6` (`1,175 Hz`), `F6` (`1,398 Hz`) |
| **`52B`** | `3,798,904` | `86.143 s` / `79.144 s` | `22.254 s` | `−7.76` | `−2.12 dB/s` (`0.976`) | **LOW `56.4%`, HI `25.7%`**: `C3/G3/C4/G6` power chord (`130/196/261/1,564 Hz`) |
| **`53`** | `4,898,287` | `111.072 s` / `102.048 s` | `21.903 s` | `−6.23` | `−2.10 dB/s` (`0.980`) | **MID `83.9%`**: shimmering `F5/F6` (`693/1,394 Hz`) |
| **`54`** | `5,907,531` | `133.958 s` / `123.074 s` | `20.502 s` | `−10.48` | `−2.19 dB/s` (`0.946`) | **LOW `56.8%`, MID `24.4%`**: deep drone (`50/75/101/151/478 Hz`) |

All pairwise spectral cosine similarities among `52A, 52B, 53, 54` are low (`0.059–0.316`), confirming they are **four distinct harmonic textures** (not an accidental double-trigger of the same exact waveform). Please listen to these four timestamps to confirm which three correspond to `dc033`, `dc034`, and `dc035` (and what the fourth trigger is).

---

## 5. Complete Candidate Trigger Table (All 71 Triggers)

The machine-readable full dataset (including exact `44.1 kHz`, `48.0 kHz`, and `32.0 kHz` timestamps, durations, gaps, peak levels, frequencies, and notes) is saved in **[candidate_triggers_71.csv](candidate_triggers_71.csv)**.

Summary of boundary confidence ratings:
- **HIGH (`62` triggers):** Clean onset/offset with `1–2 LSB` silence floor on both sides and unambiguous 1-to-1 name match.
- **MEDIUM (`5` triggers):** `#2`, `#4`, `#8` (minor `4–8 LSB` decaying tail overlap from prior event); `#69`, `#70` (sister techno loop pair; faint `40 LSB` post-tail bump after `#70`).
- **LOW (`4` triggers):** `52A`, `52B`, `53`, `54` — 4 distinct sustained triggers for 3 names (`dc033–dc035`), with tail overlap at `52A→52B` (`48 LSB`) and `53→54` (`14 LSB`).

| ID | Provisional Name | Onset (frame) | End `thr=40` | Onset @ `44.1k` | Onset @ `48k` | Dur @ `44.1k` | Gap @ `44.1k` (min LSB) | Peak (dBFS) | Conf. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `1` | `an001_a01_dr_55_claves` | `43,033` | `71,424` | `0.976 s` | `0.897 s` | `0.644 s` | `0.976 s` (`0`) | `−5.89` | HIGH |
| `2` | `an002_a02_cr78_cowbell` | `95,614` | `99,072` | `2.168 s` | `1.992 s` | `0.078 s` | `0.549 s` (`5`) | `−6.58` | **MEDIUM** |
| `3` | `an003_a03_cr78_mtbeat` | `141,211` | `166,656` | `3.202 s` | `2.942 s` | `0.577 s` | `0.956 s` (`1`) | `−6.66` | HIGH |
| `4` | `an004_a04_cr78_guiro` | `193,246` | `210,432` | `4.382 s` | `4.026 s` | `0.390 s` | `0.603 s` (`4`) | `−8.15` | **MEDIUM** |
| `5` | `an005_a05_cr78_tambrin` | `241,745` | `249,344` | `5.482 s` | `5.036 s` | `0.172 s` | `0.710 s` (`1`) | `−8.59` | HIGH |
| `6` | `an006_a06_cr78_maracas` | `290,367` | `292,096` | `6.584 s` | `6.049 s` | `0.039 s` | `0.930 s` (`1`) | `−5.87` | HIGH |
| `7` | `an007_a07_cr78_bongo` | `338,950` | `392,192` | `7.686 s` | `7.061 s` | `1.207 s` | `1.062 s` (`1`) | `−8.03` | HIGH |
| `8` | `an008_a08_cr78_claves` | `411,477` | `413,952` | `9.331 s` | `8.572 s` | `0.056 s` | `0.437 s` (`8`) | `−5.05` | **MEDIUM** |
| `9` | `an009_a09_707_cowbell` | `463,535` | `471,296` | `10.511 s` | `9.657 s` | `0.176 s` | `1.124 s` (`1`) | `−5.36` | HIGH |
| `10` | `an010_a10_727_agogo` | `513,148` | `519,936` | `11.636 s` | `10.691 s` | `0.154 s` | `0.949 s` (`1`) | `−1.07` | HIGH |
| `11` | `an011_a11_808_conga` | `563,267` | `637,952` | `12.772 s` | `11.735 s` | `1.694 s` | `0.983 s` (`1`) | `−5.82` | HIGH |
| `12` | `an012__808_cng2_h` | `663,112` | `670,976` | `15.037 s` | `13.815 s` | `0.178 s` | `0.571 s` (`1`) | `−14.09` | HIGH |
| `13` | `an013__808_cng2_m` | `712,501` | `725,760` | `16.156 s` | `14.844 s` | `0.301 s` | `0.942 s` (`1`) | `−15.41` | HIGH |
| `14` | `an014__808_cng2_l` | `760,509` | `786,176` | `17.245 s` | `15.844 s` | `0.582 s` | `0.788 s` (`1`) | `−13.37` | HIGH |
| `15` | `an015_a12_808_claves` | `810,478` | `856,064` | `18.378 s` | `16.885 s` | `1.034 s` | `0.551 s` (`1`) | `−7.63` | HIGH |
| `16` | `an016_a13_808_maracas` | `877,765` | `879,360` | `19.904 s` | `18.287 s` | `0.036 s` | `0.492 s` (`1`) | `−6.18` | HIGH |
| `17` | `an017_a14_808_cowbell` | `926,109` | `955,136` | `21.000 s` | `19.294 s` | `0.658 s` | `1.060 s` (`1`) | `−6.59` | HIGH |
| `18` | `an018_a15_808_h_clap` | `993,888` | `1,028,096` | `22.537 s` | `20.706 s` | `0.776 s` | `0.879 s` (`1`) | `−3.66` | HIGH |
| `19` | `an019_a16_909_h_clap` | `1,062,344` | `1,088,000` | `24.089 s` | `22.132 s` | `0.582 s` | `0.777 s` (`1`) | `−2.80` | HIGH |
| `20–51` | `dc001..dc032` *(all 32 HIGH)* | `1,132,695` | `2,869,760` | `25.685–64.889 s` | `23.598–59.617 s` | `0.063–0.750 s` | `0.610–2.401 s` (`1`) | `−19.9 to −2.4` | HIGH |
| **`52A`** | **UNRESOLVED (`dc033–dc035`)** | `2,906,463` | `3,798,528` | `65.906 s` | `60.551 s` | `20.228 s` | `0.832 s` (`1`) | `−4.54` | **LOW** |
| **`52B`** | **UNRESOLVED (`dc033–dc035`)** | `3,798,904` | `4,780,288` | `86.143 s` | `79.144 s` | `22.254 s` | `0.009 s` (`48`) | `−7.76` | **LOW** |
| **`53`** | **UNRESOLVED (`dc033–dc035`)** | `4,898,287` | `5,864,192` | `111.072 s` | `102.048 s` | `21.903 s` | `2.676 s` (`2`) | `−6.23` | **LOW** |
| **`54`** | **UNRESOLVED (`dc033–dc035`)** | `5,907,531` | `6,811,648` | `133.958 s` | `123.074 s` | `20.502 s` | `0.983 s` (`14`) | `−10.48` | **LOW** |
| `55–66` | `dc036..dc047` *(all 12 HIGH)* | `6,965,741` | `7,535,872` | `157.953–170.500 s` | `145.120–156.646 s` | `0.217–0.723 s` | `0.479–3.494 s` (`1`) | `−14.9 to −6.6` | HIGH |
| `67` | `dc048_d41_junglerlkick` | `7,567,099` | `7,859,968` | `171.590 s` | `157.648 s` | `6.641 s` | `0.708 s` (`1`) | `−6.62` | HIGH |
| `68` | `dc049_d42_junglerlsnr` | `7,907,168` | `8,154,624` | `179.301 s` | `164.733 s` | `5.611 s` | `1.070 s` (`1`) | `−6.71` | HIGH |
| `69` | `dc050__techno_lp_1` | `8,214,629` | `8,267,264` | `186.273 s` | `171.138 s` | `1.194 s` | `1.361 s` (`1`) | `−10.60` | **MEDIUM** |
| `70` | `dc051_d43_techno_lp_2` | `8,293,813` | `8,789,504` | `188.068 s` | `172.788 s` | `11.240 s` | `0.602 s` (`1`) | `−9.33` | **MEDIUM** |

*(Individual rows for `20–51` and `55–66` are in [candidate_triggers_71.csv](candidate_triggers_71.csv).)*

---

## 6. Decisions Needed Before Exporting Any WAVs

Please review and confirm:
1. **Sample rate:** Confirm **`44,100 Hz`** (or specify **`48,000 Hz`** / another rate from your recording setup).
2. **Channel format:** Export as **2-ch dual-mono WAV** (faithful to raw file) or **1-ch mono WAV** (halves size since `max |R − L| = 3 LSBs`)?
3. **Resolve the 4-for-3 mismatch (`52A, 52B, 53, 54`):** Listen at `65.9 s`, `86.1 s`, `111.1 s`, and `134.0 s` (@ 44.1 kHz) — or `60.6 s`, `79.1 s`, `102.0 s`, and `123.1 s` (@ 48 kHz) — and tell us which trigger maps to `dc033_d26_auh_voice`, `dc034_d27_techno_chord`, and `dc035_d28_techno_scene`, and whether the 4th trigger should be skipped or saved as an extra file.
4. **Tail & overlap policy:** Confirm preferred pre-roll (e.g., 1–2 ms before onset), tail threshold (e.g., `−60 dBFS` vs `−66 dBFS` vs full ring-out until next onset), and short fade-out at tight overlaps (`1→2`, `3→4`, `7→8`, `52A→52B`, `53→54`).

---

## Analysis Scripts & Artifacts in `e:\samples\analysis\`

- [analyze_pcm_format.py](analyze_pcm_format.py) — File size, header, byte-position entropy, and format hypothesis tests
- [check_mono_vs_stereo.py](check_mono_vs_stereo.py) — Whole-file mono vs stereo interleaving test
- [analyze_signal_and_events.py](analyze_signal_and_events.py) — Whole-file `L−R` histogram, noise/HF spectrum, 256-frame envelope & threshold grid
- [inspect_events_detail.py](inspect_events_detail.py) — Segment sensitivity, acoustic profile, loop autocorrelation
- [deep_event_analysis.py](deep_event_analysis.py) — All 70 base events + deep dive into long segments
- [check_event52_and_decay.py](check_event52_and_decay.py) — Event `52B` discovery, spectral peaks, exponential decay regression
- [verify_all_71_vs_70.py](verify_all_71_vs_70.py) — A4=440 tuning check (`44.1k` vs `48k`), `#69/#70` similarity, scratch dual-transients
- [check_similarity_and_details.py](check_similarity_and_details.py) — 71-trigger split, adjacent spectral similarity, tight gap audit
- [generate_visualizations.py](generate_visualizations.py) — Pure-Python PNG chart generator
- [export_csv_and_check.py](export_csv_and_check.py) — Exports `candidate_triggers_71.csv`
- [candidate_triggers_71.csv](candidate_triggers_71.csv) — Full 71-row table
- [envelope_256.json](envelope_256.json), [candidate_events_70.json](candidate_events_70.json), [candidate_triggers_71.json](candidate_triggers_71.json) — Machine-readable intermediate data
