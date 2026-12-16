# Argus left wall and right corner trial

**Later on 16 December 2026** · [Two powered runs and the room coverage proposal](../progress/2026-12-16-navigation.md). Neither run completed the pivot.

On 16 December 2026 the Pi’s **LiDAR Roam** button was configured for one supervised left-wall pass and a right turn, with a 90-second limit. The repository template keeps drive disabled. Preserve the Pi’s own C1 and GPIO settings. See the [deployment log](../progress/2026-12-14-indoor.md#2026-12-16--corner-demo) for versions, tests and remaining issues.

## Setup

With drive power off, place Argus roughly parallel to a flat wall on its left. A hand-width beside the outer tire and about 1.2 m from the axle to the front wall are useful starting points. No exact 5 cm setup is needed. **45 mm is the tracking target**, not a guaranteed physical clearance.

Keep the right lane, the area beside the wheels and at least 55 cm behind the axle clear. Move feet and cables away. A planar laser can miss low obstacles and drops. Keep Stop within reach. Justin starts physical runs from the phone.

> **Keep the phone awake for the whole run.** The phone page is a dead-man switch. Locking the screen, switching apps, pulling down notifications or moving the page to the background presses Stop. If no heartbeat reaches the ESP32 for 1 second, it stops the robot by itself. Before a run, set auto-lock to at least 2 minutes and stay within good Wi-Fi range.

## Stationary check

From the package directory on the Pi, preview the installed profile without sending wheel commands. In a staged bundle, substitute `demo.json` for `.state/roam.json`.

```sh
python3 -B -m argus_avoidance.corner_run --profile .state/roam.json
```

The preview takes up to eight seconds. It logs proposed outputs, phase, estimated tire gap and front distance in a private time-stamped folder under `.state/corner`. A null gap means no reliable wall fit. Compare the estimated clearance with the physical measurement before considering a powered test. An estimate alone cannot establish a 4–5 cm tolerance. The [C1 specifications](https://bucket-download.slamtec.com/6801eb5f9d98927b8397ef40b64ce94049a32a49/SLAMTEC_rplidar_datasheet_C1_v1.0_en.pdf#page=9) list ±30 mm accuracy under test conditions.

## What to expect

- **Acquire and Straighten.** The controller checks five scans. It accepts up to 28 cm of estimated tire gap and up to 15° pointing away from the wall. Above about 5° away it can steer gently back for up to seven seconds, stop and recheck. Pointing into the wall by more than about 5° still fails. A detected front wall closer than 90 cm also prevents startup.
- **Follow and Approach.** The controller tracks the left wall. Detection of a perpendicular face within 1.22 m starts planning. Steering away waits for the calculated approach point and three clear exit predictions. The controller tracks the nearer box face to avoid switching to a farther wall.
- **Check exit and Pivot.** At about 66 cm from the front face, Argus stops and checks the mapped lane and live clearance. The square exit must pass. If only the diagonal approach is blocked, Argus can turn squarely instead. Four consistent clear checks precede the pivot. Rotation clearance remains mandatory.
- **Reacquire and Follow exit.** Argus must identify the same wall at the expected depth. A short box can end before there is enough surface to track. The trial ends after a steady pass or at the deadline.
- **Recover.** A close start or shrinking gap can trigger a slow correction. If blocked, a bounded reverse can occur at up to 8% for a budget of 18 cm of estimated displacement or six seconds excluding data holds, subject to rear clearance. The elapsed back-out limit is 18 seconds. These limits do not establish physical stopping distance. Keep the rear area clear throughout.

## Diagnosing a stop

These diagnostics describe the [updated runner](https://github.com/minesoil/Argus_Vac_Main_Code/blob/main/robot_control/argus_avoidance/argus_avoidance/indoor_run.py). Older Pi deployments may lack these fields and stop messages.

Open the latest powered run under `.state/corner/`. Check `end.txt` first, then inspect the final rows of `trace.jsonl` and `scans.jsonl`. Preview runs also create folders. Check the `preview` flag before interpreting wheel requests.

In `diagnostics.json`, compare `incomplete_sweeps` with `scans`. Each saved sweep with at least one missing return counts once. `incomplete_percent` is the percentage of saved sweeps affected, or `null` if none were recorded. `missing_bin_counts` lists how often each affected sector (0–71) was missing. One sweep can contribute to several sector counts. These statistics cover the full run, including runs that reach the time limit. Keep the raw captures local.

| Message | What to check |
|---|---|
| Start parallel / closer | Check the direction of the nose and the distance from the left tire. |
| Side clearance too small | Check both sides, including behind the axle, for feet, cables or objects. |
| Right exit blocked | Compare the phase, predicted exit and actual lane. A blocked square lane still stops the trial. |
| Waiting for full scan | The controller requests zero speed while armed. The corner controller also waits through two confirmation sweeps. Check repeated missing sectors, especially 22 and 23. Persistent loss still ends the trial. |
| Incomplete scans persisted while stopped | The scan stayed incomplete for 1.5 s or 16 sweeps. Look at `missing` in `trace.jsonl`: the same bins every time point to something on the chassis or a cable in the scan plane; changing bins point to the room (glass, black or shiny surfaces). |
| Need all 72 valid C1 bins | Several bins were missing at once. In the source before the December 16 review, two or more missing bins ended the run immediately; the fix pauses for up to six. |
| No fresh sweep | No new LiDAR revolution arrived for 0.3 s. Check the C1 cable and USB adapter, and the bridge journal for scanner errors. |
| ESP32 control connection failed / reply timed out | A drive command got no reply in time. Check `ack_ms` in `scans.jsonl` and the bridge journal for `health poll missed`. Check the ESP32 `boot_id`; a new value means it reset (see `reset_reason`). |
| Control session ended or another operator took over | The ESP32 ended the run: phone Stop, the phone locked or lost Wi-Fi, a joystick takeover, or the 350 ms drive lease expired. `max_loop_ms` in the ESP32 `/state` shows whether its loop stalled. |
| Start alignment timed out / Corner turn not converging | Check the phase in `trace.jsonl`. Pauses for missing scans no longer use up these budgets; a real stall still does. |
| No motion for … with incomplete LiDAR sweeps | More than 3 seconds passed without a nonzero wheel request and at least three sweeps were incomplete in that window. Check the phase and whether the controller armed. A deliberate recovery hold can also trigger this stop. The log describes requests, not measured wheel speed. |
| Time limit before the run started | A drive run reached its deadline without arming. The runner returns exit code 1. A stationary preview can still reach its time limit successfully. |
| No measured motion | The stall check now counts three seconds of commanded motion. Zero-speed pauses suspend the timer without resetting it. The 90-second trial deadline continues. |
| Time limit | Normal end. The corner trial is one supervised pass of at most 90 seconds, not continuous cleaning. |

## Offline checks

```sh
python3 -B -m unittest discover -s tests
```

The tests exercise the wheel cap, a right turn, blocked paths, dropped data, a close return, stationary startup and phone request handling. They do not move the robot.
