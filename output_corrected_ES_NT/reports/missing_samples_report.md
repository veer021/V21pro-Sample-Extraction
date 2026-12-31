# Missing, Unlisted & Uncertain Samples Report — PCM #14 (ES / NT)

## 1. Expected Samples Not Found (`0` Missing)
- **ES (`ES_NT_SAMPLE_names.txt`, 55 expected):** **`0` missing** — all `55` found and exported to `ES\`.
- **NT (`ES_NT_SAMPLE_names.txt`, 32 expected):** **`0` missing** — all `32` found and exported to `NT\`.

## 2. Unlisted ES Samples Found in PCM & Exported (`2`)
Both samples below were **recorded in `untitled #14.pcm`** inside block `#52` and match their original SPD-20 reference WAVs almost bit-for-bit, filling the exact numbering gap between `es052` and `es055` in `ES_NT_SAMPLE_names.txt`:

| Assigned Filename | PCM Trigger | Onset @ `44.1 kHz` | Matched SPD-20 Reference | Evidence |
| --- | :---: | ---: | --- | --- |
| `es053_e42_can_drum.wav` | **`#52B`** | `207.105 s` | `E042_Can_Drum.wav` | **`wf = 0.9859`** |
| `es054_e43_wah_g_down_1.wav` | **`#52C`** | `208.886 s` | `E043_Wah_Guitar_Down_1.wav` | **`wf = 0.9985`**, `spec = 0.9993` |

## 3. Samples With Lower / Unreferenced Matching Confidence (Manual Listening Recommended)
- **`es005`–`es015` (`11` PRO-only ES samples, `#5–#15`, Medium confidence):** No SPD-20 `E`-category reference WAV exists; placed by exact sequential order and acoustic centroids (`124–130 Hz` sub/drops, `2.7–7.1 kHz` snares, `4.6–10.1 kHz` noises, `239 Hz` tom drop).
- **`es042_e31_randomnoise1.wav`, `es043_e32_randomnoise2.wav`, `es045_e34_randomnoise4.wav` (`#42, #43, #45`, Low confidence):** Synthesized with random noise seeds; matched by order, duration, and spectral centroid.
- **`es039_e28_noiseaccent2.wav` (`#39`) vs `EXTRA_REVIEW/extra_trig38_possible_dup_es039_e28_noiseaccent2.wav` (`#38`):** Compare by ear to confirm `#39` is the cleaner primary take.
- **`nt031__voice_loop_1.wav` (`#85`, `2.15 s`):** PRO-only short loop; confirm intended length (not choked early).

## 4. Excluded Out-of-Scope Trailing Audio (`#87–#108`)
- `22` trailing triggers (`436.77–520.77 s`) belong to the **`R` (`r_Ambience_Reversed_Sounds`)** bank recorded after `NT032` and were intentionally excluded from `ES\` and `NT\`.
