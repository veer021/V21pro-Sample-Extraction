# HH Category — Final Execution Summary (`untitled #5.pcm`)

- **Expected sample count (`HH sample name.txt`):** `31` (`hh001`–`hh018`, `hh021`–`hh033`)
- **Raw detected islands:** `43` (`3` tiny `-49` to `-52 dBFS` reverb tail blips `#18→#17`, `#21→#20`, `#37→#36` merged cleanly)
- **Independent triggers exported:** `40` (`T01`–`T40`)
- **Confirmed primary WAVs exported (`HH\`):** **`30 / 31`** (`HIGH = 30`, verbatim official filenames)
- **`EXTRA_REVIEW\` WAVs preserved:** **`10`** (`2` unlisted `h019`/`h020`, `1` CR-78 long-sustain/dup `raw #36`, `1` clean dup `raw #43`, `4` layered dups `raw #39–#42`, `1` unlisted hit `raw #11`, `1` unknown `raw #38`)
- **Missing / unconfirmed expected name:** **`1`** (`hh032_h32_cr78_closehh`)
- **Validation result:** **`15/15 PASS`**
- **Source PCM SHA-256 unchanged:** `bfb9d8ead29338b0c77fb714d98110e8f63bb1770703306acb0ad45546864a57`
- **Clipping:** `4` source-baked ch samples (inside `EXTRA_REVIEW\extra_dup_raw42_layered_raw11_plus_hh003_clipped.wav` only); **`0` new clips**
- **Tail status (`40` WAVs):** `FULL_DECAY_CONFIRMED = 39`, `LIGHT_TAIL_AT_BOUNDARY = 1`, `TAIL_ACTIVE_AT_BOUNDARY_REVIEW = 0`

## Unresolved Items Requiring Owner Decision

1. **`hh032_h32_cr78_closehh`** — missing/unconfirmed (`raw #35` matches `h033_Open` at `wf=+0.964, env=0.998`; `raw #36` is a long `1.62 s` CR-78 sustain held in `EXTRA_REVIEW\`). Re-record `CR-78 Closed` if absent.
2. **`h019_Medium_Closed_Hi-Hat.wav` (`raw #22`) & `h020_Medium_Open_Hi-Hat.wav` (`raw #23`)** — exact SPD-20 matches found in PCM but omitted from `HH sample name.txt`; preserved in `EXTRA_REVIEW\` for optional promotion to `HH\`.
3. **`raw #11` (`40.678 s`) & `raw #38` (`152.469 s`)** — unlisted/unidentified hits in `EXTRA_REVIEW\` (`raw #11` is also layered onto duplicate re-takes `raw #39–#42`).
4. **`raw #43` (`180.709 s`)** — clean duplicate re-take of `HH003` (`raw #03` primary).
