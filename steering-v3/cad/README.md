> [!WARNING]
> **Still in the build phase. Please don't build from this yet.**
> I haven't built or tested this steering on the real robot yet. These files are my working design, and parts of it may change once I put it together. I don't recommend anyone build or use it until you've completely thought it through yourself, or wait for me to build it first and post how it went.

# Front steering CAD (front axle: 2 corners, tie rod, actuator)

Units are mm. x = right, y = forward, z = up, and z = 0 is the bottom face of the 2020 frame.

## Files in this folder

| File | What it is |
|---|---|
| [`front_steering_assembly.step`](front_steering_assembly.step) | STEP assembly of the front axle, straight-ahead pose, every solid named. This is an earlier build: the collar was not picked yet (placeholder solids) and the bearings use M6 bolts. It does not match the parts ordered on 11/18 (see [PARTS-ORDERED.md](../PARTS-ORDERED.md)). |
| [`viewer.html`](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3/cad/viewer.html) + `viewer_data.js` | Spin the same earlier build in a browser and click a part to highlight it |
| [`parts_list.json`](parts_list.json) | Part names, counts and sources for that build |
| [`renders/`](renders/) | Still renders: iso, front, top, exploded corner |

The design notes for the clevis-pin version (part table, rebuild steps) are in [CAD-README.md](../../docs/rebuild-2026/frame-v3/assembly/CAD-README.md) and the measurement check in [CHECK.md](../../docs/rebuild-2026/frame-v3/assembly/CHECK.md). The laser-cut plate outlines are in [steering-v3-view/plates/](../../steering-v3-view/plates/).

The whole robot as planned now is on the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).
