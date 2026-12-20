import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    data = fh.read().rstrip(b"\r\n")

# Fast path, benchmarked against a plain per-letter loop, itertools.groupby
# and re.finditer on 200k-900k letter lines (alternating, random over 2 and
# 26 letters, runs of 1-4 and 1-10, one 900k run): treating the line as one
# little-endian big integer lets C do the per-letter work.
#   dup[i] = 1 iff data[i] == data[i-1]  (byte i of x ^ (x << 8) is 0 there)
#   f_k[s] = 1 iff the run starting at s is longer than k, so the digit for
#   a run of length L <= 9 is 1 + sum(f_k[s]) and longer runs cap at "9"
#   here and are patched below.  Letters/digits of non-start positions are
#   zeroed with the start mask and deleted in one translate pass.
n = len(data)
if n:
    x = int.from_bytes(data, "little")
    y = (x ^ (x << 8)).to_bytes(n + 1, "little")[:n]
    dup = y.translate(bytes([1] + [0] * 255))
    big_d = int.from_bytes(dup, "little")
    g = big_d >> 8
    f = g
    acc = f
    for _ in range(7):
        if not f:
            break
        g >>= 8
        f &= g
        acc += f
    long_runs = (f & (g >> 8)) if f else 0
    pat = int.from_bytes(b"\x01" * n, "little")
    start_bit = pat ^ big_d
    start = start_bit * 255
    letter = (x & start).to_bytes(n, "little")
    digit = ((acc & start) + start_bit).to_bytes(n, "little").translate(
        bytes([0] + list(b"123456789") + [0] * 246)
    )
    buf = bytearray(2 * n)
    buf[0::2] = letter
    buf[1::2] = digit
    out = bytes(buf).translate(None, b"\x00")
    if long_runs:
        long_runs &= start
    if long_runs:
        # Runs of 10+ still show the capped digit "9"; splice in the true
        # decimal length.  There are few of them, and each length is one
        # C-level find for the next run start in dup.
        fb = long_runs.to_bytes(n, "little")
        sb = start_bit.to_bytes(n, "little")
        pieces = []
        prev_s = 0
        rank = 0
        pos = 0
        s = fb.find(1)
        while s >= 0:
            rank += sb.count(1, prev_s, s)
            p = 2 * rank + 1
            end = dup.find(0, s + 1)
            length = (n if end < 0 else end) - s
            pieces.append(out[pos:p])
            pieces.append(str(length).encode())
            pos = p + 1
            prev_s = s
            s = fb.find(1, s + 1)
        pieces.append(out[pos:])
        out = b"".join(pieces)
else:
    out = b""

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as fh:
    fh.write(out)
