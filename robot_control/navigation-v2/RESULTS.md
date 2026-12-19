# Navigation V2 · evidence as of 18 December 2026

[Navigation index](README.md) · [Code review](https://github.com/minesoil/Argus_Vac_Main_Code/pull/4) · [Reproduce trials](https://github.com/astra-openclaw/Argus_Vac_Main_Code/blob/ec037b7ab29447b69405a9c916d37d366a8ac843/robot_control/argus_avoidance/CLOSED_LOOP_V2.md)

**Offline prototype.** The controller has not driven Argus. A timer finish means five minutes elapsed, not that the floor was covered. Traversal uses a simulated 16 cm strip; it does not measure debris pickup.

## Replay gallery

Each video shows recorded simulation trajectories at 10× speed. The lines show axle paths, not cleaning width.

| Watch | Question |
| --- | --- |
| [Three original rooms](replays/Argus-V2-Simulation.mp4) | Where does the first controller repeat its path? |
| [Route memory and adaptive turns](replays/Argus-Route-Comparison.mp4) | What changes when turns need not be square? |
| [Pivot reserve](replays/Argus-Pivot-Comparison.mp4) | Can the robot retain turning space as it approaches an obstacle? |
| [Oscillation recovery](replays/Argus-Recovery.mp4) | Does penalizing repeated headings break a turn cycle? |
| [Unfamiliar office](replays/Argus-Robustness.mp4) | How do slip and delay affect the same starting pose? |
| [Delay-aware comparison](replays/Argus-Delay.mp4) | What happens when the controller anticipates motor lag? |

## Matched evaluation

Three new layouts, two starts per layout and two noise seeds per start. All 48 cases were repeated under the same simulator settings and safety limits. Counts are timer finishes out of 12 for each condition.

| Condition | Recovery | Delay-aware |
| --- | ---: | ---: |
| Nominal | 10 | 10 |
| Slip and biased feedback | 9 | 9 |
| Motor lag | 3 | 8 |
| Combined | 7 | 9 |
| **Total** | **29/48** | **36/48** |

Mean traversal increased from 17.76% to 21.24%, but repeat entries increased from 36.34% to 38.53%. Eight incomplete cases reached the timer; one previously successful case regressed (office B, seed 73, combined). Twelve candidate runs remained incomplete. No contacts were sampled. These are simulation findings, not physical safety validation.

## Hardware and stationary observations

- The checked-in Mega sketch applies its own speed ramp. At 35% the simulated clock test measured 280 ms from rest to target and 550 ms for reversal. An explicit stop and a zero-speed drive command follow different paths. Verify the installed sketch and measure actual braking before changing settings.
- Two stationary classroom samples each supplied 60 complete C1 sweeps. With a box introduced, the median forward range fell from approximately 4.74 m to 0.63 m. The offline gate still admitted a short forward segment using provisional geometry. Detection was demonstrated; a blocked-forward decision and safe physical avoidance were **not** demonstrated. Other captures had missing sectors.
- No real drive commands were issued during these observations. Before powered evaluation, verify independent stopping, offline control ownership, geometry, latency, position feedback and sensor failure handling. Keep the camera outside autonomous control until qualified.
