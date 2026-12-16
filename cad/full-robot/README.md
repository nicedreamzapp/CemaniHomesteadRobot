> [!WARNING]
> **This is a working model of the whole robot, not a final build drawing.**
> The design is really fluid right now and can change at any time as I add new things and work out what makes the robot run right. Treat it as a snapshot of where it is today.

# Cemani full robot model (December 16, 2026)

| Front | Back |
|---|---|
| ![Cemani full robot, front](cemani-preview-front.png) | ![Cemani full robot, back](cemani-preview-back.png) |

## Files

| File | Size | Use it for |
|---|---|---|
| [`cemani-full-robot.glb`](cemani-full-robot.glb) | 74 MB | Viewing with colors and named parts (Blender, three.js, any glTF viewer) |
| [`cemani-full-robot.stl`](cemani-full-robot.stl) | 50 MB | Plain mesh for CAD or slicer tools |

To spin it in a browser instead, open the [interactive 3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).

## What is in it

- Overall size: 500 mm wide, 942 mm long, 1551 mm tall (arms homed).
- 68 named part groups: frame, the 4 steering corners, tie rods and actuators, hub motors, batteries, breakers, bucks, drivers, Teensy, ESP32, Jetson, sensors, cameras, the lift mast and both reBot arms.
- Units are meters. Y is up, and the front of the robot faces -Z.
- Both arms are in their home pose.
- The wiring is not included.
- The frame, mast, lift and shell are drawn approximations, not measured CAD. The arms come from Seeed's own reBot model.
- Made from the live 3D page on December 16, 2026.

The front steering in detail (still in the build phase): [steering-v3/cad](../../steering-v3/cad/README.md). All CAD in this repo: [CAD files](../../README.md#cad-files).
