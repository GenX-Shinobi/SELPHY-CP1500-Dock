# Changelog

## 0.2.0 · Untested draft · 2026-12-08

- Added a measured reference model of the CP1500 in `reference-model/`. It has three STLs (body, feet, feature markers), an OpenSCAD source, a two-page dimensioned reference sheet (PDF), a preview, and the build scripts. All STLs are checked closed and watertight.
- The new measurements differ from the ones the dock was built on. The body is 181 × 132 × 58 (was 182.2 × 133.0 × 57.6), the DC jack centre is 38.5 up (was 33), and the lock slot is 20–23 up and 23 from the back (was 21 up, 26 from the back). The README now says so. The dock files are unchanged.

## 0.1.1 · Untested draft · 2026-12-05

- Added an optional tunnel end cap (`SELPHY_CP1500_tunnel_end_cap.stl`, about 13 g PETG) for dusty or windy shoots. It slides over the open end, which is 120 × 15 mm, with 0.1 mm side and 0.2 mm top clearance and an 80 × 2 mm breather slot. The end plate sits 18 mm beyond the farthest point a sheet can reach. Checked watertight; no collision with the tunnel. The tray and tunnel files are unchanged.
- OpenSCAD source: new `cap` part.

## 0.1.0 · Untested draft · 2026-12-03

- Snap-in tray, slide-off paper tunnel and snap test slice (STL, checked watertight)
- OpenSCAD source with named dimensions (not yet test-rendered)
- Dimensioned drawing, measurement table, print notes
- AI part-design guide v0.2

Next: print the test slice, confirm the snap on a real CP1500, adjust if needed, then release 1.0.0 as tested.
