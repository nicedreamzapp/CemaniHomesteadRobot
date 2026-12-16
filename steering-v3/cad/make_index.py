# writes renders/parts/index.json and README.md from parts_list.json
import json, os
D = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(f"{D}/parts_list.json"))
FITS = {
 "2020_side_rail_front_portion": "your existing frame side rail; the bearing's outer 2 bolts go into its bottom slot",
 "2020_cross_rail_265": "your existing front and middle cross rails; the inboard rail butts into the front one",
 "2020_inboard_rail": "64 mm inboard of the side rail, L bracket to the front cross rail; the bearing's inner 2 bolts go into its bottom slot",
 "2020_cross_piece": "between the side rail and the inboard rail behind the bearing, 2 L brackets",
 "2020_L_bracket": "inside corners: inboard rail to front cross rail, cross piece to both rails, actuator stub to side rail; M5 screws + T-nuts",
 "tnut_m5_2020": "dropped into the bottom slot of the side rail and the inboard rail, 2 each, under the bearing holes",
 "step_sleeve_12od_5p2id": "inside each of the bearing's 4 ear holes, centers the M5 bolt",
 "washer_m5": "under each bearing bolt head, against the bearing ear",
 "m5x18_bearing_bolt": "up through washer, sleeve and bearing ear into the T-nut (4 per bearing)",
 "ucf204-12_housing": "flat against the bottom of the side rail + inboard rail, 4 bolts",
 "ucf204_zerk": "threaded into the bearing housing boss",
 "ucf204-12_insert": "inside the housing, turns; the clevis pin goes through it",
 "ucf204_set_screw": "2 in the insert ring, tightened onto the clevis pin",
 "clevis_pin_3-4x2-1-2_cut": "head sits on top of the inner ring between the rails; shank down through inner ring, collar and steering plate (cut to 52 mm under the head)",
 "clamp_collar_3-4_double_split_half": "2 halves clamp the pin right under the bearing inner ring; the plate bolts to their bottom face",
 "collar_clamp_screw_M5x22": "2 per collar, across the split, clamp the halves on the pin",
 "collar_to_plate_M5x12_flathead": "up through countersunk holes in the steering plate into a tapped hole in each collar half",
 "steering_plate_left": "under the collar on the left pin; black plate bolts under it; tie rod heim on its front tab",
 "steering_plate_right": "under the collar on the right pin; black plate bolts under it; tie rod heim on its front tab; actuator on the back hole",
 "black_shock_plate": "under the steering plate, 4 M5 x 25 through the plate slots",
 "screw_M5x25_SHCS": "up through black plate and steering plate slots, fender washer + nylock on top",
 "fender_washer_M5x20": "on top of the steering plate under each M5 nylock",
 "nylock_M5": "on top of each fender washer",
 "shock_module_envelope": "hangs under the black plate (fit envelope, not a real part drawing)",
 "wheel_8in_hub_motor_envelope": "on the shock module knuckle (fit envelope)",
 "bolt_5-16x1.5_hex": "down through the heim ball, the 8 mm spacer and the steering plate front tab",
 "heim_spacer_5-16x8": "between the heim ball and the steering plate",
 "nylock_5-16": "under the steering plate on the heim bolt",
 "bolt_1-4x1.5_hex": "down through the right steering plate's back hole and the actuator rod eye",
 "nylock_1-4": "under the actuator rod eye",
 "2020_actuator_stub": "under the left side rail, 10-1/4 in behind the front axle, L bracket to the rail",
 "actuator_rear_pin_bracket_PLACEHOLDER": "under the stub, holds the actuator's back end on a vertical pin (stand-in for the LA-LD bracket)",
 "pin_6.35x40": "through the bracket and the actuator's back tab",
 "heim_CF5_5-16-24_RH": "one on each end of the tie rod, bolted to each steering plate's front tab",
 "tie_rod_5-16-24": "threaded ~12 mm into each heim, 246 mm eye to eye",
 "jam_nut_5-16-24": "on the rod against each heim, lock the length",
 "actuator_LACT4P_body": "back tab on the bracket pin",
 "actuator_LACT4P_rod": "rod eye under the right steering plate, 1/4 bolt",
}
idx = []
for t, v in P.items():
    idx.append(dict(name=t, qty_front=v["qty"], source=v["source"], note=v["note"], alone=f"{t}_alone.png", inplace=f"{t}_inplace.png", step=f"../../parts/{t}.step", fits_to=FITS.get(t, "")))
os.makedirs(f"{D}/renders/parts", exist_ok=True)
json.dump(idx, open(f"{D}/renders/parts/index.json", "w"), indent=1)
K = json.load(open(f"{D}/clash_report.json"))
rows = "\n".join(f"| {t} | {v['qty']} | {v['source']} | {v['note']} |" for t, v in P.items())
readme = f"""# Cemani front steering CAD (2 front corners + front axle)

Real parametric model (OpenCascade via cadquery 2.8). Units mm. x = right, y = forward, z = up, z = 0 is the bottom face of the 2020 frame.
Rebuild: `~/.local/cadenv/bin/python build_front_cad.py` (edit DIMS / FRAME / CAT at the top). Renders: `node render.mjs`, then `~/.local/cadenv/bin/python make_index.py`.

## Files
- `front_steering_assembly.step`: full assembly, every solid named and colored, straight-ahead pose
- `parts/*.step`: one STEP per unique part; `parts/steering_plate_left.dxf` / `_right.dxf`: laser-cut outlines
- `front_steering_assembly.glb` / `.stl`: for viewing; `corner_right_exploded.glb`
- `viewer.html`: spin it, click a part in the list to highlight, click again to isolate (works from file://, data in viewer_data.js)
- `renders/`: iso, front, top, exploded_corner; `renders/parts/`: each part alone + in place, `index.json`
- `clash_report.json`: interference + clearances at 0 and +/-30 deg; `CHECK.md`: the measurement check (OK / WRONG per item)

## Parts (front only)
source: buy = order it, have = already on the robot / bought, laser-cut = cut from DXF, placeholder = stand-in until picked

| Part (STEP name) | Qty | Source | Size / note |
|---|---|---|---|
{rows}

## Design changes on 11/16 (from sourcing + CHECK.md)
- Bearing to frame: **M5** (2020 standard) drop-in T-nuts, M5 washers, step sleeves 12 OD x 5.2 ID (M6 drop-ins don't fit a 2020 6 mm slot). Bolt length **M5 x 18**: an M5 x 30 runs 11.4 mm into the solid rail core (set `m5bL=30` to see the clash).
- Pin: 3/4 x 2-1/2 clevis pin, head on top of the bearing inner ring, **cut to 52 mm under the head** (as bought it hits the black plate and the shock top eye).
- Collar: 3/4 double-split clamp collar (no flange). The plate is locked to it with 2 M5 x 12 flat heads into a tapped hole in each half.
- Tie rod: Matt's 200 mm rod uncut, 246 mm eye to eye, arm holes moved ahead of the axle (12.5 out, 57.3 forward) on a front tab of each plate. Each heim gets an 8 mm spacer and a 5/16 x 1-1/2 bolt.
- Actuator eye 11 mm under the plate (its rod is 20 mm thick), level with the back pin; front bolt 1/4 x 1-1/2.

## Kinematics (right wheel driven by the actuator, left solved from the tie rod)
- straight: actuator {K['straight']['kin']['stroke']:.1f} mm pin to pin
- right wheel +30: left {K['+30']['kin']['aL']:.1f} deg, actuator {K['+30']['kin']['stroke']:.1f} mm
- right wheel -30: left {K['-30']['kin']['aL']:.1f} deg, actuator {K['-30']['kin']['stroke']:.1f} mm  (actuator range 246-346)

## Assumed values (catalog / drawing, caliper on arrival)
- UCF204-12 (standard catalog): 86 square, 4 holes 12 mm on a 64 mm square, flange 12 thick (catalog 11-12), housing height 26 (catalog 25.5), overall 33 with insert (catalog A0 33.3), insert OD 29, boss 56 dia, 2 set screws, zerk on the boss.
- Clevis pin 3/4 x 2-1/2: head 1-1/8 OD x 1/4, grip 57.5 (listing), cross hole 4.8.
- Clamp collar: 3/4 ID x 1-1/2 OD x 1/2 wide, 2 x M5 clamp screws (stand-in for the cart's AZSSMUK / McMaster 6436K16 size).
- LACT4P: from parts/9_actuator_dimension_drawing_feedback.png. Rear tab 20 x 18 x 18, hole 12 from the gearbox face, gearbox 82 x 42, motor 40 dia parallel to the tube, tube 30.5 dia, rod 20 dia.
- CF5 heim: listing table (22.23 head, 11.1 ball, 12.7 shank, 34.93 center to end, 17.45 thread depth).
- 2020: B-type 6 mm slot profile, 5.6 mm slot depth to the core.
- Black plate 56 x 100 x 6 with holes 41 x 65.5 (tape readings and viewer). The shock module and wheel are envelopes copied from the viewer's guesses: for fit only, not for manufacture.

## Known open items
- The LA-LD bracket's pin is parallel to its base, so screwed flat under the stub its pin would be horizontal. The actuator needs a vertical pin, so the CAD shows a placeholder vertical-pin clevis.
- The black-plate screw heads sit inside the guessed shock upright envelope. That's a flaw in the envelope, not a real clash; check it on the robot.
- `make_plates.py` / its DXFs are the old 10/21 kingpin plates. Use `parts/steering_plate_*.dxf` from this CAD instead (cut only after the bearings and collar are calipered).
"""
open(f"{D}/README.md", "w").write(readme)
print(len(idx), "parts indexed")
