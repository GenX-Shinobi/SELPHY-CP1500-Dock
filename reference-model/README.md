# Canon SELPHY CP1500 reference model

**Version 0.4 · Measured from a real printer · December 2026**

![Reference model, two views](CP1500_preview_v0.4.png)

This is a 3D model of the Canon SELPHY CP1500's outside: its size, its rounded corners, its feet, and where every door, cover, port and slot sits. It's here so nobody has to measure the printer again before designing a dock, case, stand or sleeve for it.

All the numbers come from hand measurements of one CP1500, with every value checked against the others. The reference sheet (`SELPHY_CP1500_reference_sheet_v0.4.pdf`) has every measurement drawn to scale on a 10 mm grid.

## Files

| File | What it is |
| --- | --- |
| `CP1500_body_v0.4.stl` | The printer body: 181 × 132 mm with 10 mm rounded vertical corners, from 1 to 58 mm up (it sits on the feet). |
| `CP1500_feet_v0.4.stl` | The four 7 × 7 × 1 mm foam feet. |
| `CP1500_features_v0.4.stl` | 1 mm thick markers on each face, showing where each door, cover, port and slot is, so a design can keep them clear. |
| `CP1500_reference_v0.4.scad` | Editable OpenSCAD source. Every measurement is named, with its source. Set `part` to `body`, `feet`, `features` or `all`. Not yet test-rendered in OpenSCAD. |
| `SELPHY_CP1500_reference_sheet_v0.4.pdf` | Two-page dimensioned drawing of all six faces. |
| `build_model.py` | Builds the three STLs (needs only `numpy`). |
| `make_sheet.py`, `make_preview.py` | Rebuild the reference sheet and the preview picture (`numpy`, `matplotlib`). |

All three STLs were checked as closed and watertight, with zero open edges.

## Axes

All values are in mm. The origin is the front-left-bottom corner, standing at the front.

- **X**, left to right: the USB side is at x = 0 and the ink-door side at x = 181.
- **Y**, front to back: the front face is at y = 0 and the back face at y = 132.
- **Z**, up from the table, feet included: the top is at z = 58.

## Measurements

| Face | Feature | Position |
| --- | --- | --- |
| Overall | Body | 181 W × 132 D × 58 H, feet included; 10 mm vertical corner radius |
| Overall | Top band | 3 mm, 55–58 up, runs unbroken all round; light diamond texture (no measurable depth) |
| Bottom | Feet | 7 × 7 × 1; 5 from the sides, 23 from the front, 20 from the back |
| Top | Screen and buttons panel | 77 × 110; 93 from the USB side, 11 from the front and back, 11 from the ink-door side |
| Front | Flap | the whole face below the band folds down; opens 51 out; the paper cassette reaches 183 past the front; SD card slot behind the flap |
| Back | Power hole | 14 across, 32–45 up; centre and pin 17 from the USB side, 38.5 up |
| Back | Battery cover | 144 × 41; 26–170 from the USB side, 14–55 up |
| Back | Paper slot | 88 long; 45–133 from the USB side, 5–9 up |
| USB side | USB cover | 28–50 from the front, 42–53 up |
| USB side | Lock slot | 12 × 3; 97–109 from the front, 20–23 up |
| Ink-door side | Ink door | 12–117 from the front (105 long), 3–54 up |

## What's not in the model yet

- **Swing room for moving parts.** The model doesn't show the space the front flap, the paper cassette, the ink door and the USB cover need to open. For the cassette, that's its width and height when inserted.
- **Surface shapes.** The top band and the diamond texture aren't shaped; the top band is a parameter only.
- **Front flap side edges.** The marker covers the flat part of the front face, because the flap's own side edges weren't measured.

## How this was made

The model, drawings and scripts were produced with an AI assistant (Claude, by Anthropic), working from the owner's hand measurements of a real CP1500, taken over several rounds of marked-up reference sheets. The owner settled every conflicting value.

Not affiliated with or endorsed by Canon. Canon and SELPHY are trademarks of Canon Inc., used here only to identify the hardware. License: see [LICENSE.md](../LICENSE.md).
