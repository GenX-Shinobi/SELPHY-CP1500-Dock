import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Ellipse

W, D, H = 181, 132, 58          # width, depth, height (mm)
INK = "#222"; RED = "#c0262d"; GRID = "#dcdcdc"; GRID5 = "#bdbdbd"

def setup(ax, w, h, pad=14):
    ax.set_xlim(-pad, w + pad); ax.set_ylim(-pad - 4, h + pad)
    ax.set_aspect("equal"); ax.axis("off")
    for x in range(0, int(w) + 1, 10):
        ax.plot([x, x], [0, h], color=GRID5 if x % 50 == 0 else GRID, lw=.4, zorder=0)
    for y in range(0, int(h) + 1, 10):
        ax.plot([0, w], [y, y], color=GRID5 if y % 50 == 0 else GRID, lw=.4, zorder=0)

def dim(ax, x1, y1, x2, y2, text, off=(0, 0), color=INK, fs=7, rot=0):
    ax.annotate("", (x1, y1), (x2, y2), arrowprops=dict(arrowstyle="<->", lw=.6, color=color, shrinkA=0, shrinkB=0))
    ax.text((x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], text, ha="center", va="center",
            fontsize=fs, color=color, rotation=rot, bbox=dict(fc="white", ec="none", pad=.6))

def box(ax, x, y, w, h, label=None, fs=6.5, ls="-"):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec=INK, lw=.9, ls=ls))
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fs, color=INK,
                bbox=dict(fc="white", ec="none", pad=.5))

def head(ax, title, sub):
    ax.set_title(f"{title}\n", loc="left", fontsize=11, fontweight="bold", pad=2)
    ax.text(0, 1.0, sub, transform=ax.transAxes, fontsize=7.5, color="#555", va="bottom")

def page_header(fig, n):
    fig.text(.5, .975, f"Canon SELPHY CP1500 reference sheet v0.4 (your measurements, 2026-12-08), page {n} of 2",
             ha="center", fontsize=10.5)
    fig.text(.5, .958, "mm; heights from the table. Light grid = 10 mm, darker every 50. Black = measured. "
             "Red = still open. Covers closed. Not affiliated with Canon.", ha="center", fontsize=7.2, color="#444")

def page_footer(fig):
    fig.text(.5, .018, "License: see LICENSE.md in the SELPHY-CP1500-Dock repository.", ha="center", fontsize=6.8, color="#555")

with PdfPages("SELPHY_CP1500_reference_sheet_v0.4.pdf") as pdf:
    # ---------------- PAGE 1 ----------------
    fig = plt.figure(figsize=(8.5, 11)); page_header(fig, 1); page_footer(fig)

    # Top view
    ax = fig.add_axes([.08, .6, .84, .31]); setup(ax, W, D)
    head(ax, "Top", "Looking down, front edge at bottom, USB side on the left. x from the USB side, y from the front.")
    ax.add_patch(FancyBboxPatch((0, 0), W, D, boxstyle="round,pad=0,rounding_size=10", fill=False, ec=INK, lw=1.1))
    box(ax, 93, 11, 77, 110, "screen + buttons panel")
    ax.text(40, 100, "R10 corners", fontsize=6.5, ha="center")
    dim(ax, 0, -7, W, -7, "181 front edge")
    dim(ax, -7, 0, -7, D, "132", rot=90)
    dim(ax, 0, 66, 93, 66, "93")
    dim(ax, 93, 127, 170, 127, "77")
    dim(ax, 170, 40, 181, 40, "11", off=(0, 4))
    dim(ax, 176, 121, 176, 132, "11", off=(5, 0))
    dim(ax, 176, 0, 176, 11, "11", off=(5, 0))
    ax.text(W + 3, 66, "93 + 77 + 11 = 181", rotation=90, va="center", fontsize=6, color="#555")

    # Front view
    ax = fig.add_axes([.08, .37, .84, .2]); setup(ax, W, H)
    head(ax, "Front", "Standing at the front, USB side on your left.")
    box(ax, 0, 1, W, H - 1)
    ax.plot([0, W], [55, 55], color=INK, lw=.6, ls="--")
    ax.text(W / 2, 56.5, "3 mm top band (all round, diamond texture)", fontsize=6, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=.3))
    ax.text(W / 2, 27, "flap: whole face below the band folds down", fontsize=6.5, ha="center")
    for fx in (12, W - 22):
        ax.add_patch(Rectangle((fx, 0), 10, 1, fc=INK, ec=INK))
    dim(ax, 0, -7, W, -7, "181")
    dim(ax, -7, 0, -7, H, "58 incl. feet", rot=90)
    ax.text(W / 2, -16, "Flap opens 51 out; cassette reaches 183 past the front. SD card slot: behind the front flap.",
            fontsize=6.5, ha="center")

    # Back view  (x plotted from left; user's points measured from the RIGHT edge)
    ax = fig.add_axes([.08, .08, .84, .24]); setup(ax, W, H)
    head(ax, "Back", "Standing behind, ink-door side on your left. Points A-F from the RIGHT edge (power hole A/B set by owner: centred 17).")
    box(ax, 0, 0, W, H)
    R = lambda r: W - r
    box(ax, R(170), 14, 144, 41, "battery cover 144 W x 41 H (closed, flush)")
    box(ax, R(133), 5, 88, 4)
    ax.add_patch(Ellipse((R(17), 38.5), 14, 13, fill=False, ec=INK, lw=.9)); ax.plot([R(17)],[38.5],"o",color=INK,ms=2)
    for lab, r, y in (("A 10", 10, 3), ("B 24", 24, 8), ("C 26", 26, 3), ("D 45", 45, 3),
                      ("E 133", 133, 3), ("F 170", 170, 3)):
        ax.plot([R(r), R(r)], [0, H], color="#7aa0c8", lw=.5, ls=":")
        ax.text(R(r), H + y, lab, fontsize=6.3, ha="center", color="#2c5d8f")
    dim(ax, R(170), -6, R(26), -6, "144 cover")
    dim(ax, 0, -6, R(170), -6, "11")
    dim(ax, R(26), -6, W, -6, "26")
    dim(ax, R(133), -12, R(45), -12, "88 slot, 5-9 up")
    dim(ax, 0, -12, R(133), -12, "48")
    dim(ax, R(45), -12, W, -12, "45")
    dim(ax, R(24), 48, R(10), 48, "14")
    dim(ax, W + 6, 0, W + 6, 38.5, "38.5 to power-hole centre (32-45)", rot=90)
    dim(ax, R(17), 28, W, 28, "17", fs=6)
    dim(ax, -6, 14, -6, 55, "14-55 up", rot=90)
    ax.text(W / 2, -19, "Check: 11 + 144 + 26 = 181.  Slot 48 + 88 + 45 = 181.", fontsize=6.3, ha="center", color="#555")
    pdf.savefig(fig); plt.close(fig)

    # ---------------- PAGE 2 ----------------
    fig = plt.figure(figsize=(8.5, 11)); page_header(fig, 2); page_footer(fig)

    # USB side: back on left, front on right; points from FRONT edge
    ax = fig.add_axes([.08, .66, .84, .26]); setup(ax, D, H)
    head(ax, "USB side", "Facing it: back on your left, front on your right. Points 1-4 measured from the FRONT edge.")
    box(ax, 0, 0, D, H)
    F = lambda f: D - f
    box(ax, F(50), 42, 22, 11, "USB cover", fs=6)
    ax.add_patch(Rectangle((F(109), 20), 12, 3, fc="#555", ec=INK, lw=.8))
    ax.text(F(103), 26, "lock slot 12 W x 3 H", fontsize=6.3, ha="center")
    for lab, f in (("1: 28", 28), ("2: 50", 50), ("3: 97", 97), ("4: 109", 109)):
        ax.plot([F(f), F(f)], [0, H], color="#7aa0c8", lw=.5, ls=":")
        ax.text(F(f), -4, lab, fontsize=6.3, ha="center", color="#2c5d8f")
    dim(ax, 0, -10, D, -10, "132")
    dim(ax, -6, 0, -6, H, "58", rot=90)
    dim(ax, F(28), 48, D, 48, "28")
    dim(ax, F(50), 56, F(28), 56, "22")
    dim(ax, 0, 15, F(109), 15, "23")
    dim(ax, D + 6, 42, D + 6, 53, "42-53", rot=90)
    dim(ax, F(97) + 4, 20, F(97) + 4, 23, "", fs=5)
    ax.text(F(97) + 6, 18, "20-23 up", fontsize=6, ha="left")

    # Ink-door side: front on left, back on right; points from BACK edge
    ax = fig.add_axes([.08, .36, .84, .26]); setup(ax, D, H)
    head(ax, "Ink-door side", "Facing it: front on your left, back on your right. Points A-B measured from the BACK edge.")
    box(ax, 0, 0, D, H)
    Bk = lambda b: D - b
    box(ax, Bk(120), 3, 105, 51, "ink door (closed, flush)")
    for lab, b in (("B: 120", 120), ("A: 15", 15)):
        ax.plot([Bk(b), Bk(b)], [0, H], color="#7aa0c8", lw=.5, ls=":")
        ax.text(Bk(b), -4, lab, fontsize=6.3, ha="center", color="#2c5d8f")
    dim(ax, 0, -10, D, -10, "132")
    dim(ax, -6, 0, -6, H, "58", rot=90)
    dim(ax, Bk(120), H + 4, Bk(15), H + 4, "105 door")
    dim(ax, 0, 30, Bk(120), 30, "12")
    dim(ax, Bk(15), 30, D, 30, "15")
    dim(ax, D + 6, 3, D + 6, 54, "door 3-54 up = 51 tall", rot=90)

    # Notes
    ax = fig.add_axes([.08, .05, .84, .27]); ax.axis("off")
    lines = [
        ("Decided", True, INK),
        ("- 3 mm top band (55-58 up) runs unbroken all round; every sleeve lip grips only that band.", False, INK),
        ("- Ink door stays usable in the sleeve; the floor ends flush on that side, no fence.", False, INK),
        ("- SD slot is behind the front flap. Battery cover, ink door and USB cover are flush outlines (keep-clear).", False, INK),
        ("", False, INK),
        ("Resolved since v0.2", True, INK),
        ("- Width 181. Height 58 incl. feet (diamond texture; earlier readings caught a low spot). Top right margin 11.", False, INK),
        ("- USB cover 42-53 up, 22 long. Ink door 3-54 up, 105 long, 12 from the front.", False, INK),
        ("- Back slot 88 long: 48 from the left, 45 from the right, 5-9 up.", False, INK),
        ("- Battery cover 144 W x 41 H, 14-55 up; its top meets the band.", False, INK),
        ("- Power hole 14 x 13, 32-45 up; centre and pin 17 from the right (owner split 16 vs 18).", False, INK),
        ("- Lock slot 12 W x 3 H, 20-23 up, 23 from the back edge.", False, INK),
        ("", False, INK),
        ("- Diamond texture is a light surface pattern, visible only at an angle: treated as 0 mm (normal fit clearance covers it).", False, INK),
        ("- All sides re-measured by the owner; 58 confirmed (feet were missed earlier).", False, INK),
        ("", False, INK),
        ("Still open: none.", True, INK),
    ]
    y = 1.0
    for t, bold, c in lines:
        ax.text(0, y, t, fontsize=8 if not bold else 9, fontweight="bold" if bold else "normal", color=c, va="top")
        y -= .066
    pdf.savefig(fig); plt.close(fig)
