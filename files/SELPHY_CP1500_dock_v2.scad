// SELPHY CP1500 dock, draft 2 (Dec 3, 2026): snap-in tray + slide-off paper tunnel
// Open in OpenSCAD (free, openscad.org). Set part below, press F6, then File > Export > STL.
// Units mm. X: front (cassette end) to back. Y: ink-door side (0) to USB side. Z: up.
// Heights "above table" were measured with the printer standing on its own foam feet.

part = "both";   // "tray", "tunnel", "cap" or "both" (both = preview only; export each part separately)

// ---- printer (measured Dec 3) ----
body_d = 133.0;  body_w = 182.2;  body_h = 57.6;   // Canon; height includes feet
foot = 7.0;  foot_s = 5.0;  foot_front = 23.0;  foot_back = 20.0;
top_round = 10.0;                // top edge rounding, user estimate
slot_from_ink_side = 26.0;  slot_w = 108.0;   // slot 5-6 mm above table; battery lip at 10
// USB cover starts 28 from front; lock slot starts 26 from back; DC jack 17 from USB side, 33 up

// ---- tray ----
T = 3.0;  pocket_depth = 1.5;  pocket_margin = 1.0;  clr = 1.0;
post_t = 3.0;  post_gap = 0.3;  lip_reach = 2.5;  lip_above = 3.0;  lead_slope = 1.6;
front_post_len = 24.0;  rear_post_len = 20.0;  tab_out = 5.0;
cheek_w = 8.0;  cheek_h = 45.0;   // back-face cheek beside the DC jack (plug edge is 10.5 from side)
tab_len = 20.0;  lap_t = 1.5;  lap_clr = 0.2;  peg = 4.0;  peg_clr = 0.2;

// ---- tunnel ----
tunnel_extra = 6.0;  rail_w = 4.0;  gap = 0.5;  roof_t = 3.0;
under_low = 5.0;  low_len = 30.0;  ramp_len = 30.0;  under_high = 15.0;  shield_len = 195.0;

// ---- derived ----
xf = clr;  xb = xf + body_d;
y0 = 1.0;  y1 = y0 + body_w;
zb = T - pocket_depth;  top = zb + body_h;
yo = y1 + post_gap;  W = yo + post_t;
s0 = y0 + slot_from_ink_side - tunnel_extra;  s1 = s0 + slot_w + 2*tunnel_extra;
xr = xb + clr;  xt = xr + tab_len;
ly0 = s0 - rail_w - 2;  ly1 = s1 + rail_w + 2;
L = xb + shield_len;
pegs = [[(xr + xt)/2 - peg/2, s0 + 10], [(xr + xt)/2 - peg/2, s1 - 10 - peg]];
R = top_round;

module body2d() {   // printer side profile near the USB edge; u = 0 at side face, inward negative
  hull() {
    translate([-60, zb]) square([60, top - zb - R]);
    translate([-60, zb]) square([60 - R, top - zb]);
    translate([-R, top - R]) circle(r = R, $fn = 96);
  }
}
module post_profile() {
  difference() {
    union() {
      translate([post_gap, T]) square([post_t, top + lip_above - T]);
      translate([-lip_reach, top - R]) square([lip_reach + post_gap + 0.01, R + lip_above]);
      translate([post_gap + post_t, top]) square([tab_out, lip_above]);       // finger tab
    }
    offset(r = post_gap) body2d();
    polygon([[0, top + lip_above], [-lip_reach - 1, top + lip_above - lead_slope*(lip_reach + 1)],
             [-lip_reach - 1, top + lip_above + 5], [0, top + lip_above + 5]]);   // lead-in
  }
}
module post(xa, len) translate([xa, y1, 0]) rotate([90, 0, 90]) linear_extrude(len) post_profile();

module tray() {
  difference() {
    union() {
      cube([xr, W, T]);
      translate([xr, 0, 0]) cube([tab_len, ly0 - lap_clr, T]);
      translate([xr, ly1 + lap_clr, 0]) cube([tab_len, W - ly1 - lap_clr, T]);
      translate([xr, ly0 - lap_clr, 0]) cube([tab_len, ly1 - ly0 + 2*lap_clr, lap_t]);   // rabbet
      post(xf, front_post_len);
      post(xb - rear_post_len, rear_post_len);
      translate([xb + post_gap, y1 - cheek_w, T]) cube([post_t, W - y1 + cheek_w, zb + cheek_h - T]);
      translate([xb, yo, T]) cube([post_gap + post_t, post_t, zb + cheek_h - T]);
    }
    for (fy = [y0 + foot_s, y1 - foot_s - foot], fx = [xf + foot_front, xb - foot_back - foot])
      translate([fx - pocket_margin, fy - pocket_margin, T - pocket_depth])
        cube([foot + 2*pocket_margin, foot + 2*pocket_margin, pocket_depth + 1]);
    for (p = pegs) translate([p[0] - peg_clr, p[1] - peg_clr, -1]) cube([peg + 2*peg_clr, peg + 2*peg_clr, lap_t + 1.01]);
  }
}

module roof_rails(xa, xc, ua, uc) {
  hull() {
    translate([xa, s0 - rail_w, T + ua]) cube([0.01, s1 - s0 + 2*rail_w, roof_t]);
    translate([xc - 0.01, s0 - rail_w, T + uc]) cube([0.01, s1 - s0 + 2*rail_w, roof_t]);
  }
  for (ys = [s0 - rail_w, s1]) hull() {
    translate([max(xa, xr + lap_clr), ys, T]) cube([0.01, rail_w, ua + 0.01]);
    translate([xc - 0.01, ys, T]) cube([0.01, rail_w, uc + 0.01]);
  }
}
module tunnel() {
  translate([xr + lap_clr, ly0, lap_t]) cube([xt - xr - lap_clr, ly1 - ly0, T - lap_t]);   // lap
  translate([xt, ly0, 0]) cube([L - xt, ly1 - ly0, T]);
  for (p = pegs) translate([p[0], p[1], 0]) cube([peg, peg, lap_t + 0.01]);
  roof_rails(xb + gap, xb + low_len, under_low, under_low);
  roof_rails(xb + low_len, xb + low_len + ramp_len, under_low, under_high);
  roof_rails(xb + low_len + ramp_len, L, under_high, under_high);
}

// ---- optional tunnel end cap (0.1.1): slides over the open end for dusty or windy shoots ----
cap_side_clr = 0.1;  cap_top_clr = 0.2;  cap_t = 1.6;  cap_plate = 2.0;  cap_over = 15.0;
cap_slot_w = 80.0;   cap_slot_h = 2.0;   // breather slot so air can move as the sheet travels
module end_cap() {
  yA = ly0 - cap_side_clr;  yB = ly1 + cap_side_clr;          // floor edges
  rA = s0 - rail_w - cap_side_clr;  rB = s1 + rail_w + cap_side_clr;   // rail and roof sides
  zt = T + under_high + roof_t + cap_top_clr;
  x0 = L - cap_over;  x1 = L + 0.3;                            // 0.3 gap before the end plate
  difference() {
    union() {
      translate([x0, yA - cap_t, 0]) cube([x1 - x0, cap_t, zt + cap_t]);
      translate([x0, yB, 0]) cube([x1 - x0, cap_t, zt + cap_t]);
      translate([x0, yA, 3.2]) cube([x1 - x0, rA - yA, zt - 3.2]);
      translate([x0, rB, 3.2]) cube([x1 - x0, yB - rB, zt - 3.2]);
      translate([x0, yA - cap_t, zt]) cube([x1 - x0, yB - yA + 2*cap_t, cap_t]);
      translate([x1, yA - cap_t, 0]) cube([cap_plate, yB - yA + 2*cap_t, zt + cap_t]);
    }
    translate([x1 - 0.1, (ly0 + ly1)/2 - cap_slot_w/2, 9.5]) cube([cap_plate + 0.2, cap_slot_w, cap_slot_h]);
  }
}

if (part == "tray" || part == "both") tray();
if (part == "tunnel" || part == "both") color("goldenrod") tunnel();
if (part == "cap" || part == "both") color("gray") end_cap();
