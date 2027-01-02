# HC Category — Missing, Unresolved, and Unlisted Samples Report

## Summary

- **Confirmed missing from PCM:** **`0`** (all 14 SPD-20-referenced samples `HC004–HC017` are present and verified; `HC001–HC003` are present as sequential PRO-only triggers; 4 triggers `O20–O23` remain for `HC018–HC020`).
- **Unresolved official names (not yet placed in `HC\`):** **`3`** (`HC018`, `HC019`, `HC020`) — held in `EXTRA_REVIEW\` across **`4`** candidate triggers (`O20–O23`) to avoid guessing.
- **Non-HC artifact trigger:** **`1`** (`O10`, `58.886 s`, `0.100 s`, `-21.26 dBFS`, ZCR `220.5 Hz` low-frequency thump/bump).
- **Duplicate trigger:** **`1`** (`O09`, duplicate of `O08` / `HC008`).

## Unresolved 4-for-3 Block (`O20–O23` vs `HC018–HC020`)

Official remaining names in `HC sample name.txt`:
1. `hc018_H15_chenchen_hh`
2. `hc019_H16_shekere_hh`
3. `hc020_H17_handcymbalhh`

Candidate triggers preserved in `EXTRA_REVIEW\` (none matched any SPD-20 `h_Hi-Hat_Cymbal` reference WAV):

| Trigger | Start (s) | Dur (s) | Peak (dBFS) | ZCR (Hz) | Tail Status | `EXTRA_REVIEW\` File |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `O20` | `92.101` | `1.990` | `-6.28` | `4569.7` | `FULL_DECAY_CONFIRMED` | `extra_review_o20_post_cr78_t92s_cand_hc018_to_hc020.wav` |
| `O21` | `95.727` | `1.167` | `-2.61` | `4715.6` | `FULL_DECAY_CONFIRMED` | `extra_review_o21_post_cr78_t95s_cand_hc018_to_hc020.wav` |
| `O22` | `97.947` | `3.158` | `-6.82` | `4543.7` | `FULL_DECAY_CONFIRMED` | `extra_review_o22_post_cr78_t97s_cand_hc018_to_hc020.wav` |
| `O23` | `102.188` | `1.513` | `-6.36` | `5071.4` | `TAIL_ACTIVE_AT_EOF_REVIEW` | `extra_review_o23_post_cr78_t102s_eof_cand_extra.wav` |
