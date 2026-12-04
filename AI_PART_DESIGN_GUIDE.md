# Designing a 3D-printed part with an AI assistant

*Guide version 0.2 · December 2026 · written with an AI assistant (Claude) and reviewed by the owner*

This guide is for designing a functional part with a chat AI when you have the object in hand and the AI doesn't. It comes from designing this dock, then looking back at what slowed it down.

**Want the AI to run this method for you?** The [AI 3D part design skill](https://github.com/GenX-Shinobi/ai-3d-part-design-skill) packages it as a Claude skill, with measurement cards, design rules, an STL checker and templates.

The short version: **you're the eyes, hands and designer; the AI is the measurement planner, geometry engine and checker.** Order matters more than anything else.

## The method, in order

1. **Brief.** Before any numbers, describe:
   - the object, with its exact model
   - what the part must do
   - how it's used and carried
   - everything that must stay usable (doors, ports, buttons, vents)
   - your printer and its bed size, and your materials
   - your measuring tools
   - your limits

   Settle the big decisions now, such as where it's used and whether it travels. On this dock, a late answer about where printing happens reshaped the whole design.
2. **Photo survey.** All six faces, straight on, with a ruler flat in frame, plus every door, flap and tray shown open. Name sides by a feature ("USB side"), not left and right. Ask the AI to list what it sees, a keep-clear list, and what it can't tell.
3. **Concepts.** Ask for two or three options with simple sketches and trade-offs: size, print time, supports, risks. You pick. If you have a better idea, describe it. On this dock, the owner's redesign was the best version.
4. **Targeted measurements.** Only what the chosen concept needs, one feature group per message. Each request should have a sketch, a reference point ("above the table, on its own feet"), mm units and an expected range. Watch for cm typed as mm, a reversed scale on the rule, measuring the whole object instead of the feature, and feet changing every height.
5. **Model.**
   - Ask for parametric source with every dimension named and traced to a measurement, plus an STL per part.
   - Ask for a drawing made from the same numbers, and a print sheet (material, orientation, bed size).
   - Ask for a watertight mesh check.
   - Make sure every keep-clear feature is confirmed clear.
6. **Test coupon.** Print just the riskiest fit (a snap, a press fit, a hinge) as a few-gram slice. Report how it fits, with a photo, then adjust and repeat. Then print the full part.
7. **Release.** If you share it, include what it fits, tested or untested status, print settings, the measurements used and a license.

## Starting-point rules experienced designers use (FDM, 0.4 mm nozzle)

Calibrate the critical ones with a coupon.

- **Clearance per side:**
  - 0.2–0.3 mm for snug, removable
  - 0.3–0.5 mm for sliding
  - 0.5–1.0 mm for loose drop-in
  - Holes print undersize, so add 0.2–0.4 mm or drill them out.
- **Walls:** multiples of 0.4 mm. At least 1.2 mm, and 2–3 mm for clips and load paths. Floors at least 1.2 mm.
- **Strength comes from perimeters.** Use 3–4 walls, and orient the part so loads and flexing run along the layers, never pulling them apart.
- **Overhangs:** up to about 45° without support. Bridges up to about 10–20 mm. Use chamfers rather than fillets on bed-side edges, and add a 0.3–0.5 mm bottom chamfer against elephant's foot.
- **Snap fits:**
  - strain ≈ 1.5 × thickness × deflection / length²
  - keep PETG under about 2–3 % and PLA under about 1–1.5 %
  - 30–45° lead-in, filleted root, a finger tab if it must release
- **Too big for the bed:** split it, and join with pegs, laps, dovetails or bolts. Keep joints flush on functional surfaces.
- **Materials:**
  - PLA: easy, but brittle and softens around 55–60 °C
  - PETG: tough and good for clips, around 70–80 °C
  - ASA/ABS: heat and UV resistant, but needs an enclosure
  - Near warm electronics, use PETG or better and never block vents.

## Prompt template

```
I want to design a 3D-printed part. Be my measurement planner and geometry
engine; I'm the eyes, hands and final designer. Follow this order: brief →
photo survey → 2-3 concepts (I pick) → targeted measurements → model →
test coupon → release.

OBJECT: [exact make and model]
JOB: [hold / protect / guide / mount / align / replace]
USE: [where, travel, setup, who, how often]
KEEP USABLE: [doors, ports, buttons, vents, screens, cables, moving parts]
MY PRINTER: [model], bed [X × Y × Z mm], nozzle [0.4], material [PETG / ...]
MY TOOLS: [calipers / steel rule mm+in / tape]
LIMITS: [size, budget, deadline, looks]

Rules: one measurement group per message, with a sketch, a reference point,
mm units and an expected range. Cross-check values and tell me when something
doesn't add up. Never invent a dimension. Give parametric source with named
dimensions traced to measurements, STLs checked watertight, a drawing, a print
sheet and a test coupon of the riskiest fit. Say clearly what is estimated or
untested.
```

## Checklist before printing the full part

- [ ] Every dimension traced to a measurement or a published spec
- [ ] Every keep-clear feature checked against the drawing
- [ ] STL closed and watertight, and it fits the bed
- [ ] Test coupon printed and fitted; parameters adjusted
- [ ] Material and orientation chosen for how the part is loaded
