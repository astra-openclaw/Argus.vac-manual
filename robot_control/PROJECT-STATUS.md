# Argus progress

## 24 December 2026 · Argus-Direct manual controller

[Connection guide, boot recovery and field results](progress/2026-12-24-argus-direct.md)

The Pi hosts the controller on Argus-Direct and sends manual commands to the Mega over USB. The latest handoff reports the camera and controller back online. Physical stopping and automatic obstacle protection remain unverified.

## 20 December 2026 · V3.2 movement validation pending

[V3.2 handoff](navigation-v31/HANDOFF-V32.md) · [20 December field record](progress/2026-12-20-v32.md) · [Technical study](https://github.com/minesoil/Argus_Vac_Main_Code/blob/work/v31-shadow/robot_control/argus_avoidance/V32-LIDAR.md)

| Area | Evidence | Remaining question |
| --- | --- | --- |
| Reproducibility | Windows and Pi agreed in memory on move03, 287/300 experimental matches, 113 mm forward for about 150 mm | Does the shortfall recur on independently measured continuous travel? |
| Independent recordings | move04 lost on incomplete input after 1 accepted sweep. move05 lost registration after 66. | Can the system tolerate realistic sensing conditions while preserving clearance checks? |
| Endpoint analysis | Separate offline fit around 186 mm and 3° after an approximate 200 mm lifted placement | How sensitive is it to initialization and measured heading? |
| Communications | 50 stopped reads passed after an earlier HTTP 503 and ESP32 timeout | The cause of the restart sequence and long-term stability remain open. |
| Physical testing | No V3.2 installation or powered run. Roam remains on older software. | Control integration, fresh guards, clearance, stopping and separate authorization remain outstanding. |

Keep drive power off. The next review can use saved data. See the handoff before attempting a new trial.

## 19 December 2026 · V3.1 stationary floor test

[Setup and findings](navigation-v31/FLOOR-CHECK.md). The Pi can evaluate live scans with motor output disabled. The first floor check returned BLOCKED. The active controller is unchanged.

## 19 December 2026 · V3.1 offline experiment

[V3.1 findings and replays](navigation-v31/RESULTS.md). Peak position error in the nominal pocket fell below 1 cm. Standard traversal fell to 22.03%, and three combined-stress galley runs stopped early. Keep the robot unchanged.

## 19 December 2026 · V3 alpha

[V3 simulation results and videos](navigation-v3/RESULTS.md) compare mapping and coverage guidance with V2.2. Average five-minute traversal improved, but one galley run ended early, the one-hour result fell and the outer wall band remained untouched. The separate robot software is unchanged. Physical validation remains open.

## 19 December 2026 · Navigation V2 offline verification

The [verification report](progress/2026-12-19-navigation-v2.md) records the fix for a false hold during a delayed 180° turn, the test results and remaining limitations. The [V1 plan](V1-BUILD-PLAN.md) still requires physical obstacle-stop validation. No Pi deployment or firmware change.

## 18 December 2026 · Classroom LiDAR session

[Stationary observations](progress/2026-12-18-classroom.md) showed a range change when a box was introduced. The [V2 prototype](navigation-v2/README.md) explores alternate routes in simulation. The [six replays](navigation-v2/RESULTS.md) show the original simulation runs.

## 17 December 2026 · Clearance and budget revision

Justin reports existing San Ace 40 fan, front clearance about 20 mm and rear nearly touching the floor. Correct chassis rubbing/pitch before final suction CAD. V1 shopping target NT$779 including conditional Wi-Fi, excluding cliff sensors and roller. Reuse fan first; actual fit, pickup and electrical compatibility are not yet verified. [Current printable design and cart](V1-PRINTABLE-VACUUM.md).

## 17 December 2026 · Revised V1 scope

Justin prioritizes simple reactive room coverage over exact corner maneuvers, with existing clearance/stop safeguards intact. Use the school printer for a modular suction-only hard-floor system: removable bin, filter cassette, duct/nozzle, blower adapter and adjustable mounts. [Design and reduced shopping list](V1-PRINTABLE-VACUUM.md); [updated master checklist](V1-BUILD-PLAN.md). Main roller and advanced mapping are deferred. No final CAD, purchased components, implementation or fit validation today.

## 17 December 2026 · Planning checkpoint

[**V1 build plan and bill of materials**](V1-BUILD-PLAN.md). Target: supervised autonomous hard-floor cleaning by December 31. Priorities are measured navigation/obstacle stopping and a working suction/bin/brush assembly. Wi-Fi adapter candidate: Cudy WU650 v1.0, pending revision and Pi kernel checks. Pi-hosted control is planned; ESP32 retained until verified. Internet login and remote monitoring are post-V1. No purchases, physical tests, firmware changes or deployments confirmed today.

## 16 December 2026 · Powered trials

The Orange Pi ran the updated navigation package. Both trials stopped before the pivot. The first lost the short box face. The second tracked a wider board but could not confirm enough mapped clearance to turn. Both recorded complete sweeps throughout.

[Read the trial results and room coverage proposal](progress/2026-12-16-navigation.md). The ESP32 and Mega updates remain deferred. The next measurement is how far the robot travels sideways compared with its LiDAR pose estimate.

## 16 December 2026 · Earlier replay

The [corner demo](argus_avoidance/CORNER-DEMO.md) now counts commanded motion when checking for stalls. Run 121 stopped while scan interruptions held the wheels at zero. The revised controller passed replay and reached Approach in stationary preview. A powered square turn remains unverified. See the [run record](progress/2026-12-14-indoor.md) and [current source](https://github.com/minesoil/Argus_Vac_Main_Code).

## 14 December 2026

The [indoor exploration prototype](progress/2026-12-14-indoor.md) ran on
the Pi in preview. It built a local map from 61 real sweeps while stationary.
The rotation clearance check blocked motion. All 164 tests passed locally and
on the Pi. The running bridge still selects the earlier wall trial.

The dashboard, archive and firmware have been restored alongside the newer
navigation files. The Pi bridge provided live C1 scans with both drive outputs
zero. The [navigation record](LIDAR-ROAMING.md) describes the controller changes
and why a side return can block forward travel. The local Mega sketch rejects
malformed velocity frames. Both board builds and all 157 controller tests
passed. The firmware on the physical boards was left unchanged.

## 10 November 2026

The camera-assisted manual prototype is installed on the Pi and ESP32.
Latest robot evidence is from November9; today's work is documentation while
Justin is at school, without connecting to Argus.

## Latest assisted-manual checkpoint

103 Python tests passed locally and on the actual Pi; updated actual-sketch
C++ and browser checks passed. The final ESP32 application upload passed
esptool data-hash verification. Justin confirmed new phone controls and that
a blocked/unavailable scene refuses assisted drive with STOPPED/warning,
motor power OFF. Paper covering the watched region produced a clear preview.

The held-joystick sock/shoe-entry test was requested but no result received.
Real object-triggered stopping, camera-loss stopping on hardware and loaded
braking remain unverified. No stopping distance has been measured. See
[ASSISTED-MANUAL.md](ASSISTED-MANUAL.md).

The detector compares calibrated floor appearance. Tape, seams and shadows
can warn; similar-looking objects can be missed. It is not an object classifier
or distance sensor. Assisted mode is forward-only, capped at 35%, and latches
a stop on hazard or lost guard health. Clear reports never resume motion.
Unassisted manual and tape following have no camera obstacle stop.

The last explicit motor-OFF confirmation is dated November9. ESP32 USB was
temporarily connected to the Pi for this update; returning it to bank power
afterward is unconfirmed. Earlier bank-powered GPIO operation passed.
These are dated observations, not today's live power/connection state.

## Physical results preserved

Pi and power bank are mounted. Current GPIO UART: Pi physical8 TX→ESP25 RX,
physical10 RX←ESP26 TX, physical6 GND. Phone uses the ESP32 hotspot; ESP32
relays percentage commands to the Mega. The recovered Mega baseline is in
the handbook, but its exact installed firmware identity remains unknown.

Both raised wheels moved forward and stopped; left-only matched the left
wheel. Phone Start/Stop and phone-lock stop passed. A two-second tethered 25%
floor trial followed tape and stopped. Joined 45° turns improved but still
stopped early on excess dark coverage. Tape tuning ended to prioritize manual
warning/stop. No completed corner or untethered floor trial is verified;
Justin confirmed Ethernet remained connected in reported floor tests. See
[CORNER-CHECK.md](argus_avoidance/reports/CORNER-CHECK.md).

The camera assembly supports the caster and cannot tilt independently.
Reported ~12cm remaining tape is not a measured camera blind distance.
RPLIDAR C1 is unavailable after a reported failure; adapter ordered, failed
component unconfirmed. ROS2 Humble's LiDAR preview is separate from the
Python/GPIO camera route. No ROS motor integration is commissioned.

## Reproduction and learning records

The [handbook](https://github.com/minesoil/Argus.vac-manual/tree/main/handbook)
contains recovered Pi commands, an ordered reconstruction recipe, reviewed
code snapshots, Mega provenance, hashes and beginner Linux/ROS explanations.
Initial OS/ROS setup was already present; its full history is unavailable.
Historical reports retain their dates.

Next robot task: motors-OFF object/held-joystick stop, then rearm/dropout,
raised-wheel and supervised floor checks. No hardware work occurred during
the November10 documentation session.

## GitHub records

Use minesoil/Argus.vac-manual for reviewed source and dated build records.
Commit meaningful changes; no background upload service exists. Exclude real
configuration/passwords, private calibration, credential-bearing firmware
and caches. Public historical chats/images are sanitized archive copies.
Keep planned, tested, installed and physically verified states distinct.
