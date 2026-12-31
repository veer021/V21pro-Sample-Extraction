# Missing Samples Report — OC / ML Extraction (`untitled #12.pcm`)

## Confirmed Missing Samples (`1`)

| Sample Number | Category | Reference ID | Reference WAV | Expected Filename | Status | Action Taken |
|---|---|---|---|---|---|---|
| **`ML025`** | ML | `M25` | `M025_Bonang.wav` (`4.16 s`) | `ml025_m25_bonang.wav` | **`MISSING`** | **Not exported** (no substitution or fabricated WAV) |

### Verification Evidence for `ML025` (`M025_Bonang.wav`)
- Expected slot lies between trigger **`#58`** (`ml024_m24_yang_qin.wav`, `574.088 s`) and trigger **`#59`** (`ml026_m26_gender.wav`, `591.478 s`).
- Across the entire `17.390 s` gap, the 0.5 s peak envelope decays smoothly and monotonically from `11,570` down to `15 LSB` (with no attack jump).
- Sliding FFT cross-correlation of `M025_Bonang.wav` across `#58 → #59` peaked at **`wf = 0.339 @ 575.181 s`** (decay floor only).
- Full 93-trigger check confirmed `M025_Bonang.wav` was not recorded out-of-order anywhere else in `untitled #12.pcm` (top cross-matches `#48 = 0.796`, `#54 = 0.791`, `#39 = 0.747`, `#56 = 0.733` are all definitively matched to `M014`, `M020`, `M005`, `M022` at `wf = 0.953–0.996`).

## OC Missing Samples (`0`)

All **33 / 33** expected OC samples (`OC001`–`OC033`) were located and exported.

## Re-Recording Checklist Entry

- `ml025_m25_bonang` (`M25` / `ML025`) — **NOT_RECORDED** (needs fresh capture from SPD-20 PRO).
