#!/usr/bin/env python3
"""Tools for Road 3 after the painting (references/painted-windows.md, sections 9 and 10).

  audit   a person on every place where one can stand: who is hidden in crumbs, who disappears for good?
  light   sunset or night from the day picture, with warm pools round the lamps

audit needs  --depth depth.npy   one number per art pixel: the ground line of the thing (screen row at which it
                                 stands, height above the lowest floor added). -1000 where nothing can hide anybody
             --walk walk.npz     arrays x, y (foot of a person, art pixels) and s (their own ground line)
light needs  --lamps lamps.json  a list of [x, y, radius, strength 0..1], art pixels

Needs numpy, scipy and Pillow. Never writes over a file it reads.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_tools import lab  # noqa: E402

LIMIT = 2.6                           # a thing hides somebody only if it stands this many rows nearer
CRUMB = 9                             # a hidden or a visible island smaller than this is a crumb
_A = np.array([[.4122214708, .2119034982, .0883024619], [.5363325363, .6806995451, .2817188376], [.0514459929, .1073969566, .6299787005]])
_B = np.array([[.2104542553, 1.9779984951, .0259040371], [.7936177850, -2.4285922050, .7827717662], [-.0040720468, .4505937099, -.8086757660]])


def rgb(o):
    """OKLab back to picture colours"""
    c = np.clip(((np.asarray(o, float) @ np.linalg.inv(_B)) ** 3) @ np.linalg.inv(_A), 0, 1)
    return np.round(np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055) * 255).astype("u1")


def body(path=None):
    """the squares of a person round the foot: rows above it, columns beside it"""
    if path:
        a = np.asarray(Image.open(path).convert("RGBA"))[..., 3] > 127
    else:                             # nobody given: 57 high, head wider than the body
        a = np.zeros((57, 24), bool)
        a[:22, 2:22] = a[22:, 5:19] = True
    y, x = np.nonzero(a)
    return y - y.max(), x - int(round((x.min() + x.max()) / 2))


def audit(depth, x, y, s, person=None):
    """crumbs: how often a square of the picture is one. seen: how much of the person is seen at each place, 0 to 1."""
    h, w = depth.shape
    dy, dx = person if person is not None else body()
    top, left = -dy.min() + 1, -dx.min() + 1
    form = np.zeros((top + dy.max() + 2, left + dx.max() + 2), bool)
    form[dy + top, dx + left] = True
    crumbs, seen = np.zeros((h, w), int), np.ones(len(x))
    for k, (a, b, q) in enumerate(zip(np.asarray(x).astype(int), np.asarray(y).astype(int), s)):
        r, c = b + dy, a + dx
        ok = (r >= 0) & (r < h) & (c >= 0) & (c < w)
        hid = np.zeros(len(dy), bool)
        hid[ok] = depth[r[ok], c[ok]] > q + LIMIT
        seen[k] = 1 - hid.mean()
        if not hid.any():
            continue
        m = np.zeros_like(form)
        m[dy + top, dx + left] = hid
        for part in (m, form & ~m):
            l, n = ndi.label(part)
            size = np.bincount(l.ravel())
            size[0] = CRUMB
            r, c = np.nonzero((size < CRUMB)[l])
            r, c = r + b - top, c + a - left
            ok = (r >= 0) & (r < h) & (c >= 0) & (c < w)
            np.add.at(crumbs, (r[ok], c[ok]), 1)
    return crumbs, seen


def light(day, mood, lamps=(), paper=None, sheet=None, lit=None):
    """A function of the colour of a square and of the lamps near it: equal squares stay equal, nothing gets soft."""
    h, w = day.shape[:2]
    q = lab(day.reshape(-1, 3)).reshape(h, w, 3)
    b, o = q[..., 0], q.copy()
    if mood == "sunset":              # high lights go to rose, shadows to violet; it stays a bright picture
        hi = np.clip((b - .30) / .55, 0, 1)
        o[..., 0], o[..., 1], o[..., 2] = b * .86 + .018, q[..., 1] * .82 + .020 + .010 * (1 - hi), q[..., 2] * .76 - .028 + .056 * hi
        warm = np.stack([o[..., 0] * .92 + .10, o[..., 1] * .9 + .010, o[..., 2] * .9 + .036], 2)
        most, bend = .62, 1.3
    else:                             # night: half as light, blue, and at the lamps nearly the colours of the day
        green = np.clip((-q[..., 1] - .03) / .06, 0, 1)
        o[..., 0], o[..., 1], o[..., 2] = b * .54 + .03, q[..., 1] * .60 - .004, q[..., 2] * .48 - .046
        warm = np.stack([b * .97 + .02, q[..., 1] * (.92 - .22 * green) + .018, q[..., 2] * (.92 - .14 * green) + .030], 2)
        most, bend = .9, 1.35
    yy, xx = np.mgrid[:h, :w]
    glow = np.zeros((h, w))
    for x, y, r, k in lamps:          # flat on the ground: half as high as wide. Several lamps add up without burning out
        glow = 1 - (1 - glow) * (1 - np.clip(k * most * np.clip(1 - np.hypot(xx - x, (yy - y) * 1.6) / r, 0, 1) ** bend, 0, .9))
    glow = (np.round(glow * 30) / 30)[..., None]   # rings, not a gradient
    out = rgb((o * (1 - glow) + warm * glow).reshape(-1, 3)).reshape(h, w, 3)
    if lit is not None:               # the glass of a lamp, a window with light behind it: as bright as by day
        out[lit] = day[lit]
    if paper is not None:             # the sheet round the place, and the sky between the branches
        l, _ = ndi.label(np.abs(day.astype(int) - np.asarray(paper)).sum(2) < 10)
        size = np.bincount(l.ravel())
        size[0] = 0
        out[size[l] > 3] = sheet
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="what", required=True)
    a = sub.add_parser("audit")
    for n in ("--picture", "--depth", "--walk", "--out"):
        a.add_argument(n, required=True)
    a.add_argument("--person", help="a figure of the game, transparent background, feet at the lower edge")
    b = sub.add_parser("light")
    for n in ("--picture", "--out"):
        b.add_argument(n, required=True)
    b.add_argument("--mood", choices=("sunset", "night"), required=True)
    b.add_argument("--lamps")
    b.add_argument("--lit", help="mask, white where something shines by itself: the glass of the lamps")
    b.add_argument("--sheet", help="colour of the paper round the place in this light, for example 28,39,64. The corner of the picture says what is paper")
    o = p.parse_args(argv)
    day = np.asarray(Image.open(o.picture).convert("RGB"))
    if os.path.abspath(o.out) == os.path.abspath(o.picture):
        raise SystemExit("--out must be a new file")
    if o.what == "light":
        lamps = json.load(open(o.lamps)) if o.lamps else []
        sheet = [int(v) for v in o.sheet.split(",")] if o.sheet else None
        lit = np.asarray(Image.open(o.lit).convert("L")) > 127 if o.lit else None
        Image.fromarray(light(day, o.mood, lamps, day[0, 0] if sheet else None, sheet, lit)).save(o.out)
        return 0
    z, depth = np.load(o.walk), np.load(o.depth)
    if depth.shape != day.shape[:2]:
        raise SystemExit(f"depth is {depth.shape[::-1]}, the picture {day.shape[1::-1]}: they must be equal")
    crumbs, seen = audit(depth, z["x"], z["y"], z["s"], body(o.person))
    look = (day * .5).astype("u1")
    look[crumbs > 0] = 255, 40, 200
    gone = seen < .15
    r, c = z["y"][gone].astype(int).clip(0, day.shape[0] - 1), z["x"][gone].astype(int).clip(0, day.shape[1] - 1)
    look[r, c] = 90, 230, 255
    Image.fromarray(look).save(o.out)
    print(f"{len(seen)} places, {int((crumbs > 0).sum())} crumb squares (pink), {int(gone.sum())} places where one is as good as gone (blue)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
