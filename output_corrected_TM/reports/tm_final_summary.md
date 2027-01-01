# TM Category — Final Execution Summary (`untitled #4.pcm`)

- **Expected sample count (`TM sample names.txt`):** `56` (`tm001`–`tm043`, `tm046`–`tm058`)
- **Detected independent triggers:** `62` (`O01`–`O62`, `0` missed onsets)
- **Confirmed primary WAVs exported (`TM\`):** **`56 / 56`** (**100%**, `0` clips, verbatim official filenames)
- **`EXTRA_REVIEW\` WAVs preserved:** **`6`** (`4` exact duplicates `O14, O32, O33, O50` + `2` unlisted SPD-20 refs `O47/t033, O48/t034`)
- **Missing expected samples:** **`0`**
- **Primary confidence breakdown (`56` exported):** `HIGH = 34`, `MEDIUM-HIGH = 22`
- **Validation result:** **`14/14 PASS`**
- **Source PCM SHA-256 unchanged:** `1156f2218a6888601960eeb1e2c968696186ab16721a08d2283d768e80d8b295`
- **Clipping:** `2` source-baked ch samples isolated in `EXTRA_REVIEW\extra_dup_o33_tm031_t20_fusion_tom_2_clipped.wav`; **`0` clips in all `56` primary `TM\` WAVs**; **`0` new clips**
- **Tail status (`62` WAVs):** `FULL_DECAY_CONFIRMED = 14`, `LIGHT_TAIL_AT_BOUNDARY = 32`, `TAIL_ACTIVE_AT_BOUNDARY_REVIEW = 16`

## Optional Owner Review Items (Non-Blocking)

1. **`t033_Brush_Slap_Tom_1.wav` (`O47`) & `t034_Brush_Slap_Tom_2.wav` (`O48`)** — exact SPD-20 matches found in PCM but omitted from `TM sample names.txt` (`tm044`/`tm045`); preserved in `EXTRA_REVIEW\` if you want to promote them.
2. **Duplicate takes preserved in `EXTRA_REVIEW\`:** `O14` (`Studio Tom 2`, overlaps `O13` tail), `O32` (`Fusion Tom 1`), `O33` (`Fusion Tom 2`, clipped), `O50` (`analog_t1_hi`).
3. **Active tail boundaries:** See `tm_export_tail_warnings.md` for overlapping natural Tom decays cut cleanly right before the next pad trigger (no artificial fade-out applied).
