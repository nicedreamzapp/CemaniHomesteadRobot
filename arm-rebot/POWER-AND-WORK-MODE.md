# Cemani power and work mode

Status: design direction agreed, December 4, 2026. This page records the current operating concept and separates decisions from items that still need bench testing or engineering validation.

## Core operating concept

Cemani will use two primary modes:

1. **Transport mode:** both reBot arms are folded close to the chassis and mechanically secured. The arms stay parked while the rover navigates. This keeps the center of gravity lower and closer to the chassis, reduces arm motion and vibration, and avoids having to coordinate arm motion with chassis motion at speed.
2. **Work mode:** Cemani approaches the work area, stops, positions itself for access, stabilizes, and then operates the arms while stationary or moving only under a deliberately controlled low-speed procedure. After the task, the arms return to their latched transport position before travel resumes.

The intended work cycle is:

`approach → stop → position wheels/chassis → stabilize → deploy/work → stow/latch → travel`

This is the baseline architecture for Cemani's main job loop: the front arm plants seeds in the bed, and the back arm later harvests what grew from those seeds. It avoids making high-speed mobile manipulation a requirement.

## Power budget

### Drive system

- Four ZLLG80ASM250 hub motors, rated 250 W each: **1,000 W combined motor nameplate rating**.
- Two ZLAC8015D dual-motor drivers, controlled by the Teensy 4.1 over Modbus RS-485.
- The 1,000 W figure is a rated capability, not the rover's constant draw. Actual battery consumption depends on speed, acceleration, terrain, tire resistance, steering, payload, and how much torque the motors are producing.

### Battery

The current pack is two DC House 12 V 30 Ah LiFePO4 batteries from June 2025, wired in series.

- Series connection: approximately **24 V nominal** (25.6 V for two 12.8 V batteries).
- Capacity remains **30 Ah**, not 60 Ah.
- Nominal energy: approximately **768 Wh** (25.6 V × 30 Ah).
- Typical full-charge voltage for a 24 V / 8S LiFePO4 pack: approximately **29.2 V**.

The long runtime observed in normal use is consistent with the rover operating well below the combined 1 kW motor nameplate rating for much of its duty cycle. Runtime should be judged from measured battery energy/current under real tasks, not by adding motor nameplate ratings and assuming continuous full draw.

### Planned arms

The plan is for two Seeed reBot B601-DM arms, each rated by Seeed at 24 V, 10 A (about 240 W maximum electrical input per arm). Both together therefore represent up to about **480 W at their stated maximum**, not a continuous expected draw.

The arms are planned to run from Cemani's 24 V battery bus, each on its own breaker and power lead. The DM-J4310 voltage range is documented as 15–32 V and accommodates the pack's charge range. The DM-J4340P voltage limits still need confirmation from Damiao documentation before first power-up. Confirm the battery BMS continuous and peak current ratings, wiring, connectors, breaker sizing, and voltage compatibility for the complete arm assemblies before connecting both arms.

The arms are not expected to draw their maximum continuously. Actual consumption will depend on payload, reach, acceleration, joint posture, and whether they are holding position. Measure current during representative motions before making runtime claims.

## Four-wheel steering and work positioning

The planned four-wheel steering is valuable for positioning Cemani at a work site:

- Counter-phase steering (front and rear axles turning in opposite directions) gives a tighter turning circle at low speed.
- In-phase steering lets Cemani crab sideways to line up beside a garden bed, tree, coop, or other target without a large chassis turn.
- This can let the arms work closer to the target and avoid unnecessary reach. Reducing arm reach reduces the moment applied to the chassis and is a more direct stability benefit than steering angle alone.

**Important geometry distinction:** changing wheel angles does not, by itself, widen the support footprint. The current frame plan lists an 18 in wheelbase and about 21 in outside-tire width. A wider support footprint would require the wheel contact points to move outward mechanically, not merely rotate through steering.

### What steering actually does to the footprint (checked against `steering-v3/PHYSICS.md`)

Each wheel sits 111.5 mm outboard of its kingpin, directly beside it. Steering therefore swings each tire's contact patch around its kingpin on a 111.5 mm arc. At the full 30° steering angle:

- each patch moves about **15 mm inward** (111.5 × (1 − cos 30°)), so the side-to-side stance gets slightly *narrower*;
- each patch moves about **56 mm forward or back** (111.5 × sin 30°), and because the tie rod turns both wheels on an axle the same way, one patch goes forward while the other goes back. The axle's tipping line skews, but its middle does not move.

So with this linkage, **wheels pointed straight give the widest stance Cemani has.** Steering cannot be used as an active stability system that spreads the wheels when both arms reach to one side. It can only change wheel *positions* within that small arc, never outward past straight-ahead. A real wider stance would need separate hardware (outriggers or a track-widening mechanism), which is not in the plan.

Steering should therefore be treated as a way to place the chassis close to the work and in the right orientation, then return the wheels to straight (or near straight) before loaded arm work, not as a substitute for outriggers or a wider track.

## Stationary holding and steering sequence

The ZLAC8015D system can command zero wheel speed, but the robot should not assume that an electronic zero-speed command is equivalent to a fail-safe mechanical brake. Confirm the actual zero-speed holding behavior, current draw, fault response, and behavior when driver power is removed.

There is also a specific interaction with Cemani's steering geometry: the steering design has a large kingpin-to-wheel offset (about 111.5 mm). The steering physics analysis finds that trying to turn the wheels while the hub motors hold the tires stationary can demand substantially more steering force than allowing the tires to roll through the small arc created by steering.

Therefore, the intended sequence is:

1. Stop the rover at the work location.
2. While steering to the required wheel angles, command the relevant hub wheels to creep through the small rolling arc required by the steering geometry. Do not fight the steering actuator by holding the tires stationary.
3. Once the wheels reach the desired angles, command zero speed and verify that the chassis is stationary.
4. Confirm the holding behavior under the expected load before deploying the arms.

This sequence must be tested on the completed front and rear steering systems. A separate mechanical parking brake or other fail-safe restraint may still be needed, especially on slopes or if arm forces can move the chassis.

## Load stability when the arms work

Arm placement (from `arm-rebot/README.md`): arm 1 sits on the front low box, and arm 2 rides the lift mast at the back end of the tall box (see below).

When both arms work on the same side, the combined load can shift the center of gravity laterally and create a tipping moment. When an arm reaches forward or backward, it can also create a longitudinal tipping moment. The direction and size of the risk depend on both arm bases, their poses, payloads, chassis mass distribution, and ground slope.

Design priorities:

- Keep batteries and other heavy components as low and near the chassis center as the packaging allows.
- Approach the target so the arms can work close to the robot; avoid maximum reach when a closer chassis position is possible.
- Keep the arms' combined payload and reach within a tested stability envelope.
- Treat two arms carrying or manipulating a load on the same side as a combined-load case, not as two independent 1.5 kg payload allowances.
- Use slow, controlled arm trajectories and avoid sudden acceleration or simultaneous motions that swing both arms' mass outward.
- Evaluate front/rear and side-to-side tipping separately, including sloped and uneven ground.
- Do not rely on steering angle or motor holding torque as protection against tipping.

The existing arm-plan tipping estimate is a preliminary model, not a validated safe working-load rating. Recalculate it using the final frame geometry, actual battery and component locations, both arm mounting positions, real arm masses, and the combined arm poses. Validate with conservative physical tests before allowing autonomous loaded work.

## Suspension and precision

The frame uses coil-over suspension. Suspension movement can let the chassis bob or roll as an arm accelerates, contacts an object, or lifts a load. That movement can reduce planting or picking precision even if the wheels remain in place.

A work-mode suspension solution may be useful, such as increased damping, a mechanical travel restraint, or a lockout if the final suspension hardware supports one. No suspension lock is assumed to exist today. First measure chassis motion during arm movements and loaded manipulation; then decide whether a lockout or other change is justified.

## Transport safety

The folded arms should be mechanically latched for travel. Do not rely only on servo holding torque to keep the arms folded. The latch and mounting structure must withstand vibration and bumps without transferring damaging shock loads into the arm joints.

Before driving, the controller should verify or require confirmation that:
- both arms are in their defined stowed poses;
- transport latches are engaged;
- no arm is carrying a loose object;
- the steering and drive systems are in the travel configuration.

## Back arm lift mast (added December 4, 2026)

Arm 2 (the harvesting arm) rides a platform on a vertical 4040 rail mounted to the back of the tall box, instead of sitting on a fixed plate. A lead screw carries the platform up and down, with the motor on top of the mast. The mast stands about 3 ft above the tall box top, with two braces from near its top down to the back corners of the tall box.

| Driving: platform down | Working: platform raised 2 ft | Side |
|---|---|---|
| ![mast down](renders/cemani-mast-down.jpg) | ![mast up](renders/cemani-mast-up.jpg) | ![mast side](renders/cemani-mast-side.jpg) |

- **Why:** the back arm can reach from bed level up to roughly 6 ft (tall tomatoes, trellised beans, fruit trees) without a bigger arm.
- **Tipping:** tipping comes mainly from how far the arm reaches out, not how high it sits. Raising the arm at a stop adds little static risk; height matters most when driving, braking or on a slope.
- **Rule:** the platform goes up only in work mode, after the rover has stopped, and returns to the bottom before Cemani drives.
- **Stiffness (rough, to verify):** the arm at full reach with 1.5 kg puts about 25 N·m of bending on the mast. A 3 ft 4040 flexes on the order of 1.5 mm under that, and the braces make it much stiffer. Carriage play (V-wheels or linear rail) matters more for precision than rail flex.
- **Holding:** a lead screw holds the platform at height with the power off, so it cannot slide down on its own.

Script: `render/render_cemani_mast.py` (`MAST=down|up`, `LIFT=` raise in mm). Concept only: mast length, carriage, screw and motor are not sized or chosen yet.

**Update, December 14, 2026 (3D plan):** the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html) now uses a T8 lead screw with a 40 mm lead for the lift, at 400 mm/s. A lead that fast may back-drive when unpowered, so the "Holding" point above needs checking: it may need a brake or a powered hold. The 3D page also adds a travel lock: for driving, the lift goes down and arm 2's gripper clamps the 4040 rail.

## Decisions recorded

- Arms stay folded and mechanically secured during normal travel.
- Arm manipulation is a stop-and-work operation, not a high-speed driving operation.
- Four-wheel steering is used to maneuver and position the chassis close to the target, including crab alignment where useful.
- Wheels go back to straight (or near straight) before loaded arm work, because straight is the widest stance; steering narrows the track slightly.
- Steering angle alone does not widen the support footprint; the stability benefit comes mainly from better chassis placement and shorter arm reach.
- The arms share the existing 24 V battery bus in the planned design, with separate protection for each arm, subject to electrical compatibility and current-capacity checks.
- The back arm rides a platform on a braced 4040 lift mast (about 3 ft of travel); it rises only at a stop and returns to the bottom before driving.
- Work mode must account for combined arm loads, chassis suspension motion, and stationary holding behavior.

## Validation checklist before loaded autonomous work

- [ ] Confirm ZLAC zero-speed holding, current draw, fault behavior, and power-loss behavior on the actual rover.
- [ ] Test the steering creep sequence with the hub motors, first on the front axle and then with four-wheel steering.
- [ ] Confirm the DM-J4340P voltage limits and the complete arm assemblies' supply requirements.
- [ ] Verify battery BMS continuous/peak current capability and size wiring, connectors, and breakers for measured loads.
- [ ] Measure drive, steering, and arm current during representative real tasks.
- [ ] Recalculate combined two-arm stability using final mass properties and actual frame geometry.
- [ ] Test conservative static loads and arm poses on level ground before any slope or autonomous loaded test.
- [ ] Measure suspension/chassis movement during arm operation and decide whether a work-mode restraint is needed.
- [ ] Design and test positive mechanical transport latches for both arms.
- [ ] Size the lift mast: 4040 length, brace layout, carriage type, lead screw and motor; measure deflection and play with the arm at full reach and full height.
- [ ] Re-run the tipping check with the back arm at full height, including braking and slope cases.

This page records the agreed design direction. It does not certify a safe payload, safe slope, or safe autonomous manipulation envelope.
