# BD Category — Missing, Unlisted, and Spillover Samples Report

## Missing Expected Samples (`3`)

Recording `untitled #2.pcm` begins silently (`0.000–3.750 s` max peak `2` LSB) and starts directly on **`b004_Meat_Kick.wav`** (`O01`, `3.828 s`, `hp_wf = +0.738`):

1. **`bd001_b01_dry_kick`** (`b001_Dry_Kick.wav`) — **MISSING** (requires re-recording)
2. **`bd002_b02_dry_mid_kick`** (`b002_Dry_Medium_Kick.wav`) — **MISSING** (note: `untitled #3.pcm` tail trigger `O108` matched `b002` at `+0.829` — check `output_corrected_SN\EXTRA_REVIEW\extra_o108_eof_possible_bd001_or_extra.wav`)
3. **`bd003_b03_dry_hrd_kick`** (`b003_Dry_Hard_Kick.wav`) — **MISSING** (requires re-recording)

## Unlisted & Spillover Triggers Preserved in `EXTRA_REVIEW\` (`3`)

1. **`O08` (`14.795 s`)** → `b011_Vintage_Kick_2.wav` (`bd011` omitted from TXT, `hp_wf = +0.559`) → `EXTRA_REVIEW\extra_unlisted_bd011_b11_vintage_kick_2.wav`
2. **`O09` (`16.275 s`)** → Unlisted PRO-only kick slot (`bd012` omitted from TXT) → `EXTRA_REVIEW\extra_unlisted_bd012_pro_only_cand.wav`
3. **`O56` (`120.856 s`, `1,267 Hz`)** → Next-category spillover matching `SN001` (`sn001__mahogany_s` from `untitled #3.pcm`, `hp_wf = +0.6166`) → `EXTRA_REVIEW\extra_spillover_o56_sn001_mahogany_s.wav`
