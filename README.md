# SELPHY CP1500 dock and paper tunnel

**Version 0.2.0 · Untested draft · December 2026**

> **Untested draft.** Nothing has been printed and fitted yet. Start with the snap test slice, and please report how it fits by opening an issue.

![Dock: top view, side section and post section](files/dock2_drawing.png)

This is a 3D-printable dock for the **Canon SELPHY CP1500** compact photo printer. The printer snaps into a small tray for travel. When it's time to print, a paper tunnel slides onto the back of the tray. The CP1500 passes each sheet out the back about four times, once per dye layer and once for the overcoat. The tunnel covers and guides the sheet on each pass, which keeps dust and wind off it when printing outdoors.

It fits the CP1500 only. Other SELPHY models have different dimensions.

## Files

| File | Size | Notes |
| --- | --- | --- |
| `files/SELPHY_CP1500_snap_test.stl` | 10 mm slice, about 4 g | **Print this first.** It's one snap post with a strip of floor. |
| `files/SELPHY_CP1500_dock_tray.stl` | 155 × 192 × 62 mm | Holds the printer. Print standing on its floor, posts pointing up. |
| `files/SELPHY_CP1500_dock_tunnel.stl` | 194 × 132 × 21 mm | Slides onto the back of the tray. Print flat. |
| `files/SELPHY_CP1500_tunnel_end_cap.stl` | 17 × 135 × 23 mm, about 13 g | Optional. Slides over the tunnel's open end for dusty or windy shoots, with a narrow breather slot. Print standing on its end plate, open side up; no supports needed. Take it off to clear a jam. |
| `files/SELPHY_CP1500_dock_v2.scad` | n/a | Editable OpenSCAD source with every dimension named at the top. Set `part` to `tray`, `tunnel` or `cap`, render with F6 and export the STL. Not yet test-rendered. |

The STLs are checked closed and watertight. Curves and the tunnel ramp are approximated in 0.5–1 mm steps. The `.scad` file uses smooth curves.

## Reference model of the printer

The [`reference-model/`](reference-model/) folder has a measured 3D model of the CP1500 itself: the body, the feet, and markers for every door, cover, port and slot. There's also a two-page dimensioned drawing. Use it to design your own dock, case or stand without measuring the printer. See [reference-model/README.md](reference-model/README.md).

## Printing

- **Material:** PETG. The snap posts must flex about 3 mm to click on, and the printer runs warm. Avoid PLA and standard resin.
- **Bed:** each part needs a bed of 200 × 200 mm or larger. 256 mm printers (such as Bambu Lab X1, P1 and A1) fit each part. A 180 mm bed (such as the A1 mini) doesn't.
- **Snap test:** hold the slice against the printer's USB side and press. The lip should click over the rounded top edge and hold. If it's loose or won't seat, adjust `top_round` or `lip_reach` in the `.scad` file and re-export.

## How it fits the printer

- **Tray floor:** runs under the full printer, with four pockets for the printer's 7 × 7 mm foam feet.
- **Snap posts:** two, on the USB side. The front post clears the USB cover and the SD slot. The rear post clears the lock slot. A finger tab on each post releases it.
- **DC jack:** a cheek sits beside it, with an open notch, so the power plug fits while docked.
- **Kept clear:** the ink-door side and the front are open, so the ink door, the front flap, the SD slot, the screen and the buttons all work with the printer docked.
- **Tunnel fit:**
  - It's 120 mm wide inside, offset to match the rear paper slot.
  - Its roof sits between the top of the slot and the battery-recess lip, so the optional battery (NB-CP2LI) still fits.
  - It ramps up after the first 30 mm to give curled sheets room.
  - It's 195 mm long. A postcard sheet with tabs travels 177 mm at most.
- **Table space:** about 52 cm in use, including the paper cassette sticking out the front.

## Measurements used

All measurements are in mm, taken with the printer standing on its own feet.

| Feature | Value |
| --- | --- |
| Body (Canon spec) | 182.2 W × 57.6 H × 133.0 D, feet included |
| Rear paper slot | 108 wide, 26 from the ink-door side (viewed from the back), 5 to 6 above the table |
| Battery recess | lip 10 above the table, 14 deep |
| Foam feet | 7 × 7; 5 from the sides, 23 from the front, 20 from the back |
| DC jack | center 33 up, 17 from the USB side |
| USB side | lock slot bottom 21 up, 26 from the back; USB cover 28 from the front |
| Top edge | rounding about 10 (estimated) |
| Paper cassette | reaches 183 past the front when inserted |

The dock files above were built from these December 3 measurements. The [reference model](reference-model/) was measured more carefully afterward, and some values differ: body 181 × 132 × 58, DC jack centre 38.5 up, lock slot 20–23 up and 23 from the back. The dock hasn't been updated to match yet; check the snap and the DC notch with the test slice.

## Designing your own part with AI

[AI_PART_DESIGN_GUIDE.md](AI_PART_DESIGN_GUIDE.md) explains the method, with a prompt template and design rules. The [AI 3D part design skill](https://github.com/GenX-Shinobi/ai-3d-part-design-skill) lets Claude walk you through it.

## How this was made

**The design, files and documentation were produced with an AI assistant (Claude, by Anthropic)**, working from the owner's photos and measurements of a real CP1500. The owner made the design decisions. A script checked the STLs as closed and watertight. The physical fit hasn't been tested yet. Treat the dimensions as a careful first draft, and confirm with the test slice. The method is written up in [AI_PART_DESIGN_GUIDE.md](AI_PART_DESIGN_GUIDE.md) and packaged as the [AI 3D part design skill](https://github.com/GenX-Shinobi/ai-3d-part-design-skill).

## License

© GenX-Shinobi. Licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/). You may print, share and adapt it for non-commercial use, with credit. See [LICENSE.md](LICENSE.md).

Not affiliated with or endorsed by Canon. Canon and SELPHY are trademarks of Canon Inc., used here only to identify compatible hardware. Use at your own risk, and don't leave the printer unattended while printing in the dock.
