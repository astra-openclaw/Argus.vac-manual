# December 19 · Navigation V2 verification

[Classroom record](2026-12-18-classroom.md) · [December 18 results and videos](../navigation-v2/RESULTS.md) · [Design](../navigation-v2/README.md)

**Decision** — Keep V2 available for offline experiments. The half-turn fix removes a false hold, but two previously successful galley runs now end early. The Pi, ESP32 and Mega remain on their existing software.

## Why the turn failed

A requested 180° turn could be calculated as 180.00000000000003° while the simulated wheels were still waiting for a command. The clearance check rejected that angle and the controller paused. The [fix](https://github.com/minesoil/Argus_Vac_Main_Code/commit/d680b183e1d520194dc6310be6ee060d9c2a1dfa) corrects tiny rounding errors in the remaining angle and leaves the clearance and stop rules intact.

In an open simulated room with 400 ms command delay, both left and right turns failed the new test before the change. Both passed afterward. All 358 Python tests passed, along with the browser control checks and ESP32 and Mega host tests. These checks used no physical hardware.

## Matched trials

Both controllers ran the same six starts, two noise seeds and four disturbance profiles. A timer finish means five minutes elapsed. Traversal uses a simulated 16 cm strip. Repeats count entries into previously visited cells.

| Run | Timer finishes | Mean traversal | Repeat entries |
| --- | ---: | ---: | ---: |
| Dec 18 recovery | 29/48 | 17.76% | 36.34% |
| Dec 19 recovery | 27/48 | 17.48% | 36.52% |
| Dec 18 delay-aware | 36/48 | 21.24% | 38.53% |
| Dec 19 delay-aware | 35/48 | 20.65% | 38.45% |

All 48 pairs had identical initial scans. With delay compensation, nine cases reached the timer that otherwise ended early, and one changed in the opposite direction. Neither policy recorded contact at the sampled positions. The smallest sampled gaps were 5.04 cm for recovery and 5.66 cm for delay-aware. These values cannot establish physical stopping distance.

[Rerun CSVs and reproduction steps](https://github.com/minesoil/Argus_Vac_Main_Code/tree/4653e036a0bc7e0348e21909a4cf3098a1739831/robot_control/argus_avoidance/results/2026-12-19) · [Merged code](https://github.com/minesoil/Argus_Vac_Main_Code/commit/4653e036a0bc7e0348e21909a4cf3098a1739831)

### Why the totals changed

The original simulator was replayed on the same computer for the rows that differed from the published CSVs. Two timer finishes changed to incomplete runs after the fix, both with combined slip and lag.

| Case | First changed decision | Result |
| --- | --- | --- |
| Galley A, seed 41, recovery | At 212.4 s a right turn continued instead of entering a false hold. | Repeated turns without sufficient forward progress. Stopped at 225.4 s. |
| Galley B, seed 41, delay-aware | At 52.6 s a left turn continued instead of entering a false hold. | Insufficient progress before the deadline. Stopped at 67.8 s. |

The other lost recovery finish was office B, seed 73, combined. On this computer the original and corrected recovery traces were identical and ended incomplete at 270.8 s. The delay-aware run ended incomplete at 259.6 s. The December 18 recovery finish could not be reproduced. The original and corrected recovery traces also matched each other in alcove A, seed 73, combined, despite different metrics in the published CSV. The reason for those discrepancies is unknown.

## What to investigate next

In the two galley cases, compare the selected exit and the next usable forward segment after the half-turn. Check whether the route ranking favors turning repeatedly when another verified exit is available. Keep the progress deadline and clearance limits in place. Use fresh layouts to evaluate future changes.

The six original videos remain attached to the December 18 report. To check the viewer from the manual repository root with Playwright and Chromium available, run `node --test dashboard-replays.test.cjs`. The test opens each replay, decodes a frame and checks navigation, download fallback and the text preview limit.
