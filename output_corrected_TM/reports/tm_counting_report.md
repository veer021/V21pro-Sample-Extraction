# TM Category — Sample Counting Report (`untitled #4.pcm`)

- **Source PCM:** `E:\samples\untitled #4.pcm` (`56,172,544` bytes, `14,043,136` frames, **`318.438 s`** @ `44,100 Hz`)
- **Format:** Headerless `s16le`, 2-ch dual-mono (`max |L-R| = 3 LSB`), peak `0.00 dBFS` (`2` source-baked clipped ch samples @ `154.63 s` inside duplicate `O33`)
- **DC offset:** `L=0.0201 LSB`, `R=0.0199 LSB`
- **Source SHA-256:** `1156f2218a6888601960eeb1e2c968696186ab16721a08d2283d768e80d8b295`
- **Official naming list:** `E:\samples\TM sample names.txt` (**56** expected entries: `tm001`–`tm043`, `tm046`–`tm058`; `tm044`/`tm045` omitted from TXT)
- **True onset triggers detected (`O01`–`O62`):** **`62`** (`0` missed onsets on full-file rescan)
  - Note: Naive silence-gap splitting (`thr=80 LSB, gap=200 ms`) merged overlapping long Tom reverb tails into only `35` islands; transient-jump onset detection cleanly split every single one of the **`62`** individual hits.
- **Exported primary (`TM\`):** **`56 / 56`** (**100%** of `TM sample names.txt`, `0` clips!)
- **Exported to `EXTRA_REVIEW\`:** **`6`** (`4` exact duplicates `O14`, `O32`, `O33`, `O50` + `2` unlisted SPD-20 refs `O47`/`t033`, `O48`/`t034`)
- **Missing expected samples:** **`0`**
