# HC Category — Sample Counting Report (`untitled #6.pcm`)

- **Source PCM:** `E:\samples\untitled #6.pcm` (`18,292,736` bytes, `4,573,184` frames, **`103.700 s`** @ `44,100 Hz`)
- **Format:** Headerless `s16le`, 2-ch dual-mono (`max |L-R| = 3 LSB`), peak `-1.64 dBFS`, `0` clipped samples
- **DC offset:** `L=-0.0031 LSB`, `R=-0.0028 LSB`
- **Source SHA-256:** `5935984aab1887577d91ad22e9fc8fabbd1a655f4a0bbd418be4259f8b23e794`
- **Official naming list:** `E:\samples\HC sample name.txt` (**20** expected entries: `hc001`–`hc020`)
- **Detected independent triggers (`O01`–`O23`):** **`23`**
- **Exported primary (`HC\`):** **`17 / 20`** (`hc001`–`hc017`)
- **Held in `EXTRA_REVIEW\`:** **`6`** (`1` duplicate `O09`, `1` low-freq artifact `O10`, `4` unresolved candidates `O20`–`O23`)
- **Skipped / unresolved official names:** **`3`** (`HC018`, `HC019`, `HC020` — all 4 candidate triggers preserved in `EXTRA_REVIEW\`)

## Threshold Stability Grid (`min_act = 15 ms`)

| Threshold (LSB) | g30 | g50 | g100 | g150 | g200 | g300 | g500 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `30` | 30 | 24 | 22 | 22 | 22 | 22 | 21 |
| `50` | 32 | 27 | 22 | 22 | 22 | 22 | 22 |
| `80` | 31 | 25 | 23 | 23 | 23 | 23 | 22 |
| `100` | 33 | 31 | 25 | 24 | 23 | 23 | 23 |
| `150` | 31 | 30 | 25 | 23 | 23 | 23 | 23 |
| `200` | 31 | 26 | 25 | 23 | 23 | 23 | 23 |
| `300` | 34 | 30 | 23 | 23 | 23 | 23 | 23 |

All triggers stabilize cleanly at **`23` events** across `thr = 80–300 LSB`, `gap = 100–300 ms`.
