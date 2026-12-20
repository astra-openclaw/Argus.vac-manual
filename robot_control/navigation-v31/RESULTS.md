# Argus V3.1 · Better position estimates, less floor covered

> **Follow-up on 20 December.** For physical LiDAR recordings and outstanding blockers see the [V3.2 handoff](HANDOFF-V32.md) and [field record](../progress/2026-12-20-v32.md). Keep the simulation results below separate from physical validation.

19 December 2026 · [Project status](../PROJECT-STATUS.md) · [Previous V3 results](../navigation-v3/RESULTS.md) · [Code PR #9](https://github.com/minesoil/Argus_Vac_Main_Code/pull/9) · [Data and VS Code instructions](https://github.com/minesoil/Argus_Vac_Main_Code/blob/f4ed2cf4840bd6535dce17147b9dcce72c989bd1/robot_control/argus_avoidance/results/2026-12-19-v31/README.md)

**Keep V3.1 in simulation.** The robot estimated its position much more accurately in these rooms. It still spent too much time retracing its path. Three runs ended early, and the simulated brushes still missed the outer wall band.

## Watch the comparisons

| Replay | What to watch |
| --- | --- |
| [Three standard trials at 20×](replays/comparison.mp4) | A small gain in Alcove B, the early stop in Galley A, then Galley B reaching the timer under lag. |
| [Six trials in three additional rooms at 20×](replays/new-rooms.mp4) | Compare the elbow, pocket and split room under combined stress and nominal conditions. Watch the position error in the nominal pocket. |
| [One continuous hour at 90×](replays/hour.mp4) | V3.1 leads V3 at minute 30, then adds only 1.37 percentage points in the second half. |

Blue shows V3 and green shows V3.1. Shading marks where the 16 cm strip passed. Peak error is the largest distance so far between estimated and simulated axle positions. The right panel shows the V3.1 map and its proposed route in gold. “Registered” means the scan passed the wall checks. It cannot guarantee that the position is correct.

**TIMEOUT** means the run reached its timer, including any braking. **INCOMPLETE** means a progress or retry limit ended it early. Neither outcome measures whether the room is clean.

## What the robot tried

V3.1 compares LiDAR returns against fixed perpendicular wall positions. It uses both wall directions to correct wheel estimates. If one direction disappears or two offsets fit about equally well, it withholds the update. This depends on straight, perpendicular walls and the simulated sensor model.

The planner keeps intermediate waypoints, favors strips near walls and looks for connected patches it can reach. A sharp bend can request a stop and a fresh assessment. The live simulated clearance and pivot checks still decide whether motion is allowed. V3.1 cannot hold a precise wall gap or steer continuously along a lane. No reverse maneuver was added.

## Results

| Measure | V2.2 | V3 | V3.1 |
| --- | ---: | ---: | ---: |
| Mean five-minute reference traversal | 22.44% | 24.08% | 22.03% |
| Timers reached | 45/48 | 47/48 | 45/48 |
| Repeat entries | 44.35% | 44.96% | 46.78% |
| Six additional trials | 31.65% | 30.84% | 29.84% |
| Peak position error in 48 trials | — | 38.95 cm | 3.56 cm |
| Peak heading error in 48 trials | — | 8.93° | 1.24° |
| One-hour traversal | 55.90% | 54.04% | 52.99% |
| One-hour peak position error | — | 51.57 cm | 1.55 cm |

In the nominal pocket, position error peaked at **0.94 cm**, down from 92.23 cm. Heading error peaked at 0.50°, down from 20.45°. Reference traversal barely changed, from 27.70% to 27.63%. In four further trials around pillars and staggered partitions, V3.1 averaged 22.69% against 24.02% for V3.

Galley B with seed 73 and lag ran to 300.4 seconds after V3 stopped at 183.4 seconds. Under combined slip and lag, Galley A stopped at 88.8 seconds with seed 41 and 71.2 seconds with seed 73. Galley B stopped at 219.0 seconds with seed 73. The simulations recorded no sampled chassis contact.

The tracker counted 69 arrivals and 409 abandoned routes over the 48 trials. An arrival requires the estimated axle to come within 8 cm of the destination. The next comparison should keep the new position estimator and restore V3’s heading choices to isolate what caused the loss.

## Would wider brushes help?

| Ideal strip | V3.1 five-minute reference | V3.1 one-hour reference | V3.1 one-hour all floor |
| --- | ---: | ---: | ---: |
| 16 cm | 22.03% | 52.99% | 38.87% |
| 38 cm | 40.10% | 77.97% | 57.19% |
| 44 cm | 44.77% | 84.63% | 62.08% |

All three widths replay exactly the same movements. The reference estimates what a 16 cm strip could reach. All floor includes open cells close to walls and furniture. Even at 44 cm, the standard runs covered **0% of the outer 15 cm wall band**. The chassis and clearance rules stayed fixed. Physical brush reach and debris pickup are unknown.

## Readiness

The offline VS Code workflow, 401 Python tests, browser checks and firmware host checks passed. Both reviewers worked read-only. The standard comparisons used saved V2.2 and V3 traces with matching initial conditions. The additional rooms and one-hour baselines were rerun. No release, installation or powered test took place.
