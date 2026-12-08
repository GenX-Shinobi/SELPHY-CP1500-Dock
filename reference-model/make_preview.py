#!/usr/bin/env python3
"""Render CP1500_preview_v0.4.png from the three STLs (numpy + matplotlib)."""
import struct, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def load(p):
    d = open(p, "rb").read(); n = struct.unpack("<I", d[80:84])[0]
    a = np.frombuffer(d[84:], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), count=n)
    return a["v"].reshape(-1, 3, 3)

b, ft, f = (load(f"CP1500_{k}_v0.4.stl") for k in ("body", "feet", "features"))
fig = plt.figure(figsize=(12, 6))
fig.suptitle("Canon SELPHY CP1500 reference model v0.4: grey = body, black = feet, orange = keep-clear markers")
for i, (el, az, t) in enumerate([(25, -60, "front + ink-door side"), (25, 120, "back + USB side")]):
    ax = fig.add_subplot(1, 2, i + 1, projection="3d")
    ax.add_collection3d(Poly3DCollection(b, facecolor="#777", edgecolor="none", alpha=.55))
    ax.add_collection3d(Poly3DCollection(ft, facecolor="black"))
    ax.add_collection3d(Poly3DCollection(f, facecolor="orange", edgecolor="#a50", lw=.2))
    ax.set_xlim(0, 181); ax.set_ylim(-25, 157); ax.set_zlim(-60, 120)
    ax.view_init(el, az); ax.set_title(t); ax.set_axis_off()
plt.tight_layout(); plt.savefig("CP1500_preview_v0.4.png", dpi=110)
