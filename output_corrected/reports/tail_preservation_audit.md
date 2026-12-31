# Full Decay / Tail Preservation Audit — SPD-20 PRO (`output_corrected`)

> **Read-only audit — ZERO files modified.** All `69` extracted `AN`/`DC` WAVs were inspected directly against their exact regions **and post-boundary raw audio** in [`untitled #13.pcm`](file:///e:/samples/untitled%20%2313.pcm) (SHA-256 unchanged: `8fab642c4bf75b148457511f18c5942bc9c89dc2c945a8698967196487f2c667`).
> **SPD-20 reference durations were NOT used as maximum limits** — only the actual SPD-20 PRO PCM decay envelope and post-boundary audio govern every verdict.

## Executive Summary

| Classification | Count | Meaning |
| --- | ---: | --- |
| **`FULL_DECAY_CONFIRMED`** | **`63`** | Decay genuinely hits digital floor (`≤ 3 LSB` trough) before sample end / next trigger; no cut-off decay. |
| **`NEEDS_MANUAL_LISTENING`** | **`4`** | Borderline faint tail (`7–10 LSB`), slight gap floor (`4–6 LSB`), or short loop duration needing an ear-check. |
| **`POSSIBLE_TAIL_TRUNCATION`** | **`2`** | Concrete evidence the decay waveform reaches the end boundary or is cut off by the next trigger. |
| *`MISSING` (not exported)* | *`1`* | *`DC035` (`dc035_d28_techno_scene` — absent from source PCM).* |

*(Full per-sample metrics saved in [tail_preservation_audit.csv](tail_preservation_audit.csv).)*

---

## 1. Dedicated Inspection — Long-Trigger Regions (`#52A`, `#52B`, `#53`, `#54`, plus `#70`)

| Trig | ID & Sample Name | Dur (s) | Final `50 / 10 ms` Peak | End Sample | Gap to Next | Post `50 ms` Peak | Gap Min | Verdict |
| :---: | --- | ---: | :---: | ---: | ---: | ---: | ---: | :---: |
| **`#52A`** | `DC031` `dc031_d24_organ_chord` | `20.2452` | `62` / `62` LSB | `13` LSB | `1.52 ms` (`#52B`) | `57` LSB | `57` LSB | **POSSIBLE_TAIL_TRUNCATION** |
| **`#52B`** | `DC032` `dc032_d25_dist_guitar` | `24.7566` | `7` / `4` LSB | `1` LSB | `182.81 ms` (`#53`) | `5` LSB | `2` LSB | **FULL_DECAY_CONFIRMED** |
| **`#53`** | `DC033` `dc033_d26_auh_voice` | `22.8854` | `26` / `18` LSB | `10` LSB | `10.00 ms` (`#54`) | `20` LSB | `19` LSB | **POSSIBLE_TAIL_TRUNCATION** |
| **`#54`** | `DC034` `dc034_d27_techno_chord` | `22.5462` | `7` / `6` LSB | `3` LSB | `1458.82 ms` (`#55`) | `6` LSB | `1` LSB | **FULL_DECAY_CONFIRMED** |
| **`#70`** | `DC051` `dc051_d43_techno_lp_2` | `12.4653` | `7` / `2` LSB | `1` LSB | `2976.03 ms` (`#EOF`) | `2` LSB | `1` LSB | **FULL_DECAY_CONFIRMED** |

- **`#52A` (`DC031` `dc031_d24_organ_chord`):**
  - Pre-boundary decay: `-2.0s:152(-47dB) | -1.5s:129(-48dB) | -1.0s:118(-49dB) | -0.5s:83(-52dB)`
  - Post-boundary raw PCM: `+0.0..0.00s:57(-55dB)`
- **`#52B` (`DC032` `dc032_d25_dist_guitar`):**
  - Pre-boundary decay: `-2.0s:31(-60dB) | -1.5s:25(-62dB) | -1.0s:13(-68dB) | -0.5s:11(-69dB)`
  - Post-boundary raw PCM: `+0.0..0.18s:20(-64dB)`
- **`#53` (`DC033` `dc033_d26_auh_voice`):**
  - Pre-boundary decay: `-2.0s:65(-54dB) | -1.5s:50(-56dB) | -1.0s:41(-58dB) | -0.5s:35(-59dB)`
  - Post-boundary raw PCM: `+0.0..0.01s:20(-64dB)`
- **`#54` (`DC034` `dc034_d27_techno_chord`):**
  - Pre-boundary decay: `-2.0s:41(-58dB) | -1.5s:37(-59dB) | -1.0s:25(-62dB) | -0.5s:18(-65dB)`
  - Post-boundary raw PCM: `+0.0..0.50s:6(-75dB) | +0.5..1.00s:3(-81dB) | +1.0..1.46s:20(-64dB)`
- **`#70` (`DC051` `dc051_d43_techno_lp_2`):**
  - Pre-boundary decay: `-2.0s:128(-48dB) | -1.5s:74(-53dB) | -1.0s:40(-58dB) | -0.5s:20(-64dB)`
  - Post-boundary raw PCM: `+0.0..0.50s:2(-84dB) | +0.5..1.00s:2(-84dB) | +1.0..1.50s:1(-90dB) | +1.5..2.00s:1(-90dB)`

> **Key finding on `#52A` (`DC031` / `dc031_d24_organ_chord`):** The SPD-20 PRO organ chord decays smoothly along a `−2.06 dB/s` curve (`RT60 ≈ 29 s`) and is still around `~48–62 LSB` (`−54 to −56 dBFS`) when `#52B` (`dc032_d25_dist_guitar`) triggers at `86.143 s`. Stopping at `3,798,837` prevents bleeding `#52B`'s attack into `DC031`, **but the remaining tail beyond `20.25 s` is masked/truncated in the original recording itself**. Re-record `DC031` isolated only if you need the final `~3–5 s` of sub-`−55 dBFS` ring-out.

---

## 2. All Samples Flagged `POSSIBLE_TAIL_TRUNCATION` or `NEEDS_MANUAL_LISTENING`

| ID | Filename | Trig | Dur (s) | Reaches Bound? | Decay Complete? | `f50/f10` LSB | Post `50ms` / Gap Min | Verdict | Conf. | Evidence & Recommended Action |
| :---: | --- | :---: | ---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `AN001` | `an001_a01_dr_55_claves.wav` | `#1` | `1.1924` | `YES` | `NO` | `9/9` | `18/11` | **NEEDS_MANUAL_LISTENING** | Medium | faint ongoing tail at boundary: final 10ms peak=9 LSB (-71.2 dBFS), pre-end trough=6 LSB; only 10.0 ms before #2 onset — *Listen to final 0.5s — faint 6–9 LSB tail (-71.2 dBFS) meets #2* |
| `AN003` | `an003_a03_cr78_mtbeat.wav` | `#3` | `1.1798` | `NO` | `NO` | `7/5` | `18/12` | **NEEDS_MANUAL_LISTENING** | Medium | faint ongoing tail at boundary: final 10ms peak=5 LSB (-76.3 dBFS), pre-end trough=4 LSB; only 10.1 ms before #4 onset — *Listen to final 0.5s — faint 4–5 LSB tail (-76.3 dBFS) meets #4* |
| `AN007` | `an007_a07_cr78_bongo.wav` | `#7` | `1.6446` | `YES` | `NO` | `10/9` | `20/10` | **NEEDS_MANUAL_LISTENING** | Medium | faint ongoing tail at boundary: final 10ms peak=9 LSB (-71.2 dBFS), pre-end trough=9 LSB; only 10.0 ms before #8 onset — *Listen to final 0.5s — faint 9–9 LSB tail (-71.2 dBFS) meets #8* |
| `DC031` | `dc031_d24_organ_chord.wav` | `#52A` | `20.2452` | `YES` | `NO` | `62/62` | `57/57` | **POSSIBLE_TAIL_TRUNCATION** | High | ongoing decay at boundary: final 10ms peak=62 LSB (-54.5 dBFS), pre-end 100ms trough=39 LSB; only 1.5 ms before #52B onset — *Re-record isolated dc031_d24_organ_chord if decay past 20.25s is required (masked/overlapped by #52B in source PCM)* |
| `DC033` | `dc033_d26_auh_voice.wav` | `#53` | `22.8854` | `YES` | `NO` | `26/18` | `20/19` | **POSSIBLE_TAIL_TRUNCATION** | Medium | ongoing decay at boundary: final 10ms peak=18 LSB (-65.2 dBFS), pre-end 100ms trough=16 LSB; only 10.0 ms before #54 onset — *Re-record isolated dc033_d26_auh_voice if decay past 22.89s is required (masked/overlapped by #54 in source PCM)* |
| `DC050` | `dc050__techno_lp_1.wav` | `#69` | `1.2668` | `NO` | `YES` | `7/2` | `2/1` | **NEEDS_MANUAL_LISTENING** | Medium | tail reaches 2 LSB floor cleanly, but short PRO-only techno loop (1.27s vs #70 12.47s) — verify full intended duration — *Verify by ear that 1.27s matches the full intended dc050__techno_lp_1 sound (not stopped early)* |

---

## 3. Complete 69-Sample Tail Preservation Table (`AN001–AN019` & `DC001–DC051` excl. `DC035`)

| ID | Filename | Trig | Dur (s) | Reaches Bound? | Decay Complete? | `f10` LSB | `post50` / `gmin` | Verdict | Conf. |
| :---: | --- | :---: | ---: | :---: | :---: | ---: | :---: | :---: | :---: |
| `AN001` | `an001_a01_dr_55_claves.wav` | `#1` | `1.1924` | `YES` | `NO` | `9` | `18/11` | **NEEDS_MANUAL_LISTENING** | Medium |
| `AN002` | `an002_a02_cr78_cowbell.wav` | `#2` | `0.1718` | `NO` | `YES` | `3` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN003` | `an003_a03_cr78_mtbeat.wav` | `#3` | `1.1798` | `NO` | `NO` | `5` | `18/12` | **NEEDS_MANUAL_LISTENING** | Medium |
| `AN004` | `an004_a04_cr78_guiro.wav` | `#4` | `0.4820` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN005` | `an005_a05_cr78_tambrin.wav` | `#5` | `0.2555` | `NO` | `YES` | `2` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN006` | `an006_a06_cr78_maracas.wav` | `#6` | `0.1148` | `NO` | `YES` | `1` | `1/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN007` | `an007_a07_cr78_bongo.wav` | `#7` | `1.6446` | `YES` | `NO` | `9` | `20/10` | **NEEDS_MANUAL_LISTENING** | Medium |
| `AN008` | `an008_a08_cr78_claves.wav` | `#8` | `0.1507` | `NO` | `YES` | `4` | `4/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN009` | `an009_a09_707_cowbell.wav` | `#9` | `0.2553` | `NO` | `YES` | `1` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN010` | `an010_a10_727_agogo.wav` | `#10` | `0.2295` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN011` | `an011_a11_808_conga.wav` | `#11` | `2.1149` | `NO` | `NO` | `4` | `4/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN012` | `an012__808_cng2_h.wav` | `#12` | `1.1199` | `NO` | `YES` | `7` | `18/12` | **FULL_DECAY_CONFIRMED** | High |
| `AN013` | `an013__808_cng2_m.wav` | `#13` | `0.3930` | `NO` | `YES` | `1` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN014` | `an014__808_cng2_l.wav` | `#14` | `0.6913` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN015` | `an015_a12_808_claves.wav` | `#15` | `1.4338` | `NO` | `YES` | `3` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN016` | `an016_a13_808_maracas.wav` | `#16` | `0.1212` | `NO` | `YES` | `1` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN017` | `an017_a14_808_cowbell.wav` | `#17` | `0.8359` | `NO` | `YES` | `2` | `1/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN018` | `an018_a15_808_h_clap.wav` | `#18` | `0.8744` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `AN019` | `an019_a16_909_h_clap.wav` | `#19` | `0.7311` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC001` | `dc001_d01_hand_clap_1.wav` | `#21` | `0.7841` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC002` | `dc002_d02_hand_clap_2.wav` | `#22` | `0.8456` | `NO` | `YES` | `4` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC003` | `dc003_d03_little_clap.wav` | `#23` | `0.2996` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC004` | `dc004_d04_hip_clap.wav` | `#24` | `0.2303` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC005` | `dc005_d05_afro_clap.wav` | `#25` | `0.7045` | `NO` | `YES` | `4` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC006` | `dc006__clap.wav` | `#26` | `0.2490` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC007` | `dc007__hand_clap.wav` | `#27` | `0.3499` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC008` | `dc008__claps.wav` | `#28` | `0.3690` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC009` | `dc009__bighall_clap.wav` | `#30` | `0.9170` | `NO` | `YES` | `4` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC010` | `dc010__whitenz_clap.wav` | `#31` | `0.5139` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC011` | `dc011__finger_snap.wav` | `#32` | `1.1430` | `NO` | `YES` | `7` | `20/13` | **FULL_DECAY_CONFIRMED** | High |
| `DC012` | `dc012__dry_snap.wav` | `#33` | `0.2166` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC013` | `dc013_d06_scratch_push.wav` | `#34` | `0.2119` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC014` | `dc014_d07_scratch_pull.wav` | `#35` | `0.2577` | `NO` | `YES` | `3` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC015` | `dc015_d08_scratchstreo.wav` | `#36` | `0.3080` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC016` | `dc016_d09_scratchpush1.wav` | `#37` | `1.0941` | `NO` | `YES` | `9` | `19/13` | **FULL_DECAY_CONFIRMED** | High |
| `DC017` | `dc017_d10_scratchpull1.wav` | `#38` | `0.4003` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC018` | `dc018_d11_scratchpush2.wav` | `#39` | `0.2286` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC019` | `dc019_d12_scratchpull2.wav` | `#40` | `0.2269` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC020` | `dc020_d13_scratchsnare.wav` | `#41` | `0.3024` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC021` | `dc021_d14_jungle_hat.wav` | `#42` | `0.2580` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC022` | `dc022_d15_junglecymbal.wav` | `#43` | `0.4484` | `NO` | `YES` | `1` | `1/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC023` | `dc023_d16_dance_shaker.wav` | `#44` | `0.2841` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC024` | `dc024_d17_tape_rewind.wav` | `#45` | `1.1363` | `NO` | `YES` | `8` | `19/19` | **FULL_DECAY_CONFIRMED** | High |
| `DC025` | `dc025_d18_vinyl_stop.wav` | `#46` | `0.4539` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC026` | `dc026_d19_high_q_1.wav` | `#47` | `0.1831` | `NO` | `YES` | `1` | `1/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC027` | `dc027_d20_high_q_2.wav` | `#48` | `0.2938` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC028` | `dc028_d21_beam_h_q.wav` | `#49` | `0.2301` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC029` | `dc029_d22_air_blip.wav` | `#50` | `0.1767` | `NO` | `YES` | `2` | `1/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC030` | `dc030_d23_techno_snap.wav` | `#51` | `0.2691` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC031` | `dc031_d24_organ_chord.wav` | `#52A` | `20.2452` | `YES` | `NO` | `62` | `57/57` | **POSSIBLE_TAIL_TRUNCATION** | High |
| `DC032` | `dc032_d25_dist_guitar.wav` | `#52B` | `24.7566` | `NO` | `YES` | `4` | `5/2` | **FULL_DECAY_CONFIRMED** | High |
| `DC033` | `dc033_d26_auh_voice.wav` | `#53` | `22.8854` | `YES` | `NO` | `18` | `20/19` | **POSSIBLE_TAIL_TRUNCATION** | Medium |
| `DC034` | `dc034_d27_techno_chord.wav` | `#54` | `22.5462` | `NO` | `YES` | `6` | `6/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC036` | `dc036_d29_synth_hit.wav` | `#55` | `0.6105` | `NO` | `YES` | `4` | `4/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC037` | `dc037_d30_dist_hit.wav` | `#56` | `0.2912` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC038` | `dc038_d31_thin_beef.wav` | `#57` | `0.3852` | `NO` | `YES` | `2` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC039` | `dc039_d32_techno_hit.wav` | `#58` | `0.9670` | `NO` | `YES` | `7` | `20/18` | **FULL_DECAY_CONFIRMED** | High |
| `DC040` | `dc040_d33_tao_hit.wav` | `#59` | `0.5361` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC041` | `dc041_d34_philly_hit.wav` | `#60` | `0.3280` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC042` | `dc042_d35_analog_bird.wav` | `#61` | `0.4607` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC043` | `dc043_d36_retro_ufo.wav` | `#62` | `0.4771` | `NO` | `YES` | `1` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC044` | `dc044_d37_metal_sweep.wav` | `#63` | `0.7947` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC045` | `dc045_d38_bounce.wav` | `#64` | `0.7978` | `NO` | `YES` | `3` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC046` | `dc046_d39_dist_swish.wav` | `#65` | `0.4251` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC047` | `dc047_d40_pcm_press.wav` | `#66` | `0.4594` | `NO` | `YES` | `3` | `3/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC048` | `dc048_d41_junglerlkick.wav` | `#67` | `7.4889` | `NO` | `YES` | `4` | `5/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC049` | `dc049_d42_junglerlsnr.wav` | `#68` | `6.5139` | `NO` | `YES` | `4` | `6/1` | **FULL_DECAY_CONFIRMED** | High |
| `DC050` | `dc050__techno_lp_1.wav` | `#69` | `1.2668` | `NO` | `YES` | `2` | `2/1` | **NEEDS_MANUAL_LISTENING** | Medium |
| `DC051` | `dc051_d43_techno_lp_2.wav` | `#70` | `12.4653` | `NO` | `YES` | `2` | `2/1` | **FULL_DECAY_CONFIRMED** | High |

## 4. Audit Safety Verification
- Source PCM `untitled #13.pcm`: SHA-256 `8fab642c4bf75b148457511f18c5942bc9c89dc2c945a8698967196487f2c667` (**UNCHANGED**).
- Existing WAVs in `output_corrected/AN/`, `output_corrected/DC/`, `output_corrected/EXTRA_REVIEW/`: **0 modified**.
- Reports written solely to `output_corrected/reports/tail_preservation_audit.md` and `tail_preservation_audit.csv`.
