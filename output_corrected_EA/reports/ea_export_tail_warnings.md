# EA Export Tail & Source-Limitation Warnings (`untitled #11.pcm`)

## Summary (`56` Exported WAVs: `55` Primary + `1` Duplicate `#41`)

- **`FULL_DECAY_CONFIRMED`:** **`45`** (includes `#40` `ea040_j39_large_gong.wav` = **`59.901 s`**, `end20 = 5 LSB / -70.8 dB`, and `#41` dup = `15.993 s`, `end20 = 1 LSB / -82.4 dB`)
- **`LIGHT_TAIL_AT_BOUNDARY`:** **`8`** (faint natural tail `-45` to `-55 dB` rel peak preserved up to `10 ms` before next attack)
- **`TAIL_ACTIVE_AT_BOUNDARY_REVIEW`:** **`3`** (preserved bit-exactly as present in the PCM)
- **Prematurely truncated by script:** **`0`**

## 1. Active-Tail & Background-Resonance Warnings (`3` — Preserved Bit-Exactly)

| Trig | EA # | Export File | Duration | End 20 ms (rel Peak) | Status |
|---:|---|---|---:|---:|---|
| `#12` | `EA012` | `ea012_j12_taiko_1.wav` | `4.720 s` | `143 LSB` (`-42.5 dB`) | `TAIL_ACTIVE_AT_BOUNDARY_REVIEW` |
| `#22` | `EA022` | `ea022_j22_jing_hard.wav` | `16.237 s` | `150 LSB` (`-38.8 dB`) | `TAIL_ACTIVE_AT_BOUNDARY_REVIEW` |
| `#23` | `EA023` | `ea023_j23_gengari_mute.wav` | `1.985 s` | `88 LSB` (`-43.5 dB`) | `TAIL_ACTIVE_AT_BOUNDARY_REVIEW` |

### Listening-Verified Source Limitations
- **`#12` (`ea012_j12_taiko_1.wav`, `4.719 s`):** Deep Taiko boom tapering smoothly (`304 → 154 LSB`, `-42.5 dB` rel peak) when `#13` (`Taiko 2`) fires. Zero `#13` attack bleed; faint room tail continues slightly past `4.72 s` in the source recording.
- **`#22` (`ea022_j22_jing_hard.wav`, `16.237 s`):** Resonant Korean *Jing* drone still audibly steady (`141–155 LSB`, `-38.8 dB` rel peak) when `#23` fires. Zero `#23` attack bleed; source recording ends early before complete silence.
- **`#23` (`ea023_j23_gengari_mute.wav`, `1.985 s`):** Own mute strike (~`0.15 s`) finishes cleanly, **but `#22` (`Jing Hard`)'s low drone bleeds continuously underneath all `1.985 s` (`124 → 88 LSB`, `-43.5 dB`)**. Preserved untouched per instructions; highest priority for a clean dry re-record if silence around the mute hit is desired.

## 2. Light Tails at Boundary (`8`)

| Trig | EA # | Export File | Duration | End 20 ms (rel Peak) | Status |
|---:|---|---|---:|---:|---|
| `#2` | `EA002` | `ea002_j02_atarigane.wav` | `1.329 s` | `18 LSB` (`-54.1 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#8` | `EA008` | `ea008_j08_shimetaiko_1.wav` | `3.616 s` | `49 LSB` (`-52.5 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#10` | `EA010` | `ea010_j10_matsuritaiko.wav` | `4.905 s` | `55 LSB` (`-51.2 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#13` | `EA013` | `ea013_j13_taiko_2.wav` | `6.792 s` | `53 LSB` (`-48.2 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#19` | `EA019` | `ea019_j19_jang_gu.wav` | `5.277 s` | `44 LSB` (`-55.4 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#21` | `EA021` | `ea021_j21_jing_soft.wav` | `22.541 s` | `58 LSB` (`-46.6 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#39` | `EA039` | `ea039_gong.wav` | `7.665 s` | `26 LSB` (`-52.0 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |
| `#54` | `EA053` | `ea053_j49_thai_gong.wav` | `44.426 s` | `48 LSB` (`-48.8 dB`) | `LIGHT_TAIL_AT_BOUNDARY` |

## 3. Notable Long Natural Decays Preserved Completely

- `ea040_j39_large_gong.wav` (`#40`, primary): **`59.901 s`** (`end20 = 5 LSB`, `-70.8 dB`) — `FULL_DECAY_CONFIRMED`
- `ea038_j38_large_t_tam.wav` (`#38`): **`49.749 s`** (`FULL_DECAY_CONFIRMED`)
- `ea037_j37_small_t_tam.wav` (`#37`): **`55.252 s`** (`FULL_DECAY_CONFIRMED`)
- `ea053_j49_thai_gong.wav` (`#54`): **`44.426 s`** (`FULL_DECAY_CONFIRMED`)
- `ea048_j44_rama_cymbal.wav` (`#49`): **`26.407 s`** (`FULL_DECAY_CONFIRMED`)
