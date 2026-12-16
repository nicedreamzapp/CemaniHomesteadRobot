> [!WARNING]
> **Still in the build phase. Please don't build from this yet.**
> I haven't built or tested this steering on the real robot yet. These files are my working design, and parts of it may change once I put it together. I don't recommend anyone build or use it until you've completely thought it through yourself, or wait for me to build it first and post how it went.

> [!CAUTION]
> **This CAD does not match the parts I ordered on 11/18 yet.** It is the clevis-pin build from November 16. The ordered front axle uses a Ruland clamp collar, 15 mm standoffs under the steering plate and M5 x 40 screws, and those are not in this model. What was ordered: [PARTS-ORDERED.md](../PARTS-ORDERED.md).

# Front steering CAD (front axle: 2 corners, tie rod, actuator)

Parametric model (OpenCascade via cadquery). Units are mm. x = right, y = forward, z = up, and z = 0 is the bottom face of the 2020 frame. Design notes and the part table: [CAD-README.md](../../docs/rebuild-2026/frame-v3/assembly/CAD-README.md). Measurement check: [CHECK.md](../../docs/rebuild-2026/frame-v3/assembly/CHECK.md).

## Files in this folder

| File | What it is |
|---|---|
| [`front_steering_assembly.step`](front_steering_assembly.step) | Full STEP assembly of the front axle, straight-ahead pose, every solid named and colored |
| [`front_steering_assembly.glb`](front_steering_assembly.glb), [`front_steering_assembly.stl`](front_steering_assembly.stl) | The same assembly for viewing |
| [`corner_right_exploded.glb`](corner_right_exploded.glb) | The front-right corner, pulled apart |
| [`parts/`](parts/) | One STEP per unique part (40 files), plus [`steering_plate_left.dxf`](parts/steering_plate_left.dxf) and [`steering_plate_right.dxf`](parts/steering_plate_right.dxf) laser-cut outlines. Read [`parts/WARNING.txt`](parts/WARNING.txt) first |
| [`build_front_cad.py`](build_front_cad.py) | The script that builds everything here (edit DIMS / FRAME / CAT at the top) |
| [`make_index.py`](make_index.py) | Writes the per-part render index |
| [`clash_report.json`](clash_report.json) | Interference and clearance checks at 0 and ±30° |
| [`parts_list.json`](parts_list.json) | Part names, counts and sources for this build |
| [`viewer.html`](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3/cad/viewer.html) + `viewer_data.js` | Spin it in a browser, click a part to highlight it, click again to isolate it |
| [`renders/`](renders/) | Still renders: iso, front, top, exploded corner |

The earlier build that used to be in this folder (collar not picked, M6 bearing bolts) is still in the git history.

The whole robot as planned now is on the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).
