import os

try:
    _indir = "/input"
    _name = os.listdir(_indir)[0]
    _outdir = "/output"
except (OSError, IndexError):
    _indir = "input"
    _name = os.listdir(_indir)[0]
    _outdir = "output"

with open(_indir + "/" + _name, "rb") as _f:
    data = _f.read()
if data and data[-1] < 97:
    data = data.rstrip()

n = len(data)
if n and n % 2 == 0 and data[1::2].isdigit() and data[0::2].isalpha():
    # Every count is a single digit: slice letters/digits in C, expand
    # from a precomputed cache via a list comprehension.
    cache = [[bytes((97 + i,)) * j for j in range(10)] for i in range(26)]
    if n > 40000:
        # View each pair as one uint16 and let map+dict lookup run in C.
        if memoryview(b"ab").cast("H")[0] == 0x6261:  # little-endian
            table = {
                (97 + i) | ((48 + j) << 8): cache[i][j]
                for i in range(26)
                for j in range(10)
            }
        else:
            table = {
                ((97 + i) << 8) | (48 + j): cache[i][j]
                for i in range(26)
                for j in range(10)
            }
        result = b"".join(map(table.__getitem__, memoryview(data).cast("H")))
    else:
        result = b"".join(
            [cache[c - 97][d - 48] for c, d in zip(data[0::2], data[1::2])]
        )
elif (
    n
    and n % 3 == 0
    and data[1::3].isdigit()
    and data[2::3].isdigit()
    and data[0::3].isalpha()
):
    # Every count has exactly two digits.
    cache = [[bytes((97 + i,)) * j for j in range(100)] for i in range(26)]
    result = b"".join(
        [
            cache[c - 97][(a - 48) * 10 + b - 48]
            for c, a, b in zip(data[0::3], data[1::3], data[2::3])
        ]
    )
elif (
    n
    and n % 4 == 0
    and data[1::4].isdigit()
    and data[2::4].isdigit()
    and data[3::4].isdigit()
    and data[0::4].isalpha()
):
    # Every count has exactly three digits. No expansion cache here:
    # 26x1000 cached chunks would cost more to build than they save.
    tbl = [bytes((i,)) for i in range(97, 123)]
    result = b"".join(
        [
            tbl[c - 97] * ((a - 48) * 100 + (b - 48) * 10 + d - 48)
            for c, a, b, d in zip(data[0::4], data[1::4], data[2::4], data[3::4])
        ]
    )
else:
    # General mixed-width counts: manual byte loop, no regex. A sentinel
    # letter removes the bounds check from the digit scan.
    tbl = [bytes((i,)) for i in range(97, 123)]
    data = data + b"z"
    limit = n
    i = 0
    out = []
    append = out.append
    if n > 4000:
        cache = [[bytes((97 + k,)) * j for j in range(100)] for k in range(26)]
        while i < limit:
            c = data[i] - 97
            d = data[i + 1] - 48
            i += 2
            if data[i] < 58:
                d = d * 10 + data[i] - 48
                i += 1
                while data[i] < 58:
                    d = d * 10 + data[i] - 48
                    i += 1
                append(cache[c][d] if d < 100 else tbl[c] * d)
            else:
                append(cache[c][d])
    else:
        while i < limit:
            c = data[i] - 97
            d = data[i + 1] - 48
            i += 2
            if data[i] < 58:
                d = d * 10 + data[i] - 48
                i += 1
                while data[i] < 58:
                    d = d * 10 + data[i] - 48
                    i += 1
            append(tbl[c] * d)
    result = b"".join(out)

_stem = _name.rsplit(".", 1)[0]
try:
    with open(_outdir + "/" + _stem + ".out", "wb") as _f:
        _f.write(result + b"\n")
except FileNotFoundError:
    os.makedirs(_outdir, exist_ok=True)
    with open(_outdir + "/" + _stem + ".out", "wb") as _f:
        _f.write(result + b"\n")
