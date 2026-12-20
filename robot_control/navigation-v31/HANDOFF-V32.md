# Argus Vac V3.2 | Handoff for the next session

**Prepared 20 December 2026 for the student and teacher’s AI. Resume on 21 December or later.** This page stands alone. A new assistant should assume it has no prior chat, local files or robot access until verified.

## Start here

The team is trying to establish whether LiDAR can measure movement reliably enough for a later supervised floor test. **Keep drive power off.** The most recent two physical recordings both finished collecting data but lost tracking. No powered V3.2 trial, installation, release or merge occurred. The phone’s Roam button still starts an older navigation routine. Leave physical Start to the operator.

**First task for the next session** — use existing evidence before asking for another physical run. Review the failure branches in `travel32.track` for move04 and move05. With authorized local access, check whether the saved move05 endpoint estimate is sensitive to its starting guess. Without those files, work from the table and the test design below. Do not request uploads of room scans.

**Open question** — was the 37 mm shortfall on move03 a one-off? We still cannot tell. Of these three recordings, only move03 returned an endpoint from the experimental continuous tracker. The other trials differ in missing data, motion and measurement method. A correction factor derived from any of these numbers would be premature.

## What actually ran

| Layer | Latest evidence | Limit |
| --- | --- | --- |
| Physical platform | Orange Pi, RPLIDAR C1, ESP32 phone interface, Mega motor control, TB6600 drivers and forward-facing camera | Camera mounting does not establish calibration or guard availability. Older A4988 notes are historical. |
| Installed bridge | The Pi returns the nearest valid distance in each of 72 sectors spaced 5° apart. These are the readings used here. | Roughly 500 raw returns per turn in earlier studies does not imply uniform 0.72° coverage. Dense navigation is unintegrated. Keep a single serial reader. |
| Pi study copy | A separate travel recorder used the stopped controller and saved 300 sweeps per run, roughly 60 seconds at 5 Hz. | Data capture can complete even if replay returns LOST. The study cannot drive. Verify the installed version before assuming any flag exists. |
| Offline code | Rolling keyframes, forward/reverse comparisons, deterministic handling of nearly equal segment matches, interrupted-capture handling and optional gap/fit studies | Updated modules were compared in memory. The isolated Pi folder and the active controller are separate from the repository. |
| Readiness | The earlier V3.1 stationary check reported BLOCKED. Older Stop experience and offline tests are historical evidence. | No confirmation of present power, loaded stopping distance, pivot clearance, reliable live localization or V3.2 controller integration. |

## Three recordings to keep distinct

All distances below are approximate unless quoted as numerical algorithm output. The motion references came from the operator. Sweep numbers start at one and sector indexes at zero.

| Trial | What changed | Recorded result | What it means |
| --- | --- | --- | --- |
| move03 | Manual roll of about 150 mm. Front range fell from 104.5 to 89.5 cm. One missing reading, sector 67 at sweep 48. | Strict accepted 47/300. Latest offline study accepted 287/300, +113.00 mm forward, +23.04 mm left, −0.87°. | Nominal shortfall 37 mm. This recording informed tuning. A front range alone cannot recover pose. |
| move04 | About 150 mm manual travel. All 57 nulls were in sector 67, beginning at sweep 2. | Strict LOST with `incomplete`, 1/300 accepted, no endpoint. | The first unusable input preceded the planned movement. A change to convergence alone cannot resolve that rejection. |
| move05 | Shades closed. Lift and placement in two stages, about 150 mm then 50 mm. Two nulls in sector 67 at sweeps 86 and 90. | Strict LOST with `registration`, 66/300 accepted, zero keyframe changes and no endpoint. | A separate comparison of stationary endpoints suggested about 186 mm forward and about 3° rotation. It cannot establish the path during the lift. |

**Which move03 figures to use.** The earlier experimental result was 293/300 and 110.85 mm forward. After the shared-endpoint tie change, Windows and Pi produced the same reported 287/300 result above. On the stationary tail (sweeps 65–300), both accepted 227/236 with −2.26 mm forward, −1.50 mm left and +0.09° change. Agreement across machines establishes reproducibility for these inputs only. The earlier handoff reported 461 Python tests passing. That suite was not rerun for this documentation update.

**What move05 tells us.** The middle of the five front range decreases was 17.73 cm. Four of five rear ranges shortened too. Readings settled around 20 seconds and stayed stable through the end. Changes in angle, occlusion or the surfaces seen by each sector could contribute. The data cannot identify a person or a particular reflector.

The separate endpoint calculation compared all 72 sector medians in two different pairs of stationary windows. Its local search started near the intended displacement. It gave roughly 18.5–18.75 cm along the forward scan axis and 2.4–3.3° rotation across the tested settings. These ranges describe sensitivity to the settings. They are not confidence limits. It did not estimate a calibrated chassis trajectory. The calculation was exploratory and is not a shipped replay command. See the [dated field record](../progress/2026-12-20-v32.md) for the numerical inputs and method.

## Two independent reliability questions

### Why does sector 67 go missing?

The operator noticed a window roughly 10–20° to the front right. The count fell from 57 to 2 with shades closed on the later trial. Movement method, pose and scene also varied. The saved move05 front angle is 7.5° and sector 67 is centered at 337.5°, a shortest separation of 30°. Check the installed angle convention and actual line of sight before associating it with the window.

If needed, compare equal-length stationary captures at the same marked pose, changing only the shades. Repeat the first condition at the end. Keep the observer in the same place outside the scan path. Compare null counts by sector, longest run of misses and adjacent ranges. If the effect repeats, investigate the sightline. If it does not, leave the cause open. Do not fill unknown clearance with a previous range.

### Why did the phone disconnect?

A separate earlier trial returned HTTP 503 with `ESP32 serial state reply timed out (0 bytes received)`. The phone disconnected and the bridge restart count reached 44. Communication recovered. The operator later reported 50 successful stopped-state checks over roughly ten seconds. This is a short sample. Neither a root cause nor long-term stability has been established.

Before another live check, get fresh confirmation of motor power physically off, stopped wheels, Roam stopped, no pending Start and communication available. Preserve the distinction between zero commands and physical disconnection of drive power. If communication fails, keep the robot stopped and record the time, error, read count and whether the phone also disconnected. Keep diagnostics local.

## Suggested order for the next session

1. **Review offline first.** Check the strict failure reason and last accepted sweep separately from capture completeness. Try multiple starting translations and headings for endpoint fitting and report distinct solutions. Compare stationary windows. If the result depends strongly on initialization, report ambiguity. Do not force an estimate after a lost track.
2. **Separate the physical questions.** A lift can test endpoint alignment. It cannot validate tracking during continuous travel. The operator is concerned about turning unpowered motors by hand. Do not force the wheels or assume the driver wiring permits back-driving. Agree on a supervised measurement method with the teacher before any further physical displacement.
3. **Collect independent evidence only if needed.** Mark two chassis reference points to measure translation and yaw independently of LiDAR. Record actual start and finish, measurement uncertainty, placement method, observer location and shades. Repeat a matched distance before changing distance or heading. Keep the algorithm fixed across the comparison. Count failed trials as failures and report signed error only when a valid endpoint exists.
4. **Review before changing live behavior.** Address repeatable failures with offline regression tests. Keep the live stop, stale-data, ownership, clearance and unknown-sector checks intact. A gap study is restricted to one eligible missing ray per recording. Both later recordings exceed that budget. No study flag authorizes driving.
5. **Keep powered work separate.** Verify communication reliability, controller integration and fallback behavior, fresh localization, clearance and pivot reserves, required camera guard and calibration, and a supervised stopping-test plan. Actual stopping under load remains unmeasured. A wheels-off-ground test was discussed only. It would require separate authorization and would not demonstrate floor braking. No automatic movement or untethered test is authorized here.

## Where to work

- [Code draft PR #10](https://github.com/minesoil/Argus_Vac_Main_Code/pull/10) on `work/v31-shadow`. The implementation baseline entering this documentation update was `5fea4cd`.
- [Manual draft PR #6](https://github.com/minesoil/Argus.vac-manual/pull/6) on `docs/v31-shadow`. The previous documentation head was `91e9201`. Use the PR branches for this work. The published main branch can differ.
- Under `workspace/development/`, use `Argus-Vac-Master-Code` for code and `Argus.vac-manual` for the manual. Read applicable AGENTS.md and the local `knowledge/PROJECT_MEMORY.md` and `knowledge/TOPICS.md` before making changes. The Pi has its own copy.
- Start in [V32-LIDAR.md](https://github.com/minesoil/Argus_Vac_Main_Code/blob/work/v31-shadow/robot_control/argus_avoidance/V32-LIDAR.md) and [FLOOR-CHECK.md](FLOOR-CHECK.md). The [V3.1 results](RESULTS.md) describe earlier simulation work.

| Under robot_control/argus_avoidance | Purpose |
| --- | --- |
| `argus_avoidance/v3/stationary_capture.py`, `shadow.py` | Stopped-state sampling, sweep format and input rejection |
| `argus_avoidance/v3/travel32.py`, `relative.py` | Recording, keyframes, matching, gap limits, tie handling and endpoint suppression |
| `argus_avoidance/v3/fusion.py`, `live32.py` | Short-window aggregation and read-only previews |
| `argus_avoidance/v3/mapping.py`, `planner.py`, `pilot.py` | Map, planning and control interfaces to review before future integration |
| `tests/test_travel32.py`, `tests/test_relative_ties.py` | Focused replay and deterministic matching regressions |

For an authorized local operator with a private copy of move03 and the current code, these are offline comparisons from the package root. Supply the actual private file path in place of `move03.json`. They do not contact the Pi.

```bash
python -B -m argus_avoidance.v3.travel32 move03.json
python -B -m argus_avoidance.v3.travel32 --study-gap --study-fit move03.json
```

The strict command can return exit code 2 on LOST. Keep the JSON result. Do not combine study flags with `--profile`. Private recordings, credentials, profiles and network details stay local. Share summaries only. Do not merge, release, deploy or contact hardware on the strength of this document.

## Working with the student

Keep replies concise and give one useful next test. The student runs terminal commands. Offer short copyable blocks only when needed and specify what output to return. Use a team review at checkpoints or before major changes when available. Report unavailable access honestly. Preserve historical records, unrelated files and draft status. Finish the next session by recording what was observed, what remains uncertain and whether anything was installed.
