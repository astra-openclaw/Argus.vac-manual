# Argus V3 alpha · Simulation results

19 December 2026 · [Project status](../PROJECT-STATUS.md) · [Earlier V2 gallery](../navigation-v2/RESULTS.md) · [Code PR #8](https://github.com/minesoil/Argus_Vac_Main_Code/pull/8) · [Data and VS Code instructions](https://github.com/minesoil/Argus_Vac_Main_Code/blob/db3f79b9181b1e0221f4ed5e48f7567377339912/robot_control/argus_avoidance/results/2026-12-19-v3/README.md)

**Keep V3 in simulation.** It found more floor in most five-minute trials, but it still missed the edges and sometimes lost track of its position. The robot software has not changed.

## Watch the runs

| Replay | What to look for |
| --- | --- |
| [Three five-minute comparisons](replays/comparison.mp4) | At 20× speed, watch Alcove A, the early V2.2 stop in Galley A and the V3 regression in Galley B. |
| [Six runs in three new layouts](replays/new-rooms.mp4) | At 20× speed, compare slip and lag together with normal conditions in an elbow, a U-shaped pocket and a divided room. |
| [One continuous hour](replays/hour.mp4) | At 90× speed, V3 starts ahead in Alcove A and falls behind by minute 30. |

Blue shows V2.2 and green shows V3. The first two panels show simulated motion and a 16 cm strip across the axle. The right panel reconstructs V3’s local map. Gold shows a suggested route. The fit percentage measures how many scan endpoints agree with mapped surfaces. A high fit can hide a position error.

The replay clock runs faster than the simulation. **TIMEOUT** means the test reached its time budget and stopped, including any braking time. **INCOMPLETE** means progress or recovery limits ended the run early. Neither means the room was clean.

## What changed

V3 combines estimated wheel travel with LiDAR scans to build a local map. It marks observed space separately from the floor it thinks it crossed. At a stop it can choose an edge, an alternating lane around obstacles or a route toward a missed patch. If the last minute added less than a metre of fresh strip, it prioritizes missed patches. This happened in 26 of the 48 standard runs.

The routes guide turn choices. V3 cannot yet track a precise wall offset or follow every lane. Live simulated clearance checks still veto motion. It keeps the pivot allowance, remembers recent turn attempts and stops after repeated failures. No reverse escape was added.

## What improved and what regressed

| Test | V2.2 | V3 alpha |
| --- | ---: | ---: |
| Mean reference traversal, 48 five-minute trials | 22.44% | 24.08% |
| Reached the five-minute timer | 45/48 | 47/48 |
| Mean traversal, 44 pairs where both reached the timer | 23.35% | 24.33% |
| Mean repeat entries, 48 trials | 44.35% | 44.96% |
| Six trials in three additional layouts | 31.65% | 30.84% |
| Alcove A, minute 5 of the continuous run | 25.35% | 32.52% |
| Alcove A, minute 60 | 55.90% | 54.04% |

V3 improved in 33 of 48 matched runs. In Galley B with seed 73 and delayed motion, it turned around, made little progress and exhausted recovery after 183.4 seconds. The simulator recorded no sampled body contact in the standard trials. The corner problem remains open.

## Do side brushes close the gap?

We replayed the same paths with three ideal strip widths. The reference area stays fixed so the comparison uses the same denominator. It approximates which cells a 16 cm strip could reach. The all-floor column also counts open floor close to walls and furniture.

| V3 ideal width | Mean reference traversal, 48 runs | Mean of all open floor | One-hour reference | One-hour all open floor |
| --- | ---: | ---: | ---: | ---: |
| 16 cm | 24.08% | 17.28% | 54.04% | 39.64% |
| 38 cm | 44.03% | 31.54% | 78.91% | 57.88% |
| 44 cm | 49.05% | 35.14% | 85.91% | 63.02% |

Even at 44 cm, the simulated brush reached **0% of the outer 15 cm wall band** in the 48 standard runs. Width alone did not close the gap. The brush dimensions are assumptions. Physical reach and debris pickup still need measurement.

## Next offline test

In the nominal U-shaped pocket, V3’s position estimate was off by up to 92 cm even with a 100% scan fit. Aligning scans against a drifting map can make an unvisited patch look covered. Check whether multiple positions fit the same scan equally well, then repeat the pocket and delayed Galley B trials with independent position scoring. Keep the existing clearance limits.

The code branch includes a VS Code simulation profile. The 389 Python tests, browser checks and firmware host checks passed on the development computer. No powered test, deployment or release is part of this update.
