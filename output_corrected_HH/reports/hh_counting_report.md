# HH Category — Sample Counting Report (`untitled #5.pcm`)

- **Source PCM:** `E:\samples\untitled #5.pcm` (`33,357,824` bytes, `8,339,456` frames, **`189.103 s`** @ `44,100 Hz`)
- **Format:** Headerless `s16le`, 2-ch dual-mono (`max |L-R| = 3 LSB`), peak `0.00 dBFS` (`4` source-baked clipped ch samples @ `166.02 s` inside `raw #42`)
- **DC offset:** `L=0.0068 LSB`, `R=0.0068 LSB`
- **Source SHA-256:** `bfb9d8ead29338b0c77fb714d98110e8f63bb1770703306acb0ad45546864a57`
- **Official naming list:** `E:\samples\HH sample name.txt` (**31** expected entries: `hh001`–`hh018`, `hh021`–`hh033`; `hh019` & `hh020` omitted from TXT)
- **Raw detected islands (`thr=80, gap=100ms`):** `43` (`3` tiny `-49` to `-52 dBFS` reverb tail blips `#18→#17`, `#21→#20`, `#37→#36` merged cleanly into parent triggers)
- **Independent triggers (`T01`–`T40`):** **`40`**
- **Exported primary (`HH\`):** **`30 / 31`** (`hh001`–`hh018`, `hh021`–`hh031`, `hh033`)
- **Exported to `EXTRA_REVIEW\`:** **`10`** (`2` unlisted `h019`/`h020` + `1` CR-78 review/dup `raw #36` + `1` clean dup `raw #43` + `4` layered dups `raw #39–#42` + `1` unlisted hit `raw #11` + `1` unknown `raw #38`)
- **Missing / unresolved expected name:** **`1`** (`hh032_h32_cr78_closehh` — `raw #35` matches `h033_Open` at `env=0.9983`, `raw #36` held in `EXTRA_REVIEW\`)

## Threshold Stability Grid (`min_act = 15 ms`)

| Threshold (LSB) | g30 | g50 | g100 | g150 | g200 | g300 | g500 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `30` | 52 | 44 | 40 | 39 | 39 | 39 | 39 |
| `50` | 54 | 48 | 43 | 42 | 40 | 39 | 39 |
| `80` | 58 | 51 | 43 | 40 | 40 | 40 | 40 |
| `100` | 66 | 51 | 44 | 44 | 40 | 40 | 40 |
| `150` | 64 | 54 | 45 | 42 | 41 | 40 | 40 |
| `200` | 70 | 56 | 44 | 41 | 41 | 40 | 40 |
| `300` | 66 | 53 | 43 | 41 | 41 | 40 | 40 |

Count stabilizes cleanly at **`40` independent triggers** across `thr = 50–300 LSB`, `gap = 200–500 ms`.
