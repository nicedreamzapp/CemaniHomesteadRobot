<div align="center">

<h3>Built with <a href="https://tnkr.ai">Tnkr</a> and <a href="https://www.seeedstudio.com/reBot-Arm-B601-DM-Bundle.html">Seeed Studio</a></h3>

<a href="https://tnkr.ai"><img src="https://img.shields.io/badge/Join-Tnkr-111111?style=for-the-badge&logo=rocket&logoColor=white" alt="Join Tnkr"></a> <a href="https://discord.gg/DGqEXhQ3Sb"><img src="https://img.shields.io/badge/Tnkr-Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Tnkr Discord"></a> <a href="https://www.seeedstudio.com/reBot-Arm-B601-DM-Bundle.html"><img src="https://img.shields.io/badge/Seeed_Studio-reBot_Arm-0E8A16?style=for-the-badge&logo=seeed&logoColor=white" alt="Seeed Studio reBot Arm"></a>

# Control the robot arms right from your screen

## No joystick. No code. Grab the arm with your mouse or your finger and move it.

<a href="https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html"><img src="assets/readme/arm-controller-demo.gif" width="900" alt="A cursor grabs each robot arm on the 3D page and drags it around, the arm bends to follow, then Home arms puts them back"></a>

### [▶ Open the arm controller](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html)

**Works on a computer or a phone. Nothing to install.**

I built a controller where you just reach in and move the robot like it is sitting in front of you. Press on the claw and drag it, and the whole arm bends to follow your hand the way a real arm would. No joints to figure out, no sliders, no joystick to learn.

| Do this | And the robot does this |
|---|---|
| **Drag the claw** | The whole arm follows your mouse or finger |
| **Two fingers, or hold Shift** | Pulls the claw toward you or pushes it away |
| **Double tap one joint** | Turns just that joint, with its real limits shown on a ring |
| **Double tap the fingers** | Opens and closes the gripper |
| **Drag the lift** | Raises and lowers the back arm on the mast |
| **Drag a wheel** | Steers the robot |

Every move is checked against every part of the robot as you go, so the arm stops the moment it would touch something. The joints move at their real speeds and stay inside their real limits. **Home arms**, **Travel lock** and **Undo** are one tap away.

<table><tr><td>

⚠️ **Cemani is changing every day.** I adjust the design daily as I add new things and learn what makes the robot run right. Right now I'm waiting on the last steering parts to arrive. When they do, the 4-wheel steering goes on, and that will be one of the biggest milestones of this whole build.

</td></tr></table>

---

# Made possible by Tnkr and Seeed Studio

<table>
<tr>
<td width="50%" valign="top">

## [Tnkr](https://tnkr.ai)

**A full stack workspace for building real robots.** Tnkr brought the two reBot arms to Cemani, and it is where builders share their robots, kits and know how.

**Join Tnkr:** [tnkr.ai](https://tnkr.ai)<br>
**Chat with the builders:** [Tnkr Discord](https://discord.gg/DGqEXhQ3Sb)<br>
**See what people are building:** [Explore](https://tnkr.ai/explore)<br>
**Robot kits:** [tnkr.ai/kits](https://tnkr.ai/kits)<br>
**Docs and the desktop app:** [tnkr.ai/docs](https://tnkr.ai/docs)<br>
**Follow:** [X](https://x.com/tnkrdotai) · [LinkedIn](https://www.linkedin.com/company/tnkr-ai) · [Instagram](https://www.instagram.com/tnkrhq/) · [GitHub](https://github.com/tnkrai)

</td>
<td width="50%" valign="top">

## [Seeed Studio](https://www.seeedstudio.com)

**The maker of the reBot Arm B601-DM**, the arm on both ends of Cemani. The front arm plants seeds, and the back arm, up on the lift, harvests what grew.

**Get the arm:** [reBot Arm B601-DM](https://www.seeedstudio.com/reBot-Arm-B601-DM-Bundle.html)<br>
**Arm guide:** [reBot wiki](https://wiki.seeedstudio.com/rebot_arm_b601_dm_grasping_demo/)<br>
**Arm code and CAD:** [reBot-DevArm on GitHub](https://github.com/Seeed-Projects/reBot-DevArm)<br>
**Chat with the community:** [Seeed Discord](https://discord.gg/eWkprNDMU7)<br>
**Follow:** [X](https://x.com/seeedstudio) · [YouTube](https://www.youtube.com/@SeeedStudio) · [GitHub](https://github.com/Seeed-Studio)

</td>
</tr>
</table>

### Come build with us: [Join Tnkr](https://tnkr.ai) and say hi on the [Tnkr Discord](https://discord.gg/DGqEXhQ3Sb)

---

# Cemani Homestead Robot

**A 4-wheel-steering homestead robot with two robot arms on a lift mast. Open source: the code, the build docs, the CAD and an interactive 3D model are all here.**

<a href="https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html"><img src="cad/full-robot/cemani-preview-front.png" width="440" alt="Cemani, the whole robot: 4-wheel steering, the front arm on the low box and the back arm on the 4040 lift mast"></a>

## Everything in one place

| | |
|---|---|
| **[Interactive 3D robot](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html)** | The whole robot as planned now. Spin it, steer all four wheels, play the arm handoff, lock the arms for travel, see every wire. Works on a phone. |
| **[Full robot model](cad/full-robot/README.md)** | The whole robot as .glb and .stl, 68 named part groups (snapshot of December 16, 2026) |
| **[All build docs](#docs)** | Frame, 4-wheel steering, arms, lift mast, power and work mode, history |
| **[CAD files](#cad-files)** | Every CAD file in this repo, by assembly |
| **[Parts list](https://nicedreamzwholesale.com/robot-parts/)** | What goes on the robot, with where to buy it |
| **[Wiring guide](https://nicedreamzapp.github.io/CemaniHomesteadRobot/docs/wiring/)** | One tab per component, real photos, every wire |
| **[Arms](arm-rebot/README.md)** | Two Seeed reBot B601-DM: the front arm plants seeds, the back arm (on the lift) harvests |
| **[Videos](#demo)** | The real robot driving, pulling a cart, and the build |

<em>The design is really fluid right now and can change at any time as I add new things and work out what makes the robot run right. The 3D page and the full robot model are a snapshot of where it is today, and the 4-wheel steering is still in the build phase, so please don't build from the steering CAD yet.</em>

<em>Note: this is our first plan. There are definitely some discrepancies with the frame, and we have not completed the four wheel steering yet, so you will most likely see some changes.</em>

Watch Cemani in action:

[![Cemani homestead robot](https://img.youtube.com/vi/0qXQJy85foM/hqdefault.jpg)](https://www.youtube.com/watch?v=0qXQJy85foM)

<em>Real build footage and the stock room.</em>

<p align="center">
  <a href="https://youtu.be/NWnGvvdvRik">
    <img src="https://img.youtube.com/vi/NWnGvvdvRik/maxresdefault.jpg" width="640" alt="Backyard robot demo">
  </a>
  <br>
  <em>▶ Watch the demo on YouTube</em>
</p>

### Autonomous AI-Powered Homestead Rover

![Status](https://img.shields.io/badge/Status-Robot_Brain_Live-green?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Claude_+_YOLOv8_+_Depth_AI-purple?style=for-the-badge)
![Power](https://img.shields.io/badge/Power-24V_LiFePO4_1kW-orange?style=for-the-badge)
![Control](https://img.shields.io/badge/Control-Text_From_Phone-blue?style=for-the-badge)

**What this is:** the firmware, server, browser UI and Python code for a four-hub-motor rover I built for my homestead. It is for hobbyists who want a working reference for a Teensy, ESP32, Jetson and Node.js robot with network-bridged control. It is not a plug-and-play product, and you need the hardware listed below to use most of it.

**Text it commands from your phone. It drives itself, avoids obstacles, detects 601 objects, builds 3D maps, and texts you back.**

**Status, December 2026:** the original rover drives, detects, maps and takes text commands (videos below). It is now mid-rebuild: the new 2020 frame (v3) is built, and the 4-wheel steering starts with the front axle. The Glideforce steering actuator and Cytron motor driver are both here; the last front steering part, the Ruland collars from Zoro, is still on backorder. The rear axle copies the front. Two Seeed reBot B601-DM arms are being supplied for Cemani: the front arm plants seeds, and the back arm, on a 4040 lift mast, harvests what grew from them ([arm plans](arm-rebot/)). Parts list: [nicedreamzwholesale.com/robot-parts](https://nicedreamzwholesale.com/robot-parts/).

A 1kW, four-hub-motor rover for a homestead, with its own firmware, a WebSocket control server, a browser command center, and a Jetson "brain" that turns text messages into obstacle-checked moves.

[Demo](#demo) | [Docs](#docs) | [CAD files](#cad-files) | [Quick Start](#quick-start) | [What I Built](#what-i-built) | [Robot Brain](#robot-brain) | [3D Mapping](#3d-mapping) | [AI Vision](#ai-vision) | [Architecture](#architecture) | [Hardware](#hardware) | [Roadmap](#roadmap)

---

![Cemani from the back: the 4040 lift mast with arm 2, and arm 1 on the front low box](cad/full-robot/cemani-preview-back.png)

*The back of the robot from the [full robot model](cad/full-robot/README.md) (December 16, 2026). Spin it on the [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html).*

---

### Command Center

![Command Center](docs/command-center.png)

*Real-time web interface: dual PTZ cameras with AI object detection, 3D LIDAR point cloud, and skid-steer drive*

</div>

<a id="docs"></a>

## Docs

**The build now**
- [Full robot model](cad/full-robot/README.md): the whole robot as .glb and .stl
- [Cemani 3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html): the whole robot as planned now (start here)
- [Parts list](https://nicedreamzwholesale.com/robot-parts/) and [hardware inventory](HARDWARE-INVENTORY.md) (every part on the robot now)
- [Wiring guide](https://nicedreamzapp.github.io/CemaniHomesteadRobot/docs/wiring/): one tab per component, real photos, every wire
- [Arms: two reBot B601-DM](arm-rebot/README.md) and [power, work mode and the lift mast](arm-rebot/POWER-AND-WORK-MODE.md)

**Frame and 4-wheel steering (2026 rebuild)**
- [Rebuild overview](docs/rebuild-2026/README.md), [frame v3](docs/rebuild-2026/frame-v3/README.md), [frame v3 parts](docs/rebuild-2026/frame-v3/PARTS.md)
- Steering: [what is ordered](steering-v3/PARTS-ORDERED.md), [front axle parts](steering-v3/PARTS-FRONT.md), [all 4 corners](steering-v3/PARTS-4WS.md), [fit check](steering-v3/FIT_CHECK.md), [physics](steering-v3/PHYSICS.md)
- Steering CAD notes: [CAD-README](docs/rebuild-2026/frame-v3/assembly/CAD-README.md), [measurement check](docs/rebuild-2026/frame-v3/assembly/CHECK.md); copies kept with frame v3: [fit check](docs/rebuild-2026/frame-v3/assembly/FIT_CHECK.md), [front parts](docs/rebuild-2026/frame-v3/assembly/PARTS-FRONT.md), [all 4 corners](docs/rebuild-2026/frame-v3/assembly/PARTS-4WS.md)
- Tools: [live 3D steering corner](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3-view/corner-cart.html), [buy list](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3-view/buy-list.html), [steering plate template](steering-v3-view/template/)

**Software**
- [Quick start](#quick-start), [setup and placeholders](#setup-configure-these-before-running), [camera relay](mac-camera-relay/README.md)

**Project**
- [Contributing](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), [security](SECURITY.md), [credits](CREDITS.md), [license](LICENSE)

**History** (kept as a record, not the current design)
- [Frame v2 plan](docs/rebuild-2026/frame-v2/README.md) (October 2026), [LIDAR grid debug log](LIDAR_GRID_MOVEMENT_DEBUG.md) (December 2025), [safety failure diagnostic](SAFETY_FAILURE_DIAGNOSTIC.md) (January 2026), [archived steering viewers](docs/archive/README.md) (November 2026, old frame)

<a id="cad-files"></a>

## CAD files

> [!WARNING]
> **Still in the build phase. Please don't build from this yet.**
> I haven't built or tested the 4-wheel steering on the real robot yet. These files are my working design, and parts of it may change once I put it together. I don't recommend anyone build or use it until you've completely thought it through yourself, or wait for me to build it first and post how it went.

Everything below is in this repo, grouped by assembly. The steering CAD is explained in [steering-v3/cad/README.md](steering-v3/cad/README.md).

| Assembly | Files | What it is |
|---|---|---|
| Front axle steering (2 corners + tie rod + actuator) | [`steering-v3/cad/`](steering-v3/cad/README.md): [`front_steering_assembly.step`](steering-v3/cad/front_steering_assembly.step), `.glb`/`.stl`, [`parts/`](steering-v3/cad/parts/) (40 part STEPs + 2 plate DXFs), [`build_front_cad.py`](steering-v3/cad/build_front_cad.py) | Full STEP assembly (clevis-pin build, November 16), one STEP per part and the script that builds them. **Still in the build phase, and it does not match the parts ordered 11/18 yet** (Ruland collar, 15 mm standoffs, M5 x 40). Browser view: [`viewer.html`](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3/cad/viewer.html), part list: [`parts_list.json`](steering-v3/cad/parts_list.json), renders: [`renders/`](steering-v3/cad/renders/) |
| Steering plates | [`steer-plate-left-fixA.dxf`](steering-v3-view/plates/steer-plate-left-fixA.dxf), [`steer-plate-right-fixA.dxf`](steering-v3-view/plates/steer-plate-right-fixA.dxf) | Laser-cut outlines, ¼ in aluminum. Printable test template: [`make_template.py`](steering-v3-view/template/make_template.py), [`make_template_pdf.py`](steering-v3-view/template/make_template_pdf.py) |
| Frame v3 + 4-wheel steering geometry | [`cemani_frame_v3.py`](docs/rebuild-2026/frame-v3/model/cemani_frame_v3.py), [`callouts.py`](docs/rebuild-2026/frame-v3/model/callouts.py) | Blender script that builds the frame v3 model and renders it (see [frame v3](docs/rebuild-2026/frame-v3/README.md#model)) |
| Whole robot | [`cemani-full-robot.glb`](cad/full-robot/cemani-full-robot.glb), [`cemani-full-robot.stl`](cad/full-robot/cemani-full-robot.stl) | Whole robot model, 68 named part groups, exported from the 3D page on December 16, 2026. A working snapshot, not a build drawing: frame, mast, lift and shell are drawn approximations, wiring not included. See [cad/full-robot](cad/full-robot/README.md) |
| Arms | [`rebot-mount-plate.dxf`](arm-rebot/rebot-mount-plate.dxf), [`make_arm_plate.py`](arm-rebot/make_arm_plate.py) | Arm 1 mounting plate (laser cut). Arm 2 rides the lift mast instead |
| Arms on the robot (renders) | [`render_cemani_mast.py`](arm-rebot/render/render_cemani_mast.py), [`render_cemani_with_arm.py`](arm-rebot/render/render_cemani_with_arm.py), [`urdf_arm.py`](arm-rebot/render/urdf_arm.py) | Blender scripts that place Seeed's arm (URDF + meshes) on the frame v3 model. The arm CAD itself comes from Seeed: [Seeed-Projects/reBot-DevArm](https://github.com/Seeed-Projects/reBot-DevArm) |
| Frame v2 (history) | [`cemani_frame.py`](docs/rebuild-2026/frame-v2/model/cemani_frame.py) | Blender script for the October 2026 frame plan |
| Vendor parts | [ZLAC8015D driver STEP](ZLAC8015D%20V4.0/ZLAC8015D%20V4.0/ZLAC8015D%20V4.0%20Drawings/ZLAC8015D-V4_0-20250311.STEP), [ZLLG80ASM250 hub motor STP](ZLLG80ASM250-4096%20V2.18/ZLLG80ASM250-4096%20V2.18%20Drawings/ZLLG80ASM250-4096%20V2.18-20240808.stp) | Maker drawings, included for reference |

**Not in the repo yet, plainly:**
- There is no STEP of the whole robot. The [full robot model](cad/full-robot/README.md) is a mesh (.glb/.stl) export of the 3D page, and its frame, mast, lift and shell are approximations.
- The front steering CAD does not match the parts ordered 11/18 yet (Ruland collar, 15 mm standoffs, M5 x 40 screws).
- No rear axle STEP yet (it will be a copy of the front), and no measured CAD for the lift mast or the arm 2 platform beyond the approximations in the full robot model.


<a id="demo"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-banner.svg" width="100%" alt="01. Demo. Four videos of the real robot"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-r1.svg" width="100%" alt="Firewood cart. 1kW rover pulling a loaded metal cart around the homestead. Four videos. A mobility test, a maneuverability test and a speed test, plus the firewood cart."></picture>

https://github.com/user-attachments/assets/6a05e239-ce66-46ee-b951-474730370bfe

---

<table>
<tr>
<td width="33%">

https://github.com/user-attachments/assets/9921ebb9-426a-4740-9e35-a875a7818416

*Mobility test*

</td>
<td width="33%">

https://github.com/user-attachments/assets/a52f8c41-8795-4027-825c-4a8bdb81a10c

*Maneuverability*

</td>
<td width="33%">

https://github.com/user-attachments/assets/fd26b6ea-948a-4a99-8cf5-652a429bc2db

*Speed test*

</td>
</tr>
</table>

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s01-rule.svg" width="100%" alt="">


<a id="what-i-built"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-banner.svg" width="100%" alt="02. What I built. Every layer is original code in this repo"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-r1.svg" width="100%" alt="Designed, wired and coded by Matt Macosko. Every layer below is original code in this repo. Credits. Upstream parts are credited in CREDITS.md."></picture>

- **Motor firmware** ([`teensy-robot/src/main.cpp`](teensy-robot/src/main.cpp), [`modbus.cpp`](teensy-robot/src/modbus.cpp), [`safety.cpp`](teensy-robot/src/safety.cpp)): Teensy 4.1 drives two ZLAC8015D drivers over Modbus RS-485, caps autonomous `AUTO_*` commands at 10 RPM, and stops if commands stop arriving for 500ms.
- **Wireless bridge** ([`esp32-robot-controller/src/main.cpp`](esp32-robot-controller/src/main.cpp)): ESP32 links the Teensy to the server over WiFi and reads the Xbox controller.
- **Control server** ([`vps-server/server.js`](vps-server/server.js), [`server-odometry.js`](vps-server/server-odometry.js), [`server-navigation.js`](vps-server/server-navigation.js), [`server-scan-matcher.js`](vps-server/server-scan-matcher.js)): Node.js WebSocket hub with encoder odometry, an occupancy grid with A* pathfinding and frontier exploration, and LIDAR-fingerprint loop closure.
- **Command center UI** ([`vps-server/public/index.html`](vps-server/public/index.html), [`js/lidar3d.js`](vps-server/public/js/lidar3d.js), [`js/gamepad-control.js`](vps-server/public/js/gamepad-control.js)): browser dashboard with camera feeds, 3D LIDAR view and skid-steer drive.
- **Robot brain** ([`robot-brain/brain.py`](robot-brain/brain.py)): distance and turn moves from encoder feedback, obstacle checks from LIDAR and ultrasonics, text and HTTP control.
- **Detection pipeline** ([`jetson-object-detection/detect.py`](jetson-object-detection/detect.py), [`object_tracker.py`](jetson-object-detection/object_tracker.py)): tracking, context-aware thresholds and indoor/outdoor/living filters wrapped around an upstream YOLOv8 model.
- **LIDAR relay** ([`jetson-lidar/lidar_relay.py`](jetson-lidar/lidar_relay.py)) and **3D mapper** ([`mac-visualizer/hybrid_3d_mapper.py`](mac-visualizer/hybrid_3d_mapper.py)): streams RPLidar scans and fuses them with monocular depth.

**Upstream, not mine:** YOLOv8 and the OIV7 weights (Ultralytics), Depth Anything V2, the Claude API (Anthropic, `claude-haiku-4-5` for command parsing), Bluepad32 (Xbox on ESP32), Three.js, and the ZLAC/ZLLG vendor manuals included for reference. See [CREDITS.md](CREDITS.md).

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s02-rule.svg" width="100%" alt="">


<a id="robot-brain"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-banner.svg" width="100%" alt="03. Robot brain. Text it commands from your phone"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-r1.svg" width="100%" alt="Natural language. It understands natural language, moves autonomously, and reports back. Unrecognized text. Anything unrecognized goes to Claude, which maps it to one of the commands. The HTTP API works alone. Phone control needs your own bridge; the HTTP API works without it."></picture>

### Phone Commands

| You Text | Robot Does |
|----------|-----------|
| `forward 6` | Drives forward 6 feet, avoids obstacles |
| `back 3` | Reverses 3 feet |
| `turn left 90` | Turns left 90 degrees |
| `explore` | Wanders autonomously, avoiding everything |
| `home` | Returns to starting position |
| `status` | Texts back position, battery, obstacles |
| `check the yard` | Anything unrecognized goes to Claude, which maps it to one of the commands above |
| `stop` | Emergency stop |

### How It Works

```
Your Phone (iMessage)
    |
    v
Mac Mini (message relay, not in this repo)
    |
    v
Jetson Orin Nano (robot-brain/brain.py)
    ├── Claude API parses natural language
    ├── Plans movement from sensor data
    ├── LIDAR + ultrasonic obstacle avoidance
    └── Sends motor commands via WebSocket
            |
            v
      VPS Server (command routing)
            |
            v
      ESP32 -> Teensy 4.1 -> Motors
```

### Web Command Center

The server relays `brain_command` messages from the browser to the brain, and the brain answers with `brain_status` and `brain_result` (forward, backward, turn, explore, go_home, stop, set_home, text). The **BRAIN** panel UI that sends these is not included in this repo snapshot; the committed UI has its own EXPLORE button that uses the server-side navigator.

### Texting: what you need to supply

`brain.py` does not talk to iMessage directly. It reads incoming texts from `~/.claude/mobile-inbox.txt` and replies by running `~/send-imessage.sh`. Neither file, nor the Mac relay that fills them, is in this repo, so phone control needs your own bridge. The HTTP API below works without it.

### API

```bash
# Start the brain on Jetson (needs websocket-client and ANTHROPIC_API_KEY for the Claude fallback)
pip install -r robot-brain/requirements.txt
cd robot-brain && bash start.sh

# HTTP endpoints (port 5000)
curl -X POST localhost:5000/command -d '{"action":"forward","value":3}'
curl -X POST localhost:5000/text -d '{"text":"go forward 6 feet"}'
curl localhost:5000/status
```

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s03-rule.svg" width="100%" alt="">


<a id="3d-mapping"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-banner.svg" width="100%" alt="04. 3D mapping and AI vision. Sensor fusion and 601-class detection"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-r1.svg" width="100%" alt="601 classes. Real-time object detection on Jetson Orin Nano. 1M points. Photorealistic 3D output from fused camera depth and LIDAR. ~11 ms per frame. With a TensorRT engine present."></picture>

**Real-time photorealistic 3D environment mapping using sensor fusion**

```
PTZ Cameras (2x)         RPLidar A1M8 (360°)
      |                        |
      v                        v
Depth Anything V2        Laser Point Cloud
(Mac M1 GPU)             (8000 samples/sec)
      |                        |
      +--------+-------+------+
               |
        Point Cloud Fusion
        • Voxel grid (10cm cells)
        • Dynamic vs static classification
        • Wall confirmation (3+ observations)
        • 1M point photorealistic output
               |
               v
        Three.js 3D Visualization
        (live in browser)
```

| Feature | Detail |
|---------|--------|
| **Monocular Depth** | Depth Anything V2 from single camera |
| **LIDAR Fusion** | Laser calibrates monocular depth scale |
| **PTZ Scanning** | Automated camera sweep patterns |
| **Dead Reckoning** | Encoder-based odometry (4096 counts/rev) |
| **Persistence** | Confirmed walls save to disk |

<a id="ai-vision"></a>

### AI Vision

**601-class real-time object detection on Jetson Orin Nano**

- **YOLOv8n trained on Open Images V7** (`yolov8n-oiv7`), run through a TensorRT engine when present (~11ms per frame)
- **Indoor mode:** furniture, appliances, household items
- **Outdoor mode:** vehicles, wildlife, landscape
- **Living mode:** people, animals, threats (the autonomous navigator in [`autonomous.py`](jetson-object-detection/autonomous.py) stops for these)
- Detections overlay on live camera feeds in browser

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s04-rule.svg" width="100%" alt="">


<a id="architecture"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s05-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s05-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s05-banner.svg" width="100%" alt="05. Architecture and hardware. Five devices, one rover"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/b77b664b5089db935c9dc91e94b06d6e1eda57d0/assets/readme/s05-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/b77b664b5089db935c9dc91e94b06d6e1eda57d0/assets/readme/s05-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/b77b664b5089db935c9dc91e94b06d6e1eda57d0/assets/readme/s05-r1.svg" width="100%" alt="4 hub motors, 1kW total. 4x ZLLG80ASM250, 250W each. 24V LiFePO4 8S. 768Wh. ~80 lbs. 100+ lbs payload tested."></picture>

```
┌──────────────────────────────────────────────────────────────┐
│                                                                │
│   Phone ──► Mac ──► Jetson (Robot Brain)                      │
│                        ├── YOLOv8 Detection                   │
│                        ├── LIDAR Streaming                    │
│                        └── Autonomous Navigation              │
│                              |                                 │
│   Browser ◄──► VPS Server (WebSocket Hub) ◄──► ESP32          │
│                     ├── Command routing          |             │
│                     ├── Frame relay          Teensy 4.1        │
│                     └── Brain control         ├── Modbus       │
│                              |                ├── Sensors      │
│                         Mac Mini M1           └── Motors       │
│                         └── Depth Anything V2                  │
│                         └── 3D Mapping                         │
│                                                                │
└──────────────────────────────────────────────────────────────┘
```

### Compute Stack

| Device | Role |
|--------|------|
| **Teensy 4.1** | Motor control, Modbus, sensors, safety watchdog |
| **ESP32** | WiFi/Bluetooth bridge, Xbox controller (Bluepad32) |
| **Jetson Orin Nano Super** | Robot brain, YOLOv8, LIDAR relay |
| **Mac Mini M1** | Depth Anything V2, 3D mapping, iMessage relay |
| **VPS** | WebSocket hub, web UI hosting, API |

<a id="hardware"></a>

### Hardware

Wiring guide: one tab per component, real photos, every wire: [open the guide](https://nicedreamzapp.github.io/CemaniHomesteadRobot/docs/wiring/)

| Component | Specification |
|-----------|---------------|
| **Drive** | 4x ZLLG80ASM250 hub motors (250W each, 1kW total) |
| **Drivers** | 2x ZLAC8015D (Modbus RS-485) |
| **LIDAR** | RPLidar A1M8 (360°, 8000 samples/sec, 12m range) |
| **Cameras** | 2x Sricam PTZ (1080p, ONVIF, pan/tilt) |
| **Ultrasonics** | 4x JSN-SR04T (corners: FL, FR, RL, RR) |
| **Compass** | HMC5883L magnetometer |
| **GPS** | Serial @ 38400 baud |
| **Encoders** | 4096 counts/rev (built into ZLAC drivers) |
| **Power** | 24V LiFePO4 8S (2x 12.8V 30Ah in series), about 768Wh |
| **Wheels** | 8" pneumatic, direct hub motor drive |
| **Frame** | 2020 aluminum extrusion |
| **Weight** | ~80 lbs, 100+ lbs payload tested |
| **Speed** | ~4.8 mph turbo (200 RPM firmware cap), ~0.24 mph autonomous (10 RPM cap) |

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s05-rule.svg" width="100%" alt="">


<a id="quick-start"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-banner.svg" width="100%" alt="06. Quick start and setup. Read the safety notes before powering the motors"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-r1.svg" width="100%" alt="Safety first. Read CLAUDE.md and the safety notes before powering the motors. Not tested clean. I have not tested these steps on a clean machine. Secrets scrubbed. Replace the placeholders with your own before anything connects."></picture>

Read [CLAUDE.md](CLAUDE.md) and the safety notes before powering the motors. Keep the Xbox controller within reach and keep your hands clear of the robot.

Requirements I can confirm from the code:

- **Control server:** Node.js and npm (`express` 5 and `ws` 8, see [`vps-server/package.json`](vps-server/package.json)).
- **Teensy 4.1 and ESP32 firmware:** PlatformIO ([`teensy-robot/platformio.ini`](teensy-robot/platformio.ini), [`esp32-robot-controller/platformio.ini`](esp32-robot-controller/platformio.ini)).
- **Robot brain:** Python 3 on the Jetson, `websocket-client`, and `ANTHROPIC_API_KEY` for the Claude fallback.
- **Object detection:** a Jetson, set up with [`jetson-object-detection/setup.sh`](jetson-object-detection/setup.sh).

Steps:

```bash
# 1. Control server (listens on port 3001)
cd vps-server
npm install
cp auth.example.json auth.json   # set your own username and password
node server.js                   # without auth.json it runs with no login

# 2. Robot brain (on the Jetson)
pip install -r robot-brain/requirements.txt
cd robot-brain && bash start.sh

# 3. Firmware: edit the placeholders in Setup below, then build with PlatformIO
pio run -d teensy-robot
pio run -d esp32-robot-controller
```

I have not tested these steps on a clean machine. Replace the placeholders in the Setup section before anything will connect.

### Code Structure

```
CemaniHomesteadRobot/
├── robot-brain/               # Autonomous movement + text control + Claude AI
├── teensy-robot/              # Motor control, Modbus, sensors, safety
├── esp32-robot-controller/    # WiFi/BT bridge, Xbox controller
├── vps-server/                # Web UI, WebSocket hub, command routing
├── jetson-object-detection/   # YOLOv8 TensorRT + autonomous navigation
├── jetson-lidar/              # RPLidar A1 streaming
├── mac-visualizer/            # Depth Anything V2, 3D mapping pipeline
├── mac-camera-relay/          # PTZ camera control relay
└── docs/                      # Diagrams, screenshots
```

### Setup: configure these before running

This repo was scrubbed of secrets before being made public. If you clone it and try to run it as-is, you'll see placeholder values where real network addresses and credentials used to be. **You need to replace them with your own before anything actually connects to anything.**

### Placeholders in the repo

| Placeholder | What it is | Where to find |
|---|---|---|
| `YOUR_VPS_IP` | Public IP / hostname of the VPS running `vps-server/` (Node.js + pm2) | Every `.py` / `.js` / `.md` / `.sh` with a `ws://` or `http://` URL |
| `YOUR_VPS_IP` (robot brain) | Brain's WebSocket URL, and where `start.sh` fetches `ANTHROPIC_API_KEY` over SSH | `robot-brain/brain.py` and `robot-brain/start.sh`; or export `ANTHROPIC_API_KEY` yourself |
| `YOUR_JETSON_IP` | LAN IP of your Jetson Orin Nano running `jetson-lidar/` and `jetson-object-detection/` | `launch_map1.sh` and a couple of Python files |
| `YOUR_CAMERA_PASSWORD` | RTSP password for your ONVIF PTZ cameras | `mac-visualizer/hybrid_3d_mapper.py`, `jetson-object-detection/*.py`, `mac-camera-relay/README.md` |
| `config.example.json` files | Per-service config (camera IPs, VPS auth, etc.) | Copy each `config.example.json` to `config.json` and fill in. `config.json` is gitignored so your real values never get committed. |

### The launcher script

`launch_map1.sh` now reads `VPS_HOST` and `JETSON_HOST` from environment variables. Set them before running:

```bash
export VPS_HOST="root@1.2.3.4"
export JETSON_HOST="jetson@192.168.1.31"
bash launch_map1.sh
```

And set up SSH key authentication for both hosts — the original script shipped with `sshpass -p 'jetson'` (NVIDIA's default Jetson password), which is exactly the kind of pattern that should never be in a public repo. Generate SSH keys and `ssh-copy-id` them to both hosts before running anything.

### 🔒 What's *not* in this repo (on purpose)

The `.gitignore` already excludes real secret files — you'll see `*.example` stubs for each of these but never the real thing:

- `**/credentials.h` (ESP32 WiFi credentials)
- `mac-camera-relay/config.json`, `jetson-camera-relay/config.json`, `jetson-lidar/config.json`, `jetson-object-detection/config.json` (camera passwords)
- `vps-server/auth.json` (VPS login)
- `.env`, `.env.*`
- `*.pem`, `*.key`, `id_rsa*` (SSH keys)
- `private/`, `secrets/`

If you add new secrets while working on your fork, put them in a file that matches one of those patterns — or add a new line to `.gitignore` — so they stay out of git.

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s06-rule.svg" width="100%" alt="">


<a id="roadmap"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s07-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s07-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s07-banner.svg" width="100%" alt="07. Roadmap and license. What works now and what is next"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/eb68ce9200211dcd908bcf12a16a0e1b33bbe7a3/assets/readme/s07-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/eb68ce9200211dcd908bcf12a16a0e1b33bbe7a3/assets/readme/s07-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/eb68ce9200211dcd908bcf12a16a0e1b33bbe7a3/assets/readme/s07-r1.svg" width="100%" alt="Rebuild in progress. Longer 2020 frame and 4-wheel steering to stop the shudder in turns. Next. IMU upgrade, RealSense D455, auto-docking. License. Hardware CERN-OHL-S-2.0, software GPL-3.0-or-later, docs and media CC-BY-SA-4.0."></picture>

### Working Now
- [x] Skid-steer drive with Xbox controller + web joystick
- [x] Dual PTZ camera streaming with depth overlay
- [x] 601-class AI object detection (YOLOv8 + TensorRT)
- [x] 360° LIDAR with 3D point cloud visualization
- [x] Hybrid 3D mapping (LIDAR + monocular depth fusion)
- [x] Encoder-based dead reckoning odometry
- [x] Autonomous mapping with obstacle avoidance
- [x] Robot Brain with text message control (needs your own iMessage bridge, see above)
- [x] Claude AI natural language command parsing (fallback for unrecognized text)
- [x] Distance-based movement (forward X feet)
- [x] Server relay for brain commands from the web UI
- [x] Indoor SLAM occupancy grid mapping
- [x] Semantic map (named zones, object tracking)
- [x] A* path planning with frontier exploration ([`server-navigation.js`](vps-server/server-navigation.js))
- [x] Loop closure via LIDAR fingerprints ([`server-scan-matcher.js`](vps-server/server-scan-matcher.js))

### 4-wheel steering v3 (Nov 2026)
Cemani is getting 4-wheel steering to stop the shudder skid steer causes in turns. The front axle is built first to test every part, then an identical rear axle. Each front corner turns on a ¾ in flange bearing (UCF204-12) bolted under two 2020 rails. A ¾ x 2 in clevis pin is the kingpin, a clamp collar locks it to a ¼ in aluminum steering plate, and the existing black shock plate hangs under that plate on 15 mm standoffs, so the whole corner (shock, arms, hub motor) swivels together. A 5/16 tie rod with heim joints links the two plates, and one Glideforce 4 in linear actuator, mounted on a short 2020 piece under the left side rail, pushes the right plate. The Teensy 4.1 reads the actuator's built-in pot and holds the angle, about 30° each way.

- Parts and order status: [steering-v3/PARTS-ORDERED.md](steering-v3/PARTS-ORDERED.md), parts list: [PARTS-FRONT.md](steering-v3/PARTS-FRONT.md), fit check: [FIT_CHECK.md](steering-v3/FIT_CHECK.md), forces and physics: [PHYSICS.md](steering-v3/PHYSICS.md)
- **[Live 3D corner view](https://nicedreamzapp.github.io/CemaniHomesteadRobot/steering-v3-view/corner-cart.html)** (works on phone: tap Play, drag to spin, Cut in half to see inside), buy list: [buy-list.html](steering-v3-view/buy-list.html)
- Steering plate DXFs: [steering-v3-view/plates/](steering-v3-view/plates/), cardboard test template: [steering-v3-view/template/](steering-v3-view/template/)
- Whole robot model with the new steering: [frame v3](docs/rebuild-2026/frame-v3/README.md)

### Building Next
- [ ] **Rebuild in progress:** 2020 frame v3 is built; the front axle steering parts are ordered (see above). The whole robot as planned now: [3D page](https://hq.nicedreamzwholesale.com/v/cemani-outer-shell-00231bd0b3b7/index.html). Current frame: [frame v3](docs/rebuild-2026/frame-v3/README.md), plan, measurements and history: [docs/rebuild-2026](docs/rebuild-2026/README.md)
- [ ] IMU upgrade (BNO085 - accelerometer + gyroscope)
- [ ] Intel RealSense D455 depth camera
- [ ] Auto-docking charging station
- [ ] Predator detection alerts (text when bear/coyote seen)
- [ ] Patrol route scheduling (time-based rounds)

### Future Vision
- [ ] Robotic arms: two reBot B601-DM, the front arm plants seeds and the back arm (on a lift mast) harvests them, see [arm-rebot](arm-rebot/); later jobs: scoop poop, pour chicken feed, grab objects
- [ ] Dog walking with leash tension control
- [ ] Chicken coop automation (feeding, door open/close)
- [ ] Voice commands via phone
- [ ] Multi-robot coordination
- [ ] Train engine body shell for giving kids rides

### License

Multi-licensed, all copyleft: hardware under CERN-OHL-S-2.0, software under GPL-3.0-or-later, docs and media under CC-BY-SA-4.0. Vendor manuals stay with their manufacturers. See [LICENSE](LICENSE). No warranty: this is a heavy machine that moves under its own power.

<img src="https://raw.githubusercontent.com/nicedreamzapp/CemaniHomesteadRobot/d1931918f90738727f2ef075b3a2d3867dce688f/assets/readme/s07-rule.svg" width="100%" alt="">


<div align="center">

**Built on a homestead in Humboldt County, California**

*Started with a chicken predator problem. Now it's an autonomous AI homestead assistant you can text from your phone.*

[GitHub](https://github.com/nicedreamzapp) | [Reddit](https://www.reddit.com/r/robotics/comments/1ov3k5v/)

</div>

---

**More from me:** [Claude Code Local](https://github.com/nicedreamzapp/claude-code-local), Claude Code on your own computer when your usage runs out · [MLX models on Hugging Face](https://huggingface.co/divinetribe) · [all my projects](https://github.com/nicedreamzapp)

<!-- ND-MORE:START -->

---

### More from Nice Dreamz LLC

This project is one of many open source tools, apps and hardware builds from Nice Dreamz LLC.

**[See every project and app →](https://nicedreamzwholesale.com/software/)** · [This project's page](https://nicedreamzwholesale.com/software/cemanihomesteadrobot/) · [Local AI models](https://nicedreamzwholesale.com/software/local-ai-models/) · [Work with me](https://nicedreamzwholesale.com/software/work-with-me/) · [claude-code-local](https://github.com/nicedreamzapp/claude-code-local)

<!-- ND-MORE:END -->
