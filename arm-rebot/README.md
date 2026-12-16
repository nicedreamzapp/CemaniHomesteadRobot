# Two reBot B601-DM arms on Cemani

> **Status, December 2026:** the two arms are no longer on the buy list; they are being supplied for Cemani. Arm 2 now rides a 4040 lift mast on the back end (see [POWER-AND-WORK-MODE.md](POWER-AND-WORK-MODE.md#back-arm-lift-mast-added-december-4-2026)). See both arms move, hand off and lock for travel on the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).

Arm 1 sits on the front low box (plate below). Arm 2 rides a platform on the lift mast at the back end of the tall box. The job is one loop: arm 1 plants seeds in the bed, and arm 2 later harvests what grew from those seeds. The two arms can also hand things to each other.

Arm: Seeed reBot Arm B601-DM (open source, github.com/Seeed-Projects/reBot-DevArm). 6 joints + gripper, Damiao motors,
4.7 kg, 1.5 kg rated payload, 767 mm reach with gripper, 24 V (runs off Cemani's 24 V LiFePO4 on its own breaker),
USB-CAN board to the Jetson Orin Nano. ROS2, LeRobot, Python SDK all marked done in their repo (checked 11/18/2026).
Seeed's list price for the assembled bundle was $1,658 each (checked 11/18/2026); the Star Arm 102 leader arm (for teaching it jobs) is $200 separate.

## Power
Both arms run straight off Cemani's 24 V LiFePO4 8S pack, no wall adapter needed (Seeed ships the arm without one).
- Seeed rates each arm at DC 24 V, 10 A, so up to about 240 W per arm and 480 W for both at peak.
- A full 8S LiFePO4 pack sits at about 29.2 V. The DM-J4310 motors want 15 to 32 V (they drop out of enable outside that),
  so the whole charge range fits. The DM-J4340P limits are not published in English yet; confirm from Damiao's manual before first power-up.
- Each arm gets its own breaker and an XT30 lead off the 24 V bus (the kit's XT30 2+2 power board splits it).
- The Star Arm 102 leader arm (for teaching) runs on its own 12 V 2 A adapter.

## Mounting plate (arm 1, front low box)
`rebot-mount-plate.dxf` (made by `make_arm_plate.py`), preview `rebot-mount-plate.png`.
- 200 x 130 mm, 1/4 in 6061, same as the steering plates.
- Arm holes copied from Seeed's base plate STEP: 4x M4 (4.6 mm) on a 64 mm square, 4x M3 (3.2 mm) on a 26.88 mm square,
  screws go up from below into the arm's base.
- Sits across the two top cross rails of the front low box (about 100 mm centre to centre, judged from the
  11/11 tape photo MEASURE_side.jpg; the Blender model's 137.5 is too long), 8 M5 slots (26 mm long) into drop-in T-nuts, so
  the real spacing can be off by +-10 mm. The M4 screw heads fit in the 80 mm gap between the rails.
- Cardboard test first, same as the steering plates. The antenna on the front deck has to move; its new spot is TBD.

## Arm 2 (lift mast, back end)
Arm 2 rides a platform on a vertical 4040 rail at the back end of the tall box, raised and lowered by a lead screw. It goes up only at a stop and comes back down before driving. Details: [POWER-AND-WORK-MODE.md](POWER-AND-WORK-MODE.md#back-arm-lift-mast-added-december-4-2026).

The 11/18 plan put arm 2 on a fixed 305 x 130 mm plate across the two black top rails; the mast replaced that.

Tip check (model numbers, arm 1 alone): arm + 1.5 kg at full forward reach is about 2.5 kg·m about the front axle, against about
8 kg·m from the robot's own weight, so roughly 3x margin.

## Concept renders (December 4, 2026)
4-wheel steering (rear axle = front axle mirrored, turning the opposite way for tight turns), the frame sized to the real
robot, arm 1 on the front low box and arm 2 on the lift mast. Made by `render/render_cemani_mast.py` from the frame v3 model and
Seeed's own arm model. The arm poses in these renders (a weed in front, an apple up high) are from the older plan; the job is now planting and harvesting. These are still renders; the current, interactive version is the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).

![Cemani with 4-wheel steering and two reBot arms](renders/cemani-mast-side.jpg)

| Lift down | Lift up | 4-wheel steering |
|---|---|---|
| ![lift down for driving](renders/cemani-mast-down.jpg) | ![lift up](renders/cemani-mast-up.jpg) | ![top view, front and rear wheels both steering](renders/cemani-4ws-top.jpg) |
