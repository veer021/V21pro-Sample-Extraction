import array
import hashlib
import math
import os
import struct
import sys
from collections import Counter

PCM_PATH = r"e:\samples\untitled #13.pcm"
OUT_DIR = r"e:\samples\analysis"
os.makedirs(OUT_DIR, exist_ok=True)


def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def analyze_header_and_size(data):
    n = len(data)
    print(f"File: {PCM_PATH}")
    print(f"Size: {n} bytes ({n / (1024*1024):.6f} MiB, {n / 1_000_000:.6f} MB)")
    print(f"Divisibility:")
    for d in [2, 3, 4, 6, 8, 12, 16, 24, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
        print(f"  % {d:4d} = {n % d}")
    # Factor out powers of 2
    t = n
    p2 = 0
    while t % 2 == 0:
        t //= 2
        p2 += 1
    print(f"Exact factorization of 2^k: 2^{p2} * {t}")
    print(f"First 64 bytes (hex): {data[:64].hex(' ')}")
    print(f"First 64 bytes (ascii): {''.join(chr(b) if 32 <= b < 127 else '.' for b in data[:64])}")
    print(f"Last 64 bytes (hex):  {data[-64:].hex(' ')}")
    print(f"Last 64 bytes (ascii):  {''.join(chr(b) if 32 <= b < 127 else '.' for b in data[-64:])}")
    # Check common magic headers
    magics = [b"RIFF", b"FORM", b"fLaC", b"OggS", b"ID3", b"MThd", b"caff", b"WAVE", b"AIFF"]
    found = [m for m in magics if data[:16].find(m) != -1]
    print(f"Header magic signatures in first 16 bytes: {found if found else 'None'}")
    # Check if there are any zero-heavy start/end regions
    first_nz = next((i for i, b in enumerate(data) if b != 0), None)
    last_nz = next((len(data) - 1 - i for i, b in enumerate(reversed(data)) if b != 0), None)
    print(f"First non-zero byte offset: {first_nz}")
    print(f"Last non-zero byte offset:  {last_nz}")
    # Check exact byte value distribution on whole file (and byte positions mod 2, 3, 4, 6, 8)
    print("\nByte-position statistics (mod 4 and mod 6):")
    for mod in [2, 3, 4, 6, 8]:
        print(f"  mod {mod}:")
        for r in range(mod):
            sub = data[r::mod]
            # sample up to 1M bytes for speed if needed, here exact is fast enough using memoryview stride?
            # Actually slicing bytes in C is fast on 35MB
            s_len = len(sub)
            mean = sum(sub) / s_len
            # count zeros and 0xFF and unique values
            c = Counter(sub)
            zeros = c.get(0, 0) / s_len * 100
            ffs = c.get(255, 0) / s_len * 100
            # entropy
            ent = -sum((cnt / s_len) * math.log2(cnt / s_len) for cnt in c.values())
            print(f"    pos {r}: mean={mean:6.2f}  zeros={zeros:5.2f}%  0xFF={ffs:5.2f}%  unique={len(c):3d}  entropy={ent:.4f} bits")


def lag1_corr_float(vals):
    n = len(vals)
    if n < 2:
        return 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    mean = sum(vals) / n
    var = sum((x - mean) ** 2 for x in vals)
    if var == 0:
        return 0.0, mean, 0.0, min(vals), max(vals), 0.0
    rms = math.sqrt(var / n)
    cov1 = 0.0
    adiff = 0.0
    for i in range(n - 1):
        d1 = vals[i] - mean
        d2 = vals[i + 1] - mean
        cov1 += d1 * d2
        adiff += abs(vals[i + 1] - vals[i])
    corr1 = cov1 / var
    mean_abs_diff = adiff / (n - 1)
    # normalized roughness = mean_abs_diff / rms
    rough = mean_abs_diff / rms if rms > 0 else 0.0
    return corr1, mean, rms, min(vals), max(vals), rough


def channel_corr(a, b):
    n = min(len(a), len(b))
    ma = sum(a[:n]) / n
    mb = sum(b[:n]) / n
    num = 0.0
    da = 0.0
    db = 0.0
    for i in range(n):
        xa = a[i] - ma
        xb = b[i] - mb
        num += xa * xb
        da += xa * xa
        db += xb * xb
    if da == 0 or db == 0:
        return 0.0
    return num / math.sqrt(da * db)


def find_active_window(data, win=65536):
    # Find a loud region using simple byte energy proxy (deviation from 0 and 128)
    best_pos = 0
    best_score = -1
    for off in range(0, len(data) - win, win):
        chunk = data[off : off + 4096]
        # count distinct bytes as quick proxy for non-silence
        uniq = len(set(chunk))
        if uniq > best_score:
            best_score = uniq
            best_pos = off
    # Also find several loud windows spread across the file
    active = []
    for off in range(0, len(data) - 65536, 524288):
        chunk = data[off : off + 4096]
        uniq = len(set(chunk))
        if uniq > 200:
            active.append((off, uniq))
    return best_pos, active


def test_interpretations(data):
    # Find multiple active 65536-byte windows (aligned to 24 bytes so divisible by 2,3,4,6,8)
    best_pos, active = find_active_window(data)
    print(f"\nFound {len(active)} high-entropy windows (every 512 KiB). Best offset: {best_pos}")
    # Pick up to 5 spread-out active offsets aligned to 24 bytes
    offsets = []
    if active:
        step = max(1, len(active) // 5)
        for off, uniq in active[::step][:5]:
            offsets.append((off // 24) * 24)
    if not offsets:
        offsets = [(best_pos // 24) * 24]
    print(f"Testing offsets (bytes): {offsets}")

    # Combine samples from one primary loud offset first, then also verify across all 5
    test_len = 24000  # divisible by 2,3,4,6,8
    print("\n--- Format hypothesis testing (smoothness / lag-1 autocorr / L-R correlation / DC / range) ---")
    print("Note: Real audio waveforms have high lag-1 autocorrelation (typically 0.4–0.98) and low roughness;")
    print("wrong endianness, wrong bit depth, or wrong signedness collapses autocorr near 0 and spikes roughness.\n")

    def decode_chunk(chunk, fmt):
        if fmt == "u8":
            return [b - 128.0 for b in chunk]
        elif fmt == "s8":
            return [struct.unpack_from("b", chunk, i)[0] for i in range(len(chunk))]
        elif fmt == "s16le":
            arr = array.array("h")
            arr.frombytes(chunk)
            if sys.byteorder != "little":
                arr.byteswap()
            return [float(x) for x in arr]
        elif fmt == "s16be":
            arr = array.array("h")
            arr.frombytes(chunk)
            if sys.byteorder == "little":
                arr.byteswap()
            return [float(x) for x in arr]
        elif fmt == "u16le":
            arr = array.array("H")
            arr.frombytes(chunk)
            if sys.byteorder != "little":
                arr.byteswap()
            return [float(x) - 32768.0 for x in arr]
        elif fmt == "u16be":
            arr = array.array("H")
            arr.frombytes(chunk)
            if sys.byteorder == "little":
                arr.byteswap()
            return [float(x) - 32768.0 for x in arr]
        elif fmt == "s24le":
            out = []
            for i in range(0, len(chunk), 3):
                v = chunk[i] | (chunk[i + 1] << 8) | (chunk[i + 2] << 16)
                if v & 0x800000:
                    v -= 0x1000000
                out.append(float(v))
            return out
        elif fmt == "s24be":
            out = []
            for i in range(0, len(chunk), 3):
                v = (chunk[i] << 16) | (chunk[i + 1] << 8) | chunk[i + 2]
                if v & 0x800000:
                    v -= 0x1000000
                out.append(float(v))
            return out
        elif fmt == "s32le":
            arr = array.array("i")
            arr.frombytes(chunk)
            if sys.byteorder != "little":
                arr.byteswap()
            return [float(x) for x in arr]
        elif fmt == "s32be":
            arr = array.array("i")
            arr.frombytes(chunk)
            if sys.byteorder == "little":
                arr.byteswap()
            return [float(x) for x in arr]
        elif fmt == "f32le":
            return [float(x) for x in struct.unpack(f"<{len(chunk)//4}f", chunk)]
        elif fmt == "f32be":
            return [float(x) for x in struct.unpack(f">{len(chunk)//4}f", chunk)]
        raise ValueError(fmt)

    formats = [
        ("u8", 1.0, 128.0),
        ("s8", 1.0, 128.0),
        ("s16le", 2.0, 32768.0),
        ("s16be", 2.0, 32768.0),
        ("u16le", 2.0, 32768.0),
        ("u16be", 2.0, 32768.0),
        ("s24le", 3.0, 8388608.0),
        ("s24be", 3.0, 8388608.0),
        ("s32le", 4.0, 2147483648.0),
        ("s32be", 4.0, 2147483648.0),
        ("f32le", 4.0, 1.0),
        ("f32be", 4.0, 1.0),
    ]

    for fmt, bps, fullscale in formats:
        corrs_m = []
        roughs_m = []
        corrs_l = []
        corrs_r = []
        lr_corrs = []
        roughs_s = []
        finite_ok = True
        in_range_ok = True
        max_abs_all = 0.0
        mean_all = []
        nan_count = 0
        for off in offsets:
            chunk = data[off : off + test_len]
            vals = decode_chunk(chunk, fmt)
            if fmt.startswith("f32"):
                bad = sum(1 for x in vals if not math.isfinite(x))
                nan_count += bad
                vals_clean = [x for x in vals if math.isfinite(x)]
                if not vals_clean or bad > 0:
                    finite_ok = False
                if vals_clean:
                    mx = max(abs(x) for x in vals_clean)
                    max_abs_all = max(max_abs_all, mx)
                    if mx > 10.0:
                        in_range_ok = False
                continue
            mx = max(abs(x) for x in vals) / fullscale
            max_abs_all = max(max_abs_all, mx)
            cm, mean, rms, vmin, vmax, rm = lag1_corr_float(vals)
            corrs_m.append(cm)
            roughs_m.append(rm)
            mean_all.append(mean / fullscale)
            L = vals[0::2]
            R = vals[1::2]
            cl, _, _, _, _, rl = lag1_corr_float(L)
            cr, _, _, _, _, rr = lag1_corr_float(R)
            corrs_l.append(cl)
            corrs_r.append(cr)
            roughs_s.append(0.5 * (rl + rr))
            lr_corrs.append(channel_corr(L, R))

        if fmt.startswith("f32"):
            # Print float summary carefully
            sample_vals = decode_chunk(data[offsets[0] : offsets[0] + test_len], fmt)
            finite_vals = [x for x in sample_vals if math.isfinite(x)]
            in_unit = sum(1 for x in finite_vals if abs(x) <= 1.5)
            med_abs = sorted(abs(x) for x in finite_vals)[len(finite_vals) // 2] if finite_vals else float("nan")
            print(f"{fmt:6s}: finite={finite_ok} nan/inf={nan_count} in_|x|<=1.5={in_unit}/{len(finite_vals)} med|x|={med_abs:.3e} max|x|={max_abs_all:.3e}")
        else:
            print(
                f"{fmt:6s}: mono_r1={sum(corrs_m)/len(corrs_m):+.4f} (rough={sum(roughs_m)/len(roughs_m):.4f}) | "
                f"stereo_r1 L={sum(corrs_l)/len(corrs_l):+.4f} R={sum(corrs_r)/len(corrs_r):+.4f} (rough={sum(roughs_s)/len(roughs_s):.4f}) | "
                f"L-R={sum(lr_corrs)/len(lr_corrs):+.4f} | mean={sum(mean_all)/len(mean_all):+.5f} | max|x|={max_abs_all:.4f}"
            )

    # Also check f32le/be specifically across the WHOLE file or silent region
    print("\n--- Checking quiet/tail regions for exact silence encoding ---")
    for label, off in [("start (0)", 0), ("end (-4096)", len(data) - 4096)]:
        chunk = data[off : off + 64]
        print(f"  {label}: {chunk.hex(' ')}")
    # Find most common 4-byte, 3-byte, 2-byte frames in the file (first 10 MB + last 10 MB)
    sample_slice = data[:4_000_000]
    for sz in [2, 3, 4]:
        # sample every frame
        c = Counter(sample_slice[i : i + sz] for i in range(0, len(sample_slice) - sz, sz))
        top = [(k.hex(), v) for k, v in c.most_common(5)]
        print(f"  Top {sz}-byte aligned words in first 4MB: {top}")

    # Check alignment offset (0, 1, 2, 3) for s16le, s16be, s24le, s24be, s32le, s32be
    print("\n--- Checking byte-offset phase alignment on first loud window ---")
    base = offsets[0]
    for fmt, sz in [("s16le", 2), ("s16be", 2), ("s24le", 3), ("s24be", 3), ("s32le", 4), ("s32be", 4)]:
        res = []
        for shift in range(sz):
            chunk = data[base + shift : base + shift + 12000]
            vals = decode_chunk(chunk, fmt)
            cm, _, _, _, _, _ = lag1_corr_float(vals)
            cl, _, _, _, _, _ = lag1_corr_float(vals[0::2])
            res.append(f"+{shift}:m={cm:+.3f},s={cl:+.3f}")
        print(f"  {fmt:6s}: " + "  ".join(res))

    # Check stereo L vs R channel difference if s16le/s16be/s24/s32 looks strong
    print("\n--- Checking 3-channel, 4-channel, 1-channel, 2-channel hypothesis for best formats ---")
    for fmt in ["s16le", "s16be", "s24le", "s24be", "s32le", "s32be"]:
        ch_res = []
        for ch in [1, 2, 3, 4]:
            r1s = []
            for off in offsets:
                chunk = data[off : off + test_len]
                vals = decode_chunk(chunk, fmt)
                c0, _, _, _, _, _ = lag1_corr_float(vals[0::ch])
                r1s.append(c0)
            ch_res.append(f"{ch}ch:{sum(r1s)/len(r1s):+.4f}")
        print(f"  {fmt:6s}: " + "  ".join(ch_res))

    # Check exact durations under plausible sample rates for each plausible byte-per-frame
    print("\n--- File duration under plausible (bit depth, channels, sample rate) combinations ---")
    n = len(data)
    configs = [
        ("16-bit mono (2 B/frame)", 2),
        ("16-bit stereo (4 B/frame)", 4),
        ("24-bit mono (3 B/frame)", 3),
        ("24-bit stereo (6 B/frame)", 6),
        ("32-bit mono (4 B/frame)", 4),
        ("32-bit stereo (8 B/frame)", 8),
    ]
    rates = [22050, 32000, 44100, 48000, 88200, 96000]
    for label, bpf in configs:
        rem = n % bpf
        frames = n // bpf
        durs = " | ".join(f"{r}Hz: {frames/r:7.3f}s ({int(frames/r//60)}:{frames/r%60:06.3f})" for r in rates)
        print(f"  {label} [frames={frames}, rem={rem}]:")
        print(f"    {durs}")


def check_s16le_vs_s24_vs_s32_deep(data):
    # Also check LSB patterns and quantization if s16le vs s32le vs f32le
    print("\n--- Deep check: s16le stereo vs s24le stereo vs s32le stereo vs f32le ---")
    # Scan across the whole file in 16KB blocks to check float range, byte histograms, and inter-channel stats
    n = len(data)
    # Check if every 24-bit or 32-bit sample has trailing zero bytes (e.g., 16-bit padded to 32-bit or 24-bit in 32-bit)
    # Check byte positions mod 4 across the whole file? Already printed mod 4!
    # Check f32le NaN/Inf/exponent distribution on a sample of 200,000 floats
    step = (n // 4) // 200000
    f32le_in_unit = 0
    f32le_finite = 0
    f32le_zero = 0
    f32le_huge = 0
    f32be_in_unit = 0
    f32be_finite = 0
    f32be_zero = 0
    f32be_huge = 0
    f32_total = 0
    for off in range(0, n - 4, step * 4):
        xle = struct.unpack_from("<f", data, off)[0]
        xbe = struct.unpack_from(">f", data, off)[0]
        f32_total += 1
        if math.isfinite(xle):
            f32le_finite += 1
            if xle == 0.0:
                f32le_zero += 1
            if abs(xle) <= 1.0:
                f32le_in_unit += 1
            if abs(xle) > 10.0:
                f32le_huge += 1
        if math.isfinite(xbe):
            f32be_finite += 1
            if xbe == 0.0:
                f32be_zero += 1
            if abs(xbe) <= 1.0:
                f32be_in_unit += 1
            if abs(xbe) > 10.0:
                f32be_huge += 1
    print(f"  f32le ({f32_total} sampled): finite={f32le_finite}, zero={f32le_zero}, |x|<=1={f32le_in_unit}, |x|>10={f32le_huge}")
    print(f"  f32be ({f32_total} sampled): finite={f32be_finite}, zero={f32be_zero}, |x|<=1={f32be_in_unit}, |x|>10={f32be_huge}")

    # Check if s16le has any clipped samples, full dynamic range, etc.
    arr = array.array("h")
    arr.frombytes(data)
    if sys.byteorder != "little":
        arr.byteswap()
    n_s16 = len(arr)
    min_s = min(arr)
    max_s = max(arr)
    zero_s = arr.count(0)
    clip_neg = arr.count(-32768)
    clip_pos = arr.count(32767)
    print(f"  s16le whole-file ({n_s16} samples): min={min_s}, max={max_s}, exact_zero={zero_s} ({zero_s/n_s16*100:.2f}%), clip(-32768)={clip_neg}, clip(32767)={clip_pos}")

    # Also check odd-aligned s16le just in case?
    arr_sh = array.array("h")
    arr_sh.frombytes(data[1:-1])
    if sys.byteorder != "little":
        arr_sh.byteswap()
    zero_sh = arr_sh.count(0)
    print(f"  s16le shifted+1B ({len(arr_sh)} samples): exact_zero={zero_sh} ({zero_sh/len(arr_sh)*100:.2f}%)")

    # Check s24le whole-file zero count using byte slices
    # Wait: faster to check 200,000 evenly spaced frames
    for name, sz in [("s24", 3), ("s32", 4), ("s16", 2)]:
        z = 0
        tot = 0
        zbytes = b"\x00" * sz
        for off in range(0, n - sz, max(sz, ((n // sz) // 500000) * sz)):
            tot += 1
            if data[off : off + sz] == zbytes:
                z += 1
        print(f"  exact {sz}-byte zero frames ({tot} sampled): {z} ({z/tot*100:.2f}%)")


def main():
    print(f"SHA-256: {sha256_file(PCM_PATH)}")
    with open(PCM_PATH, "rb") as f:
        data = f.read()
    analyze_header_and_size(data)
    test_interpretations(data)
    check_s16le_vs_s24_vs_s32_deep(data)


if __name__ == "__main__":
    main()
