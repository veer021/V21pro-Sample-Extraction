# EA Reference Matching Report — SPD-20 PRO J-Category (`untitled #11.pcm`)

## Overview

- **Reference folder:** `E:\samples\Roland_SPD-20\J_Japanese_Korean_Chinese_SouthEastAsian_Percussion\` (`51` WAVs: `J001`–`J051`, all `44,100 Hz`, 1-ch, 16-bit PCM)
- **Naming convention:** `ea###_j##_sample_name.wav` (lowercase snake_case); J-ID omitted for the `4` PRO-only samples without SPD-20 references.
- **Matching methods:** waveform correlation, FFT cross-correlation with lag alignment, linear & log-band spectral cosine similarity, envelope correlation, partial-frequency analysis, decay characterization, and direct listening review on `#40, #41, #42, #12, #22, #23`.

## Special Matching Decisions Verified

- **Trigger `#40` → `ea040_j39_large_gong.wav` (Primary):** `59.901 s` full un-damped Large Gong decay (`-5.52 dBFS`, `end20 = 5 LSB`).
- **Trigger `#41` → `EXTRA_REVIEW\extra_dup_trigger41_ea040_j39_large_gong.wav` (Duplicate Alternate):** same `J039` attack (`wf = 0.9919` vs `#40`), shorter/damped ~`8 s` effective decay (`15.993 s` window, `-7.87 dBFS`). Preserved as alternate take.
- **Trigger `#42` → `ea041_j40_small_gong.wav` (`CONFIRMED_MODIFIED_PRO_VERSION`, `MEDIUM-HIGH`):** listening + partial-ratio confirmation (`-0.63` to `-1.29` st downward shift, `7.895 s` full decay vs `0.959 s` SPD-20 ref).
- **Triggers `#33` & `#34` (`J033` / `J034`):** shared Hu Yin Luo attack resolved by decay length (`#33` `d40 = 1.06 s` mute vs `#34` `d40 = 12.79 s` open).
- **PRO-only EA samples (`4`, no J-ID):** `ea039_gong.wav` (`#39`), `ea045_finger_cym_2.wav` (`#46`), `ea046_finger_cym_3.wav` (`#47`), `ea047_finger_cym_4.wav` (`#48`).
- **Trigger `#57` (Excluded):** `OC001` (`o001_Sleigh_Bell.wav` / `oc001_o01_sleigh_bell.wav`, `wf = 0.8205, lin = 0.8955`) — outside EA category, excluded.

## Complete 55-Sample EA Reference Mapping Table

| Trig | EA # | J Ref ID | Reference WAV | Export Filename | Confidence | Status |
|---:|---|---|---|---|---|---|
| `#1` | `EA001` | `J01` | `J001_Biwa.wav` | `ea001_j01_biwa.wav` | `HIGH` | `MATCHED` |
| `#2` | `EA002` | `J02` | `J002_Atarigane.wav` | `ea002_j02_atarigane.wav` | `HIGH` | `MATCHED` |
| `#3` | `EA003` | `J03` | `J003_Hyoshigi.wav` | `ea003_j03_hyoshigi.wav` | `HIGH` | `MATCHED` |
| `#4` | `EA004` | `J04` | `J004_Ohkawa.wav` | `ea004_j04_ohkawa.wav` | `HIGH` | `MATCHED` |
| `#5` | `EA005` | `J05` | `J005_Tsuzumi_1_High.wav` | `ea005_j05_tsuzumi_1h.wav` | `HIGH` | `MATCHED` |
| `#6` | `EA006` | `J06` | `J006_Tsuzumi_1_Low.wav` | `ea006_j06_tsuzumi_1l.wav` | `HIGH` | `MATCHED` |
| `#7` | `EA007` | `J07` | `J007_Tsuzumi_2.wav` | `ea007_j07_tsuzumi_2.wav` | `HIGH` | `MATCHED` |
| `#8` | `EA008` | `J08` | `J008_Shime_Taiko_1.wav` | `ea008_j08_shimetaiko_1.wav` | `HIGH` | `MATCHED` |
| `#9` | `EA009` | `J09` | `J009_Shime_Taiko_2.wav` | `ea009_j09_shimetaiko_2.wav` | `HIGH` | `MATCHED` |
| `#10` | `EA010` | `J10` | `J010_Matsuri_Taiko.wav` | `ea010_j10_matsuritaiko.wav` | `HIGH` | `MATCHED` |
| `#11` | `EA011` | `J11` | `J011_matsuri_Taiko_Rim.wav` | `ea011_j11_matsurit_rim.wav` | `HIGH` | `MATCHED` |
| `#12` | `EA012` | `J12` | `J012_Taiko_1.wav` | `ea012_j12_taiko_1.wav` | `HIGH` | `MATCHED` |
| `#13` | `EA013` | `J13` | `J013_Taiko_2.wav` | `ea013_j13_taiko_2.wav` | `HIGH` | `MATCHED` |
| `#14` | `EA014` | `J14` | `J014_Taiko_Rim.wav` | `ea014_j14_taiko_rim.wav` | `HIGH` | `MATCHED` |
| `#15` | `EA015` | `J15` | `J015_Matsuri.wav` | `ea015_j15_matsuri.wav` | `HIGH` | `MATCHED` |
| `#16` | `EA016` | `J16` | `J016_Yyoo_Dude.wav` | `ea016_j16_yyoo_dude.wav` | `HIGH` | `MATCHED` |
| `#17` | `EA017` | `J17` | `J017_Buk.wav` | `ea017_j17_buk.wav` | `HIGH` | `MATCHED` |
| `#18` | `EA018` | `J18` | `J018_Buk_Rim.wav` | `ea018_j18_buk_rim.wav` | `HIGH` | `MATCHED` |
| `#19` | `EA019` | `J19` | `J019_Jang-Gu.wav` | `ea019_j19_jang_gu.wav` | `HIGH` | `MATCHED` |
| `#20` | `EA020` | `J20` | `J020_Jing_Mute.wav` | `ea020_j20_jing_mute.wav` | `HIGH` | `MATCHED` |
| `#21` | `EA021` | `J21` | `J021_Jing_Soft.wav` | `ea021_j21_jing_soft.wav` | `HIGH` | `MATCHED` |
| `#22` | `EA022` | `J22` | `J022_Jing_Hard.wav` | `ea022_j22_jing_hard.wav` | `HIGH` | `MATCHED` |
| `#23` | `EA023` | `J23` | `J023_Gengari_Mute.wav` | `ea023_j23_gengari_mute.wav` | `HIGH` | `MATCHED` |
| `#24` | `EA024` | `J24` | `J024_Gengari_Soft.wav` | `ea024_j24_gengari_soft.wav` | `HIGH` | `MATCHED` |
| `#25` | `EA025` | `J25` | `J025_Gengari_Hard.wav` | `ea025_j25_gengari_hard.wav` | `HIGH` | `MATCHED` |
| `#26` | `EA026` | `J26` | `J026_Ban_Gu_1.wav` | `ea026_j26_ban_gu_1.wav` | `HIGH` | `MATCHED` |
| `#27` | `EA027` | `J27` | `J027_Ban_Gu_2.wav` | `ea027_j27_ban_gu_2.wav` | `HIGH` | `MATCHED` |
| `#28` | `EA028` | `J28` | `J028_Ban_Gu_3.wav` | `ea028_j28_ban_gu_3.wav` | `HIGH` | `MATCHED` |
| `#29` | `EA029` | `J29` | `J029_Gu_Roll.wav` | `ea029_j29_gu_roll.wav` | `HIGH` | `MATCHED` |
| `#30` | `EA030` | `J30` | `J030_Gu_High.wav` | `ea030_j30_gu_high.wav` | `HIGH` | `MATCHED` |
| `#31` | `EA031` | `J31` | `J031_Tang_Gu_Mute.wav` | `ea031_j31_tang_g_mute.wav` | `HIGH` | `MATCHED` |
| `#32` | `EA032` | `J32` | `J032_Tang_Gu.wav` | `ea032_j32_tang_gu.wav` | `HIGH` | `MATCHED` |
| `#33` | `EA033` | `J33` | `J033_Hu_Yin_Luo_Mute.wav` | `ea033_j33_huyinluo_mute.wav` | `MEDIUM` | `MATCHED` |
| `#34` | `EA034` | `J34` | `J034_Hu_Yin_Luo.wav` | `ea034_j34_hu_y_luo.wav` | `MEDIUM` | `MATCHED` |
| `#35` | `EA035` | `J35` | `J035_Nao_Bo.wav` | `ea035_j35_nao_bo.wav` | `HIGH` | `MATCHED` |
| `#36` | `EA036` | `J36` | `J036_Xiao_Bo.wav` | `ea036_j36_xiao_bo.wav` | `HIGH` | `MATCHED` |
| `#37` | `EA037` | `J37` | `J037_Small_Tam-Tam.wav` | `ea037_j37_small_t_tam.wav` | `HIGH` | `MATCHED` |
| `#38` | `EA038` | `J38` | `J038_Large_Tam-Tam.wav` | `ea038_j38_large_t_tam.wav` | `HIGH` | `MATCHED` |
| `#39` | `EA039` | `—` | `—` | `ea039_gong.wav` | `MEDIUM` | `MATCHED_PRO_ONLY` |
| `#40` | `EA040` | `J39` | `J039_Large_Gong.wav` | `ea040_j39_large_gong.wav` | `HIGH` | `MATCHED_DUPLICATE_PRESENT` |
| `#42` | `EA041` | `J40` | `J040_Small_Gong.wav` | `ea041_j40_small_gong.wav` | `MEDIUM-HIGH` | `CONFIRMED_MODIFIED_PRO_VERSION` |
| `#43` | `EA042` | `J41` | `J041_Tiny_Gong.wav` | `ea042_j41_tiny_gong.wav` | `HIGH` | `MATCHED` |
| `#44` | `EA043` | `J42` | `J042_Bend_Gong.wav` | `ea043_j42_bend_gong.wav` | `HIGH` | `MATCHED` |
| `#45` | `EA044` | `J43` | `J043_Finger_Cymbal.wav` | `ea044_j43_finger_cymbal.wav` | `HIGH` | `MATCHED` |
| `#46` | `EA045` | `—` | `—` | `ea045_finger_cym_2.wav` | `MEDIUM` | `MATCHED_PRO_ONLY` |
| `#47` | `EA046` | `—` | `—` | `ea046_finger_cym_3.wav` | `MEDIUM` | `MATCHED_PRO_ONLY` |
| `#48` | `EA047` | `—` | `—` | `ea047_finger_cym_4.wav` | `MEDIUM` | `MATCHED_PRO_ONLY` |
| `#49` | `EA048` | `J44` | `J044_Rama_Cymbal.wav` | `ea048_j44_rama_cymbal.wav` | `MEDIUM` | `MATCHED` |
| `#50` | `EA049` | `J45` | `J045_Chenchen_Closed.wav` | `ea049_j45_chen_c_closed.wav` | `HIGH` | `MATCHED` |
| `#51` | `EA050` | `J46` | `J046_Chenchen_Open.wav` | `ea050_j46_chen_c_open.wav` | `HIGH` | `MATCHED` |
| `#52` | `EA051` | `J47` | `J047_Bali_Cymbal_Closed.wav` | `ea051_j47_bali_c_closed.wav` | `HIGH` | `MATCHED` |
| `#53` | `EA052` | `J48` | `J048_Bali_Cymbal_Open.wav` | `ea052_j48_bali_c_open.wav` | `HIGH` | `MATCHED` |
| `#54` | `EA053` | `J49` | `J049_Thai_Gong.wav` | `ea053_j49_thai_gong.wav` | `HIGH` | `MATCHED` |
| `#55` | `EA054` | `J50` | `J050_Jaws_Harp_Open.wav` | `ea054_j50_jaws_h_open.wav` | `HIGH` | `MATCHED` |
| `#56` | `EA055` | `J51` | `J051_Jaws_Harp_Wow.wav` | `ea055_j51_jaws_h_wow.wav` | `HIGH` | `MATCHED` |
