# Argus Vac Manual

## 24 December 2026 · Home handoff

**[Start here: Justin and the next AI](robot_control/navigation-v31/HANDOFF-HOME-2026-12-24.md)** · [Motion evidence and simulation videos](robot_control/progress/2026-12-24-motion.md)

[Connection guide, boot recovery and field results](robot_control/progress/2026-12-24-argus-direct.md)

The Pi hosts the controller on Argus-Direct and sends manual commands to the Mega over USB. The camera worked at the last check. The manual service was left inactive after the supervised zero-output test. Keep motor power disconnected. Powered autonomy and braking on the floor are unverified.

## Earlier V3.2 field work · 20 December 2026

[Start with the student and teacher handoff](robot_control/navigation-v31/HANDOFF-V32.md) · [Measurements and method](robot_control/progress/2026-12-20-v32.md) · [Floor checks](robot_control/navigation-v31/FLOOR-CHECK.md)

The V3.2 question was how reliably LiDAR measures movement. The two latest recordings completed but tracking failed in both. The independent endpoint analysis covers a lifted placement only. Keep drive power off. The older phone controller belonged to that trial.

[Project dashboard](https://minesoil.github.io/Argus.vac-manual/) · [Robot source and tests](https://github.com/minesoil/Argus_Vac_Main_Code) · [Current status](robot_control/PROJECT-STATUS.md)

Argus Vac is a vacuum robot with an Orange Pi, an Arduino Mega, a camera and a LiDAR sensor. This manual collects the build instructions, wiring diagrams, design decisions and test records.

## Where to start

| I want to… | Open |
| --- | --- |
| Compare V3.1 with V3 | [Position error, coverage and three videos](robot_control/navigation-v31/RESULTS.md) |
| Watch the V3 simulation comparisons | [Three replays and results](robot_control/navigation-v3/RESULTS.md) |
| Review proposed autonomous navigation | [Navigation V2 RFC — not deployed](robot_control/navigation-v2/README.md) |
| Understand how the boards work together | [System overview](handbook/01_HOW_IT_WORKS.md) and [Pi–ESP32 wiring](robot_control/argus_avoidance/PI-ESP32-WIRING.md) |
| Set up the Orange Pi | [Beginner guide](robot_control/argus_avoidance/START-HERE.md) and [Linux and VS Code](handbook/02_LINUX_AND_VSCODE.md) |
| Understand the phone controls | [ESP32 guide](robot_control/firmware/esp32_wifi_controlcam_auto/README.md) and [Phone Start design](robot_control/argus_avoidance/PHONE-START-DESIGN.md) |
| Review navigation | [LiDAR trials](robot_control/LIDAR-ROAMING.md) and [corner demo](robot_control/argus_avoidance/CORNER-DEMO.md) |
| Check what has been tested | [Project status](robot_control/PROJECT-STATUS.md), [run logs](robot_control/progress/) and [verification reports](robot_control/argus_avoidance/reports/) |
| Rebuild an earlier version | [November handbook](handbook/README.md) and [firmware provenance](handbook/evidence/FIRMWARE_PROVENANCE.md) |
| Find a specific document | [Document index](DOCUMENTS.md) and [historical archive](archive/README.md) |

## December 19, 2026 — Navigation V2 verification

The [offline verification report](robot_control/progress/2026-12-19-navigation-v2.md) covers the half-turn fix, regression tests and matched simulations. The deployed controller is unchanged.

## December 18, 2026 — school session

[Classroom notes](robot_control/progress/2026-12-18-classroom.md) explain what the stationary box test showed. The [original results and replay gallery](robot_control/navigation-v2/RESULTS.md) show how six simulated scenarios informed the design.

## December 17, 2026 — prototype plan

[**V1 build plan and bill of materials**](robot_control/V1-BUILD-PLAN.md) tracks remaining hardware, navigation, obstacle detection, suction and the planned Pi-hosted interface. See also the [modular printable vacuum and budget](robot_control/V1-PRINTABLE-VACUUM.md). Simple reactive room coverage replaces precise corner execution as the V1 navigation priority. Target: December 31. The existing ESP32 control path remains in use; no hardware or software deployment occurred on December 17.

## December 16, 2026

Both powered trials stopped before the right turn. The [field report](robot_control/progress/2026-12-16-navigation.md) explains why the short box disappeared from the wall fit and why the wider board led to a clearance stop. It also outlines a simpler approach to room coverage. Only the Orange Pi software was updated.

## Repository guide

Use [Argus_Vac_Main_Code](https://github.com/minesoil/Argus_Vac_Main_Code/tree/main/robot_control) for current firmware, navigation, configuration and tests. Run commands in the guides from that checkout. The Pi has its own deployed copy.

This repository also hosts the [dashboard](dashboard/README.md). The handbook preserves its dated teaching snapshot and the archive preserves earlier designs. Check the dates before using older wiring diagrams, particularly those for A4988 drivers. The current build uses TB6600 drivers.
