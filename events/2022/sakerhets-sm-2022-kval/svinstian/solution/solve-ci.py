#!/usr/bin/env python3
"""CI solver for Svinstian (Säkerhets-SM 2022 Kval).

svinstian.png is a line of Brädgårdschiffer (Swedish pigpen) glyphs plus
literal { } braces. Each glyph is one tic-tac-toe cell shape (which interior
walls are drawn gives the cell's row/col) plus 1-3 dots selecting one of
three 9-letter grids:

    grid A (1 dot): A B C / D E F / G H I
    grid B (2 dots): J K L / M N O / P R S      (Swedish drops Q)
    grid C (3 dots): T U V / X Y Z / Å Ä Ö       (Swedish drops W)

We segment the strip, read each glyph's walls and dot count, and look the
letter up in that public table.
"""
import sys
from PIL import Image

GRIDS = [
    ["ABC", "DEF", "GHI"],
    ["JKL", "MNO", "PRS"],
    ["TUV", "XYZ", "ÅÄÖ"],
]
# interior-wall set -> (row, col) in the 3x3 grid
WALLS_TO_CELL = {
    frozenset("RB"): (0, 0), frozenset("LRB"): (0, 1), frozenset("LB"): (0, 2),
    frozenset("TRB"): (1, 0), frozenset("TLRB"): (1, 1), frozenset("TLB"): (1, 2),
    frozenset("TR"): (2, 0), frozenset("TLR"): (2, 1), frozenset("TL"): (2, 2),
}


def columns_spans(fg, W, H):
    colhit = [any(fg[y][x] for y in range(H)) for x in range(W)]
    spans, x = [], 0
    while x < W:
        if colhit[x]:
            a = x
            while x < W and colhit[x]:
                x += 1
            spans.append((a, x))
        else:
            x += 1
    return spans


def bbox(fg, x0, x1, H):
    ys = [y for y in range(H) for x in range(x0, x1) if fg[y][x]]
    xs = [x for x in range(x0, x1) for y in range(H) if fg[y][x]]
    return min(ys), max(ys), min(xs), max(xs)


def glyph_to_letter(fg, x0, x1, H):
    y0, y1, gx0, gx1 = bbox(fg, x0, x1, H)
    h, w = y1 - y0 + 1, gx1 - gx0 + 1
    def dens(ra, rb, ca, cb):
        pts = [(y0 + int(h * r), gx0 + int(w * c))
               for r in _lin(ra, rb) for c in _lin(ca, cb)]
        on = sum(1 for (y, x) in pts if 0 <= y < H and fg[y][x])
        return on / max(len(pts), 1)
    T = dens(0.0, 0.09, 0.2, 0.8) > 0.5
    B = dens(0.91, 1.0, 0.2, 0.8) > 0.5
    L = dens(0.2, 0.8, 0.0, 0.09) > 0.5
    R = dens(0.2, 0.8, 0.91, 1.0) > 0.5
    walls = "".join(c for c, v in zip("TBLR", (T, B, L, R)) if v)
    cell = WALLS_TO_CELL[frozenset(walls)]
    dots = count_dots(fg, y0, y1, gx0, gx1, H)
    return GRIDS[dots - 1][cell[0]][cell[1]]


def _lin(a, b):
    n = max(int((b - a) * 100), 1)
    return [a + (b - a) * i / n for i in range(n + 1)]


def count_dots(fg, y0, y1, gx0, gx1, H):
    """Flood-fill blobs in the interior (frame excluded) and count them."""
    h, w = y1 - y0 + 1, gx1 - gx0 + 1
    m = 0.18
    iy0, iy1 = y0 + int(h * m), y1 - int(h * m)
    ix0, ix1 = gx0 + int(w * m), gx1 - int(w * m)
    seen = set()
    blobs = 0
    for sy in range(iy0, iy1 + 1):
        for sx in range(ix0, ix1 + 1):
            if not fg[sy][sx] or (sy, sx) in seen:
                continue
            stack, area = [(sy, sx)], 0
            while stack:
                y, x = stack.pop()
                if (y, x) in seen or not (iy0 <= y <= iy1 and ix0 <= x <= ix1) or not fg[y][x]:
                    continue
                seen.add((y, x)); area += 1
                stack += [(y+1, x), (y-1, x), (y, x+1), (y, x-1)]
            if area > (h * w) * 0.004:
                blobs += 1
    return blobs


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/handout/svinstian.png"
    im = Image.open(path).convert("L")
    W, H = im.size
    px = im.load()
    fg = [[px[x, y] > 128 for x in range(W)] for y in range(H)]
    out, brace = [], 0
    for (a, b) in columns_spans(fg, W, H):
        y0, y1, _, _ = bbox(fg, a, b, H)
        if (b - a) < 90 and (y1 - y0) > 150:          # tall & narrow -> a brace
            out.append("{" if brace == 0 else "}"); brace += 1
        else:
            out.append(glyph_to_letter(fg, a, b, H))
    print("".join(out))


if __name__ == "__main__":
    main()
