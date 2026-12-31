# OC / ML Final Extraction Summary — SPD-20 PRO (`untitled #12.pcm`)

## Status: **`COMPLETE — ALL 15/15 VALIDATION CHECKS PASSED`**

- **Source PCM:** `E:\samples\untitled #12.pcm` (`161,189,888` bytes, `44,100 Hz`, `s16le`, 2-ch dual-mono, `913.775 s`, `0` clips)
- **Source SHA-256:** `28e00f53a4eb4253a7d26ff955188a1d691b6ea77fb0a2a80a921c4f07619988` (unchanged)
- **Output Root:** `E:\samples\output_corrected_OC_ML\`

## Export Counts

| Item | Count |
|---|---:|
| Expected SPD-20 PRO total (`OC001`–`OC033` + `ML001`–`ML059`) | `92` |
| Primary OC WAVs exported (`OC\`) | **`33`** (`20` High, `13` Medium) |
| Primary ML WAVs exported (`ML\`) | **`58`** (`53` High, `5` Medium) |
| **Total primary WAVs exported** | **`91`** |
| Duplicate WAVs in `EXTRA_REVIEW\` | **`1`** (`extra_dup_trigger26_oc026_o17_perc_hit_2.wav`, trigger `#26`) |
| Missing samples (not exported) | **`1`** (`ML025` / `M025_Bonang.wav`) |
| Unlisted ML samples included | **`4`** (`ml031_m31_glass`, `ml032_m32_iron_hammer`, `ml053_m53_acoustic_bass`, `ml054_m54_fingered_bass`) |
| Excluded out-of-category trigger | **`1`** (`#93` = `A001_DR-55_Claves.wav` / `AN001`, excluded) |
| Internal `ML058` pulses kept inside `ml058_m58_tb_303_bass.wav` | **`15`** (`orig #92`–`#106`) |

## Tail Preservation Audit (`92` WAVs)

- **`FULL_DECAY_CONFIRMED`:** **`49`**
- **`LIGHT_TAIL_AT_BOUNDARY`:** **`31`**
- **`TAIL_ACTIVE_AT_BOUNDARY_REVIEW`:** **`12`** (preserved up to `10 ms` before next trigger's attack; source tail still ringing when next pad fired)
- **Prematurely truncated by script:** **`0`**

## Manual Listening Queue

- **`13`** Medium-confidence OC samples (`9` PRO-only without SPD-20 refs + `#3, #4, #5, #22`)
- **`5`** Medium-confidence ML samples (Brass Hit Short/Long pairs `#70, #71, #73, #74, #75`)
- **`1`** duplicate pair confirmation (`#27` primary vs `#26` `EXTRA_REVIEW` for `oc026_o17_perc_hit_2`)
- **`12`** active-tail endings (see `manual_listening_required.md`)

## Reports Created (`output_corrected_OC_ML\reports\`)

1. `oc_ml_final_manifest.csv`
2. `duplicate_samples_report.md`
3. `missing_samples_report.md`
4. `unlisted_samples_report.md`
5. `manual_listening_required.md`
6. `tail_preservation_audit.md`
7. `export_validation_report.md`
8. `oc_ml_final_summary.md`
