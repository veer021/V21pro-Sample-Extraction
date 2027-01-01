# BD Category — Final Execution Summary (`untitled #2.pcm`)

- **Expected sample count (`BD sample names.txt`):** `53` (`bd001`–`bd010`, `bd013`–`bd055`)
- **Detected independent triggers:** `56` (`O01`–`O56`)
- **Confirmed primary WAVs exported (`BD\`):** **`50 / 53`** (`bd004`–`bd010`, `bd013`–`bd055`, verbatim official filenames)
- **`EXTRA_REVIEW\` WAVs preserved:** **`6`** (`2` unlisted `bd011`/`bd012` + `3` duplicates `O12, O16, O32` + `1` spillover `O56`/`SN001`)
- **Missing expected samples:** **`3`** (`bd001_b01_dry_kick`, `bd002_b02_dry_mid_kick`, `bd003_b03_dry_hrd_kick`)
- **Primary confidence breakdown (`50` exported):** `HIGH = 35`, `MEDIUM-HIGH = 15`
- **Validation result:** **`14/14 PASS`**
- **Source PCM SHA-256 unchanged:** `5cb07338bbdecfa57f6b17b964672382d50701d463478c3b2ef38db786abeede`
- **Clipping:** `4` source-baked ch samples preserved verbatim across `2` files; **`0` new clips**
- **Tail status (`56` WAVs):** `FULL_DECAY_CONFIRMED = 36`, `LIGHT_TAIL_AT_BOUNDARY = 9`, `TAIL_ACTIVE_AT_BOUNDARY_REVIEW = 11`

## Unresolved Items Requiring Owner Action

1. **`bd001_b01_dry_kick`, `bd002_b02_dry_mid_kick`, `bd003_b03_dry_hrd_kick`** — missing from `untitled #2.pcm` (`0.000–3.750 s` max peak `2` LSB; recording begins at `b004_Meat_Kick.wav`). Check `output_corrected_SN\EXTRA_REVIEW\extra_o108_eof_possible_bd001_or_extra.wav` as a possible `bd002` capture, and re-record any missing Dry Kicks.
2. **Unlisted `O08` (`b011_Vintage_Kick_2.wav` / `bd011`) & `O09` (`bd012` slot)** — preserved in `EXTRA_REVIEW\` if you want to promote them.
3. **Duplicates `O12`, `O16`, `O32`** — preserved in `EXTRA_REVIEW\`.
4. **Spillover `O56` (`120.856 s`)** — matches `SN001` (`sn001__mahogany_s` from `untitled #3.pcm`); preserved in `EXTRA_REVIEW\`.
