// Canon SELPHY CP1500 reference model: parametric source
// Version: 0.4 (geometry matches the tested Python build; this .scad file itself
// has not been rendered) | Date: 2026-12-08
// From the owner's hand measurements, reference sheet v0.4. Not affiliated with Canon.
// License: see LICENSE.md in this repository.
//
// How to use: open in OpenSCAD (free, openscad.org). Change numbers below, press F6
// to render, then File > Export > STL. Set `part` to export one piece at a time.
// Units: mm. Origin = front-left-bottom corner, standing at the front.
// X = left to right (USB side at x=0, ink-door side at x=W)
// Y = front to back (front face y=0, back face y=D)
// Z = up from the table, feet included.

part = "all";   // "body", "feet", "features", "all"

// ---- body ----
W = 181;        // width, front edge (sheet v0.4, owner-corrected from 182.2)
D = 132;        // depth, front to back (confirmed on both side views)
H = 58;         // height incl. feet (owner re-measured all sides)
R = 10;         // vertical corner radius, top view
band_z0 = 55;   // 3 mm top band, 55-58 up, unbroken all round
foot = 7;  foot_h = 1;            // foam feet 7 x 7 x 1 (dock measurements + owner)
foot_side = 5;  foot_front = 23;  foot_back = 20;   // insets from sides / front / back
mark = 1;       // feature marker thickness, outward from the face
$fn = 64;

// ---- back face (x measured from the USB side = owner's right edge, standing behind) ----
power_x = [10, 24];   power_z = [32, 45];   // centre and pin x=17 (owner split 16 vs 18), z=38.5
batt_x  = [26, 170];  batt_z  = [14, 55];   // 144 W x 41 H
slot_x  = [45, 133];  slot_z  = [5, 9];     // 88 long

// ---- USB side (y from the front edge) ----
usb_y   = [28, 50];   usb_z   = [42, 53];   // USB cover 22 long, 11 high
lock_y  = [97, 109];  lock_z  = [20, 23];   // lock slot 12 x 3

// ---- ink-door side (owner measured 15-120 from the back) ----
ink_y   = [D-120, D-15]; ink_z = [3, 54];   // 105 long, 51 tall

// ---- front and top ----
flap_x  = [R, W-R];   flap_z  = [1, 55];    // whole face below the band; flap edge x not measured
panel_x = [93, 170];  panel_y = [11, 121];  // screen + buttons panel, 77 x 110

module body() {   // sits on the feet: z = foot_h to H
  hull() for (x = [R, W-R], y = [R, D-R]) translate([x, y, foot_h]) cylinder(r = R, h = H - foot_h);
}

module feet() {
  for (x = [foot_side, W - foot_side - foot], y = [foot_front, D - foot_back - foot])
    translate([x, y, 0]) cube([foot, foot, foot_h]);
}

module features() {
  // back
  for (f = [[power_x, power_z], [batt_x, batt_z], [slot_x, slot_z]])
    translate([f[0][0], D, f[1][0]]) cube([f[0][1]-f[0][0], mark, f[1][1]-f[1][0]]);
  // USB side
  for (f = [[usb_y, usb_z], [lock_y, lock_z]])
    translate([-mark, f[0][0], f[1][0]]) cube([mark, f[0][1]-f[0][0], f[1][1]-f[1][0]]);
  // ink-door side
  translate([W, ink_y[0], ink_z[0]]) cube([mark, ink_y[1]-ink_y[0], ink_z[1]-ink_z[0]]);
  // front flap
  translate([flap_x[0], -mark, flap_z[0]]) cube([flap_x[1]-flap_x[0], mark, flap_z[1]-flap_z[0]]);
  // top panel
  translate([panel_x[0], panel_y[0], H]) cube([panel_x[1]-panel_x[0], panel_y[1]-panel_y[0], mark]);
}

if (part == "body" || part == "all") color("dimgray") body();
if (part == "feet" || part == "all") color("black") feet();
if (part == "features" || part == "all") color("orange") features();
