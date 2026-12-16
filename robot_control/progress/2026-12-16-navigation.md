# Two powered corner trials and the room coverage goal

16 December 2026 · Orange Pi navigation [df71dbe](https://github.com/minesoil/Argus_Vac_Main_Code/commit/df71dbe4f49c735c41482fbb86fffb952edcf84b)

**Neither run completed the right turn.** The larger target let Argus track the front wall long enough to check the exit. The controller then stopped because the map did not show enough clearance at the start of the turn.

## What ran on the robot

The handoff recorded 239 passing Python tests and successful ESP32 and Mega builds. The ESP32 verification build used placeholder Wi-Fi settings. Both firmware updates were deferred. The earlier ESP32 watchdog reset remains unexplained.

The operator backed up the Orange Pi package and profile, stopped the bridge, replaced ten Python files and verified the deployed package against the staged checkout. The existing profile selected a single supervised left-wall pass with a 45 mm tire gap target and a 90 second limit. The bridge was active with zero restarts at the pretrial check. The phone reported connected and stopped.

Argus has two powered wheels and a front caster. The C1 sits 80 mm ahead of the drive axle midpoint. The profile uses a 7.5° front offset and a 370 mm tire span. The final three sampled stationary sweeps each had 72 known bins, with nearest returns around 306 mm.

## What stopped each run

| Powered trial | Complete sweeps | Stop reason | Last observations |
| --- | --- | --- | --- |
| 30–40 cm box face, open space to its right and a farther wall | 88 of 88 | Corner wall lost | At 8.32 s the wheels were commanded to zero. The left tire gap still measured 53–54 mm. |
| Wider wooden board in front of the box | 241 of 241 | Right exit not mapped | Around 24 s the front was 655 mm away and the estimated left tire gap was 147 mm. The robot stopped in Check exit before pivoting. |

### Why the box disappeared

Complete sweeps can still contain too few points on one surface. In an offline reconstruction of sweeps 250–254, four points fit the short face within 3.2 mm. They spanned 249–250 mm. The detector needs five points spanning at least 260 mm. The other candidates missed by 68–156 mm. Widening the 20 mm tolerance would risk combining separate surfaces.

### Why the board trial stopped

The controller began steering at 1,041 mm from the board, close to the 1,047 mm trigger. The gradual right turn was part of the approach. It reached the 660 mm turn threshold and passed the live obstacle check, then held still while rechecking the map.

On the estimated square exit path, the saved 40 mm grid showed 320 mm to the nearest occupied cell at the start, increasing to 560 mm along the route. The nearest unknown cell was about 384 mm away. The check requires **more than 320 mm**. The occupied cell was consistent with the original left wall. The reconstruction used an estimated heading, so the exact cell responsible remains unconfirmed.

## What the measurements can tell us

During the steering approach the estimated tire gap grew from 61 to 143 mm. The fitted wall angle changed from −1.86° to approximately 37°, close to the 37.8° steering target. The controller planned for 460 mm from the robot centre to the wall, equivalent to a 275 mm tire gap. The last recorded gap during the exit checks was 147 mm.

| Segment | Forward motion from LiDAR poses | Lateral motion from LiDAR poses |
| --- | --- | --- |
| Follow and Approach | 159 mm | 27 mm |
| Ease out | 380 mm | 79 mm |

These are estimates in the robot frame. They cannot distinguish physical sliding from a sensor alignment error or a pose estimation error. The robot had been moved before a tape measurement could confirm the final gap.

An offline simulation with a 45 mm starting gap, 300 ms command delay and 350 ms yaw response time completed the turn. It reported a 256 mm gap at the exit check. Its minimum gap was 42.8 mm, so it failed the original 48 mm minimum assertion for the wider starting setup. The simulation did not reproduce the physical stop.

## Proposed direction for room coverage

The goal is to clean the reachable floor. A precise right-angle corner is one useful test, but a robot that stops at every awkward corner cannot cover a room.

1. **Avoid contact.** Keep the current stop conditions for stale data, uncertain clearance and blocked movement. Keep the operator stop available.
2. **Keep exploring.** When a route closes, stop and choose another direction with verified clearance. Stay stopped if no safe route can be established.
3. **Track coverage.** Use the cleaning footprint to mark floor already traversed. Prefer reachable unvisited areas and count repeated passes. Seeing a patch of floor with LiDAR does not mean the vacuum cleaned it.

First compare the LiDAR pose estimates with an independent measurement of straight travel and turning. Then compare navigation strategies offline on the same room layouts using reachable floor covered, repeat passes and stops. Keep the corner trial as a regression test. No thresholds were relaxed, no new navigation behavior was deployed, and room coverage remains unverified.

[Earlier indoor trials](2026-12-14-indoor.md) · [Corner controller guide](../argus_avoidance/CORNER-DEMO.md)
