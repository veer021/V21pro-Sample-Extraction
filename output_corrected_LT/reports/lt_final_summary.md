# LT Category — Final Execution Summary (`untitled #8.pcm`)

- **Expected sample count (`LT_sample names.txt`):** `109` (`lt001`–`lt111` minus omitted `lt053`, `lt054`)
- **Detected independent triggers:** `114`
- **Confirmed primary WAVs exported (`LT\`):** **`109 / 109`**
- **`EXTRA_REVIEW\` WAVs preserved:** **`5`** (`2` duplicates + `2` unlisted `lt053`/`lt054` + `1` stray hit `I093`)
- **Skipped expected samples:** **`0`**
- **Missing expected samples:** **`0`**
- **Unlisted extras:** **`3`** (`I052` `lt053` cand, `I053` exact `L029_Timbale_High.wav`, stray `I093`)
- **Duplicate takes preserved:** **`2`** (`I080d` `lt084`, `I092` `lt097`)
- **Primary confidence breakdown:** `HIGH = 71`, `MEDIUM-HIGH = 9`, `MEDIUM = 29`, `LOW = 0`
- **Validation result:** **`14/14 PASS`**
- **Source PCM SHA-256 unchanged:** `b296441a167befb4e58b0fef08edb9b04f618531dfe1024307c5e15ab3b43d8d`
- **Clipping:** `0` source clips, `0` new clips
- **Tail status (`114` WAVs):** `FULL_DECAY_CONFIRMED = 50`, `LIGHT_TAIL_AT_BOUNDARY = 52`, `TAIL_ACTIVE_AT_BOUNDARY_REVIEW = 12`

## Items Flagged for Owner Decision (Non-Blocking)

1. **`lt053` (`I052`, `extra_unlisted_lt053_i052_timbale_high_cand.wav`)** & **`lt054` (`I053`, `extra_unlisted_lt054_l29_timbale_high.wav` — exact `L029_Timbale_High.wav`)**: omitted from `LT_sample names.txt`; preserved in `EXTRA_REVIEW\`.
2. **`lt084` duplicate take `I080d`** (`+2.47 dB` hotter, shorter `4.02 s` decay vs primary `I080c` `4.54 s`).
3. **`lt097` duplicate take `I092`** (`+0.90 dB` louder / `10.78 s` vs primary `I094` `10.29 s` with higher ref `wf=0.980` and cleaner post-tail silence).
4. **Stray hit `I093`** (`extra_unidentified_i093_between_berimbau.wav`).
