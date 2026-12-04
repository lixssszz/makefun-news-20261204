"""Measure the rendered page instead of eyeballing it.

    python check_layout.py <path-to-render_news4.py> spec.json entry.png

How it measures: every text run is drawn again, alone, on a blank canvas with the
renderer's own fonts, wrapping and coordinates, and its ink bounding box is read
back in pixels. Those boxes are compared with the cell, the badge rectangle and
each other. Then entry.png itself is read: the gutters and the strip between the
body text and the source line must hold nothing but paper.

Brief checks: 28 stories, at least four per region, six numbers, headline 45-70
characters, why under 90, known badge and glyph, lead story first.
Exits 1 if anything fails.
"""

import importlib.util
import json
import os
import sys
from collections import Counter

from PIL import Image, ImageDraw

rpath, spath, ipath = sys.argv[1:4]
mod = importlib.util.spec_from_file_location("renderer", rpath)
R = importlib.util.module_from_spec(mod)
mod.loader.exec_module(R)

spec = json.load(open(spath, encoding="utf-8"))
img = Image.open(ipath).convert("RGB")
W, H, M = R.W, R.H, R.M
scratch = Image.new("L", (W + 400, H + 40), 0)       # wider than the page, so overruns are seen
d = ImageDraw.Draw(scratch)
GLYPHS = {"flag", "bank", "ship", "chart", "thermo", "ballot", "globe", "warning", "dot"}
REGIONS = ["Asia", "Europe", "Middle East", "Africa", "Americas", "Oceania"]
GAP = 3                                               # px of paper wanted between stacked runs
fails, worst = [], {}


def bad(msg):
    fails.append(msg)


def note(key, slack, tag=""):
    if slack < worst.get(key, (1e9, ""))[0]:
        worst[key] = (slack, tag)


def ink(xy, text, fo):
    """Pixel box (x0, y0, x1, y1), x1/y1 exclusive, of text drawn at xy; None if empty."""
    d.rectangle([0, 0, scratch.size[0], scratch.size[1]], fill=0)
    d.text(xy, text, font=fo, fill=255)
    return scratch.getbbox()


def paper(box, what):
    """Every pixel of entry.png in box (inclusive) must be paper."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    px = img.load()
    for yy in range(y0, y1 + 1):
        for xx in range(x0, x1 + 1):
            if max(abs(a - b) for a, b in zip(px[xx, yy], R.PAPER)) > 10:
                bad(f"{what}: ink at ({xx},{yy}) {px[xx, yy]}")
                return


def overlap_x(a, b):
    return a[0] < b[2] and b[0] < a[2]


# ---- file
size = os.path.getsize(ipath)
if img.size[0] > 1024 or img.size[1] > 1024:
    bad(f"image is {img.size}, cap is 1024x1024")
if size > 1048576:
    bad(f"image is {size} bytes, cap is 1048576")

# ---- masthead and footer
title = ink((M, 16), "THE WORLD IN ONE DAY", R.f("segoeuib.ttf", 15))
note("date inside right margin", W - M - ink((M, 34), spec["date"], R.f("georgiab.ttf", 46))[2])
cl = spec.get("count_line", "")
fc = R.f("segoeui.ttf", 13)
b = ink((W - M - R.tw(d, cl, fc), 18), cl.upper(), fc)
note("count line inside right margin", W - M - b[2])
note("count line clear of title", b[0] - title[2])
deck = spec.get("deck", "")
if len(deck) > 150:
    bad("deck is cut at 150 characters")
note("deck inside right margin", W - M - ink((M, 94), deck, R.f("georgia.ttf", 15))[2])
note("deck inside masthead band", 128 - ink((M, 94), deck, R.f("georgia.ttf", 15))[3])
note("footer inside right margin", W - M - ink((M, H - 26), spec.get("footer", ""), R.f("segoeui.ttf", 11))[2])

# ---- numbers strip
nums = spec.get("numbers", [])
if len(nums) != 6:
    bad(f"{len(nums)} numbers, want exactly 6")
y = 140
ncw = (W - 2 * M) / max(1, len(nums))
for i, n in enumerate(nums):
    x = M + i * ncw
    edge = x + ncw - 8                                # the next column's rule
    note("number inside its column", edge - ink((x, y), str(n["value"]), R.f("segoeuib.ttf", 30))[2], f"number {i + 1}")
    fl = R.f("segoeui.ttf", 11)
    lines = R.wrap(d, n["label"].upper(), fl, ncw - 10)
    if len(lines) > 2:
        bad(f"number {i + 1} label needs {len(lines)} lines, 2 are drawn")
    for j, line in enumerate(lines[:2]):
        note("number label inside its column", edge - ink((x, y + 38 + j * 13), line, fl)[2], f"number {i + 1}")
y += 74 + 12

# ---- cards
stories = spec.get("stories", [])
if len(stories) != 28:
    bad(f"{len(stories)} stories, want 28")
if not stories or not stories[0].get("lead"):
    bad("first card is not the lead story")
if sum(1 for s in stories if s.get("lead")) != 1:
    bad("exactly one story must be marked lead")
per_region = Counter(s.get("region") for s in stories)
for r in REGIONS:
    if per_region.get(r, 0) < 4:
        bad(f"region {r} has {per_region.get(r, 0)} stories, want at least 4")
if set(per_region) - set(REGIONS):
    bad(f"unknown regions {set(per_region) - set(REGIONS)}")

cols = 3 if len(stories) <= 18 else 4
rows = max(1, -(-len(stories) // cols))
if (cols, rows) != (4, 7):
    bad(f"grid is {cols}x{rows}, want 4x7")
cw = (W - 2 * M) / cols
ch = (H - y - 46) / rows
pad = 8
for i, s in enumerate(stories):
    tag = f"card {i + 1}"
    cx, cy = M + (i % cols) * cw, y + (i // cols) * ch
    ix, iy, iw = cx + pad, cy + pad, cw - 2 * pad
    cell_r, cell_b = ix + iw, cy + ch - 1             # text cell right edge, row rule

    if not 45 <= len(s["head"]) <= 70:
        bad(f"{tag}: headline is {len(s['head'])} characters, want 45-70")
    if not s.get("why") or len(s["why"]) >= 90:
        bad(f"{tag}: why is {len(s.get('why', ''))} characters, want 1-89")
    if s.get("badge") not in R.BADGE_COLORS:
        bad(f"{tag}: badge {s.get('badge')!r}")
    if s.get("glyph") not in GLYPHS:
        bad(f"{tag}: glyph {s.get('glyph')!r}")

    # number and kicker against the glyph box
    k = (s.get("kicker") or "").upper()
    if len(k) > 22:
        bad(f"{tag}: kicker cut at 22 characters")
    nb = ink((ix, iy), str(i + 1), R.f("segoeuib.ttf", 17))
    kb = ink((ix + 22, iy + 3), k[:22], R.f("segoeuib.ttf", 10))
    note("card number clear of kicker", kb[0] - nb[2], tag)
    note("kicker clear of glyph", (ix + iw - 30) - kb[2], tag)
    note("glyph inside cell", cell_r - (ix + iw - 30 + 26), tag)

    # headline: all of it, in at most two lines
    fh, hl = R.fit(d, s["head"], iw, 2, [17, 16, 15, 14, 13], "georgiab.ttf")
    if " ".join(hl) != " ".join(s["head"].split()):
        bad(f"{tag}: headline does not fit two lines, text is cut")
    body = []
    yy = iy + 30
    for line in hl:
        hb = ink((ix, yy), line, fh)
        note("headline inside cell", cell_r - hb[2], tag)
        body.append(hb)
        yy += int(fh.size * 1.12)
    note("headline clear of kicker row", body[0][1] - max(nb[3], kb[3]), tag)

    # why: all of it, in at most two lines
    fw = R.f("georgia.ttf", 11)
    wl = R.wrap(d, s["why"], fw, iw)
    if len(wl) > 2:
        bad(f"{tag}: why needs {len(wl)} lines, 2 are drawn")
    yy += 2
    for line in wl[:2]:
        wb = ink((ix, yy), line, fw)
        note("why inside cell", cell_r - wb[2], tag)
        body.append(wb)
        yy += 13

    # source and badge share the last line
    fb, fsw = R.f("segoeuib.ttf", 9), R.f("segoeui.ttf", 9)
    badge = s["badge"].upper()
    bw = R.tw(d, badge, fb) + 10
    src = s.get("source") or ""
    if R.tw(d, src, fsw) > iw - bw - 6:
        bad(f"{tag}: source line is cut to make room for the badge")
    sb = ink((ix, cy + ch - 16), src, fsw)
    rect = (int(ix + iw - bw), int(cy + ch - 18), int(round(ix + iw)) + 1, int(round(cy + ch - 6)) + 1)
    tb = ink((ix + iw - bw + 5, cy + ch - 17), badge, fb)
    note("source clear of badge", rect[0] - sb[2], tag)
    note("badge label inside badge (x)", min(tb[0] - rect[0], rect[2] - tb[2]), tag)
    note("badge label inside badge (y)", min(tb[1] - rect[1], rect[3] - tb[3]), tag)
    note("source inside row", cell_b - sb[3], tag)
    for bb in body:
        note("body text clear of source line", sb[1] - bb[3], tag)
        if overlap_x(bb, rect):
            note("body text clear of badge", rect[1] - bb[3], tag)

    # entry.png itself: the strips that must be empty
    paper((cell_r + 1, cy + 6, cx + cw - 3, cy + ch - 8), f"{tag} right gutter")
    paper((sb[2] + 1, rect[1], rect[0] - 2, rect[3] - 1), f"{tag} gap between source and badge")
    low = max(bb[3] for bb in body)
    paper((ix, low, rect[0] - 2, sb[1] - 1), f"{tag} strip between body text and source")
    if i % cols == 0:
        paper((cx + 1, cy + 6, ix - 2, cy + ch - 8), f"{tag} left gutter")

NEED = {"body text clear of source line": GAP, "body text clear of badge": GAP, "source clear of badge": GAP}
for key, (slack, tag) in sorted(worst.items()):
    need = NEED.get(key, 0)
    print(f"  {key:<32} smallest clearance {slack:6.1f} px (need {need}) {tag}")
    if slack < need:
        bad(f"{key}: {slack:.1f} px at {tag or 'page'}, need {need}")

print(f"  image {img.size[0]}x{img.size[1]}, {size} bytes; {len(stories)} cards in {cols}x{rows}; "
      + ", ".join(f"{r} {per_region.get(r, 0)}" for r in REGIONS))
print("  badges: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(s['badge'] for s in stories).items())))
if fails:
    print(f"FAIL ({len(fails)})")
    for m in fails:
        print("  -", m)
    sys.exit(1)
print("OK: every text run is inside its cell, no source runs under its badge, lead is card 1")
