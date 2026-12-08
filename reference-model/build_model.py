#!/usr/bin/env python3
"""Canon SELPHY CP1500 reference model v0.4 -- STL generator (needs only numpy).

Builds two files from the owner's measurements (reference sheet v0.4, 2026-12-08):
  CP1500_body_v0.4.stl       printer body: 181 x 132 mm, R10 vertical corners, z 1-58
                             (sits on the feet)
  CP1500_feet_v0.4.stl       four 7 x 7 x 1 mm foam feet, z 0-1
  CP1500_features_v0.4.stl   1 mm thick markers on each face showing where every
                             door, cover, port and slot is (keep-clear locations)

Axes (mm): origin at the front-left-bottom corner, standing at the front.
  X = left to right, USB side at x = 0, ink-door side at x = 181
  Y = front to back, front face at y = 0, back face at y = 132
  Z = up from the table, feet included
Not affiliated with Canon. License: see LICENSE.md in this repository.
"""
import math, struct
import numpy as np

# ---- body (owner measurements) ----
W, D, H = 181.0, 132.0, 58.0   # width, depth, height incl. feet (re-measured, all sides)
R = 10.0                       # vertical corner radius, top view
BAND = (55.0, 58.0)            # 3 mm top band, unbroken all round (sleeve grips here)
SEG = 16                       # segments per corner arc
FOOT = 7.0                     # foam feet 7 x 7 mm (dock measurements, 2026-12-03)
FOOT_H = 1.0                   # feet height (owner)
FOOT_SIDE, FOOT_FRONT, FOOT_BACK = 5.0, 23.0, 20.0   # inset from sides / front / back
MARK = 1.0                     # feature marker thickness, outward from the face

# ---- features: (name, face, a0, a1, z0, z1) ----
# face 'back'  : a = x (owner measured from the right edge standing behind = USB side = x)
# face 'usb'   : a = y from the front edge
# face 'ink'   : a = y (owner measured 15-120 from the back -> y = 132-120 .. 132-15)
# face 'front' : a = x
# face 'top'   : a = x, z0/z1 = y range
FEATURES = [
    ("power hole (pin centre x17, z38.5)", "back", 10, 24, 32, 45),
    ("battery cover 144 x 41",             "back", 26, 170, 14, 55),
    ("back slot 88 long",                  "back", 45, 133, 5, 9),
    ("USB cover 22 long",                  "usb",  28, 50, 42, 53),
    ("lock slot 12 x 3",                   "usb",  97, 109, 20, 23),
    ("ink door 105 long",                  "ink",  D - 120, D - 15, 3, 54),
    ("front flap (whole face below band)", "front", R, W - R, 1, 55),  # flat face only; flap edge x not measured
    ("screen + buttons panel",             "top",  93, 170, 11, 121),
]


def rounded_rect(w, d, r, seg):
    pts = []
    for cx, cy, a0 in ((w - r, r, -90), (w - r, d - r, 0), (r, d - r, 90), (r, r, 180)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts  # counter-clockwise from above


def prism(poly, z0, z1):
    """Closed, outward-facing triangle mesh of a convex polygon extruded in Z."""
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    t = []
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        t.append(((cx, cy, z1), (x0, y0, z1), (x1, y1, z1)))        # top
        t.append(((cx, cy, z0), (x1, y1, z0), (x0, y0, z0)))        # bottom
        t.append(((x0, y0, z0), (x1, y1, z0), (x1, y1, z1)))        # side
        t.append(((x0, y0, z0), (x1, y1, z1), (x0, y0, z1)))
    return t


def box(x0, x1, y0, y1, z0, z1):
    return prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1)


def feature_box(face, a0, a1, z0, z1):
    if face == "back":  return box(a0, a1, D, D + MARK, z0, z1)
    if face == "front": return box(a0, a1, -MARK, 0, z0, z1)
    if face == "usb":   return box(-MARK, 0, a0, a1, z0, z1)
    if face == "ink":   return box(W, W + MARK, a0, a1, z0, z1)
    if face == "top":   return box(a0, a1, z0, z1, H, H + MARK)
    raise ValueError(face)


def write_stl(tris, path, name):
    with open(path, "wb") as f:
        f.write(name.encode()[:80].ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for a, b, c in tris:
            a, b, c = map(np.array, (a, b, c))
            nrm = np.cross(b - a, c - a); L = np.linalg.norm(nrm)
            nrm = nrm / L if L else nrm
            f.write(struct.pack("<12fH", *nrm, *a, *b, *c, 0))


if __name__ == "__main__":
    body = prism(rounded_rect(W, D, R, SEG), FOOT_H, H)
    write_stl(body, "CP1500_body_v0.4.stl", "CP1500 body v0.4")
    feet = []
    for x in (FOOT_SIDE, W - FOOT_SIDE - FOOT):
        for y in (FOOT_FRONT, D - FOOT_BACK - FOOT):
            feet += box(x, x + FOOT, y, y + FOOT, 0.0, FOOT_H)
    write_stl(feet, "CP1500_feet_v0.4.stl", "CP1500 feet v0.4")
    feats = []
    for name, face, a0, a1, z0, z1 in FEATURES:
        feats += feature_box(face, a0, a1, z0, z1)
    write_stl(feats, "CP1500_features_v0.4.stl", "CP1500 features v0.4")
    print("wrote CP1500_body_v0.4.stl, CP1500_feet_v0.4.stl and CP1500_features_v0.4.stl")
