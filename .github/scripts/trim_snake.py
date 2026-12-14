"""Remove the always-empty strip above the snake grid (Platane/snk reserves 32 units; the snake only uses 16).

Idempotent: a file already trimmed, or a future snk layout this does not recognise, is left untouched.
"""
import re
import sys
from pathlib import Path

TOP = 16  # snake segments never go above y=-16 (one cell above the grid)

for name in sys.argv[1:]:
    f = Path(name)
    s = f.read_text(encoding="utf-8")
    m = re.search(r'viewBox="(-?[\d.]+) -32 ([\d.]+) ([\d.]+)" width="([\d.]+)" height="\3"', s)
    if not m:
        print(f"{name}: layout not recognised or already trimmed, left as is")
        continue
    ys = [float(y) for y in re.findall(r"translate\(-?[\d.]+px,(-?[\d.]+)px\)", s)]
    if ys and min(ys) < -TOP:  # the snake uses the strip after all: keep it
        print(f"{name}: snake reaches y={min(ys)}, left as is")
        continue
    h = float(m[3]) - TOP
    s = s.replace(m[0], f'viewBox="{m[1]} -{TOP} {m[2]} {h:g}" width="{m[4]}" height="{h:g}"', 1)
    f.write_text(s, encoding="utf-8")
    print(f"{name}: trimmed to height {h:g}")
