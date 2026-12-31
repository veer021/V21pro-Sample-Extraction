# WR Skipped Samples — Re-Recording Required (`untitled #10.pcm`)

The following **`3`** expected WR samples were **intentionally excluded** from `output_corrected_WR\WR\` because manual listening confirmed source-level tail truncation/masking by the immediately following trigger in `untitled #10.pcm`. No incomplete audio was silently accepted.

| WR ID | Expected Filename | Source Trigger | Ref ID | Source Duration | End 20 ms (rel Peak) | Priority | Defect & Reason for Re-Recording |
|---|---|---:|---|---:|---:|---|---|
| **`WR001`** | `wr001_f01_shekere.wav` | `#1` (`2.312–3.508 s`) | `F01` | `1.196 s` | `553 LSB` (`-30.5 dB`) | **HIGH** | `SOURCE_TRUNCATION_AND_MASKING` — crisp shake attack, but **clearly audible beaded shimmer/hiss (`903 → 585 LSB`) is cut and masked right at `1.20 s`** when `#2` (`Djembe 1 Center`) fires. Re-record with at least `3–4 s` silent decay. |
| **`WR004`** | `wr004_f04_djembe_2.wav` | `#4` (`10.578–12.511 s`) | `F04` | `1.933 s` | `163 LSB` (`-37.5 dB`) | **MEDIUM** | `SOURCE_TRUNCATION_AND_MASKING` — warm hand-drum resonance (`276 → 171 LSB`) is **still softly audible when `#5` (`Djembe 3`) fires at `1.93 s`**. Re-record with `4–5 s` silent tail. |
| **`WR010`** | `wr010_f07_talking_d_down.wav` | `#10` (`28.249–30.263 s`) | `F07` | `2.014 s` | `168 LSB` (`-42.6 dB`) | **LOW-MEDIUM** | `SOURCE_TRUNCATION_AND_MASKING` (marginal) — faint talking drum low hum (`301 → 177 LSB`) is **cut/masked by `#11` (`Talking Drum 1 Up`) at `2.01 s`**. Excluded per strict policy; re-record with `4–5 s` silent decay. |
