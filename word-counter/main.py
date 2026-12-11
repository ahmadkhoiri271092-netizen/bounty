import os
import re
from collections import Counter

# Bytes translate table: ASCII letters/digits keep themselves, every other
# ASCII byte becomes a space, bytes >= 0x80 keep themselves (they belong to
# multi-byte UTF-8 characters, letter or separator, decided later as str).
_t = bytearray(range(256))
for _c in range(128):
    if not chr(_c).isalnum():
        _t[_c] = 32
TABLE = bytes(_t)

FIND = re.compile(r"[^\W_]+").findall


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    # Lower the ASCII bytes once, in C, before splitting: for ASCII,
    # bytes.lower() is exactly str.casefold(), so split runs are already
    # folded and counting them needs no per-token work.
    runs = data.translate(TABLE).lower().split()

    counts = Counter()
    # Pure-ASCII runs are already whole tokens; counting bytes avoids
    # decoding ~500k tokens.
    ascii_runs = []
    nonascii = []
    ap = ascii_runs.append
    np = nonascii.append
    for r in runs:
        if r.isascii():
            ap(r)
        else:
            np(r)
    counts.update(ascii_runs)
    # Runs holding bytes outside ASCII may mix letters with multi-byte
    # separators (e.g. 、 。 emoji, BOM) or hold mixed-script tokens, so
    # decode them together, casefold once, and split with the regex the
    # rules bless ([^\W_] splits exactly like str.isalnum() here).
    if nonascii:
        text = b" ".join(nonascii).decode("utf-8").casefold()
        other = Counter(FIND(text))
        for tok, c in other.items():
            counts[tok.encode("utf-8")] += c

    n = len(counts)
    if n == 0:
        out = b""
    elif n <= 100:
        top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        out = b"\n".join(k + b" " + str(c).encode() for k, c in top) + b"\n"
    else:
        # 100th largest count is the cut-off; everything above it is in,
        # everything at it is taken in code-point order (UTF-8 byte order
        # is code-point order). Avoids sorting up to 200k distinct tokens.
        cut = sorted(counts.values(), reverse=True)[99]
        above = [(k, c) for k, c in counts.items() if c > cut]
        above.sort(key=lambda kv: (-kv[1], kv[0]))
        eq = sorted(k for k, c in counts.items() if c == cut)
        top = above + [(k, cut) for k in eq[:100 - len(above)]]
        out = b"\n".join(k + b" " + str(c).encode() for k, c in top) + b"\n"

    out_id = os.path.splitext(name)[0] + ".out"
    with open("/output/" + out_id, "wb") as f:
        f.write(out)


main()
