# CR Category — Final Execution Summary (`cyramble.pcm`)

- **Expected sample count (`CR sample names.txt`):** `43` (`36` C-referenced + `7` PRO-only)
- **Detected independent triggers:** `44` (`O01`–`O44`)
- **Confirmed primary WAVs exported (`CR\`):** **`42 / 43`**
- **`EXTRA_REVIEW\` WAVs preserved:** **`2`** (`O25` dup `CR025` + `O44` closed Hi-Hat)
- **Missing expected samples:** **`1`** (**`CR014` / `cr014_c12_pgy_crach_c2.wav` / `C012_Pgy_Crash_Cymbal_2.wav`**)
- **Unmatched SPD-20 references:** **`1`** (`C012_Pgy_Crash_Cymbal_2.wav`)
- **Unlisted non-CR PCM triggers:** **`1`** (`O44`, closed Hi-Hat / *chik!*)
- **Duplicate takes preserved:** **`1`** (`O25`, duplicate of `CR025` `O24`)
- **Primary confidence breakdown (`42` exported):** `HIGH = 29`, `MEDIUM-HIGH = 10`, `MEDIUM = 3`, `LOW = 0`
- **Validation result:** **`15/15 PASS`**
- **Source PCM SHA-256 unchanged:** `7e784d2cc298de7f701e0e8f7d43b7287a696f7f71d94d87e91d37a6758fb3d5`
- **Clipping:** `0` source clips, `0` new clips
- **Tail status (`44` WAVs):** `FULL_DECAY_CONFIRMED = 35`, `LIGHT_TAIL_AT_BOUNDARY = 9`, `TAIL_ACTIVE_AT_BOUNDARY_REVIEW = 0`

## Unresolved Items

1. **`CR014` (`cr014_c12_pgy_crach_c2.wav` / `C012_Pgy_Crash_Cymbal_2.wav`)** — missing from `cyramble.pcm`; requires re-recording.
2. **`O25` (`extra_dup_o25_cr025_c20_ride_bell_c3.wav`)** — duplicate take of `CR025` (`O24`); preserved in `EXTRA_REVIEW\`.
3. **`O44` (`extra_unidentified_o44_closed_hihat_cand.wav`)** — closed Hi-Hat / *chik!* at `651.38 s` near EOF; non-CR.
