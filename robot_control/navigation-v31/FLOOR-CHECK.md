# V3.1 stationary floor test

## 20 December follow-up · Before repeating a floor check

[Current V3.2 handoff](HANDOFF-V32.md) · [Measurements and analysis](../progress/2026-12-20-v32.md)

**Keep motor power off.** Read the saved results first. No additional physical movement is needed for the next offline review.

| If you see | What it establishes | Next step |
| --- | --- | --- |
| `recorded: 300` and `LOST` | Acquisition completed but no valid continuous endpoint was produced. | Keep the recording. Report the fault and accepted count. |
| `incomplete` on move04 | The strict tracker accepted one sweep before the first missing sector. | Review the recurring sector 67 gaps. Never treat unknown range as free space. |
| `registration` on move05 | Tracking failed during a trial involving a two-stage lift. | Compare settled endpoints separately. Preserve LOST in the continuous record. |
| HTTP 503, timeout or change of controller | Controller continuity is uncertain. | Leave the robot stopped and note the error and timing. Recheck communication before another trial. |

Before any new hardware check, confirm drive power physically off, stopped state, no pending Start and stable controller communication afresh. An old PASS cannot establish current power. Do not force the wheels. Check with the teacher before any test that could back-drive the motors. A lift changes the test to endpoint comparison. Measure two chassis reference points and record the true displacement and angle.

The short stopped-state check passed 50 reads after the earlier restart episode. Its duration does not establish long-term reliability. Neither the endpoint comparison nor earlier phone Stop experience qualifies V3.2 for a powered run.

19 December 2026 · [Implementation and tests](https://github.com/minesoil/Argus_Vac_Main_Code/blob/1cebde013e533da90221cce8de3d2cbf4df5095f/robot_control/argus_avoidance/V31-SHADOW.md) · [Offline results](RESULTS.md)

**Keep motor power off.** The existing phone Roam button still selects the old corner demo. V3.1 reads the bridge’s LiDAR feed and cannot drive.

## December 20 stationary check

### Tracking a longer movement

The [motor-off travel study](https://github.com/minesoil/Argus_Vac_Main_Code/blob/6d1a444f376e85cc388f73e08dd76d0d8a2e1438/robot_control/argus_avoidance/V32-LIDAR.md) updates its reference scan as the chassis moves. The Pi records a bounded set of sweeps while checking that the controller stays stopped. It calculates displacement after recording ends. Leave motor power off and never force the wheels.

The first 180-sweep recording was stationary. The operator then moved the chassis 15 cm during a second attempt. The controller state request returned HTTP 503 and the bridge began restarting. The second recording could not be scored. No measured 15 cm result is available for this trial.

The bridge recovered after ESP32 serial timeouts. The restart count reached 44. The cause remains unresolved. A later 300-sweep recording of a marked 15 cm move had one missing sector. Standard tracking stopped at sweep 48. Experimental workstation replay accepted 293 scans and estimated 11.1 cm forward and 2.2 cm left. The forward estimate fell 3.9 cm short. Standard replay of the stationary ending also differed between Pi and workstation.

Keep drive power off. First compare the same recorded scans on both platforms, then repeat measured moves with independent endpoint and heading checks. The experimental options apply only to saved recordings. Neither enables driving.

The subsequent in-memory comparison resolved the discrepancy on this recording. Both machines accepted 227/236 stationary scans. Experimental replay accepted 287/300 movement scans and estimated 11.3 cm forward and 2.3 cm left. The remaining 3.7 cm forward error still blocks powered testing. The Pi installation is unchanged.

### V3.2 live preview on the Pi

The [multi-scan preview](https://github.com/minesoil/Argus_Vac_Main_Code/blob/0994b1ee31644d32cee0eb7c6316bbef78e5820e/robot_control/argus_avoidance/V32-LIDAR.md) now remembers measured points for two seconds. In a 100-sweep stationary test, 95 of 99 position comparisons agreed. The map retained 16 locations seen repeatedly but missing from the final sweep. A separate replay still showed an unobserved area near 26° left of forward. Old measurements cannot establish that a path is clear. The preview exits after recording and cannot drive. Keep motor power off for these checks.

The separate [V3.2 preview](https://github.com/minesoil/Argus_Vac_Main_Code/blob/ee3b06a91b9adfea5f613559c2858d5a3c8115db/robot_control/argus_avoidance/V32-LIDAR.md) ran for 100 live sweeps with drive power off. It matched 97 of 99 comparisons using 72 sectors. Two fits failed to converge, so the preview reported INCONCLUSIVE and exited. It has no drive interface. Phone Roam still starts the earlier demo.

After five seconds of spin-up, a separate capture showed a gap near 26° left of forward in all 20 detailed scans. The gap persists after startup even though all 72 sectors have readings. A cardboard box is one possible explanation. The object has not been identified. Compare a different orientation before changing the sensor mount or the software limits.

### Follow-up on LiDAR resolution and Stop

Justin reports that phone Stop halted earlier powered runs of the legacy LiDAR controller. The offline firmware tests also rejected delayed commands after a simulated link reset and after the assisted-manual guard recovered. The phone still selects the earlier controller. A powered V3.2 run has not been performed.

The new [V3.2 capture and replay study](https://github.com/minesoil/Argus_Vac_Main_Code/blob/4c158b55be00b7505d806625c196f91937b81aa3/robot_control/argus_avoidance/V32-LIDAR.md) measured about 10 revolutions per second and a median of 510 decoded measurement packets per revolution. Packets can include invalid returns. The Pi keeps the closest valid reading in each of 72 sectors for obstacle checks. This loses angular detail that could help match surfaces across scans. The new optional recording code preserves individual valid returns for future tests. It is disabled on the installed robot.

In a later stationary recording, all 40 sweeps showed just one usable wall direction. The experimental matcher aligned 39 of 39 later scans to the first using nearby surfaces, and 38 of 39 consecutive pairs. One consecutive comparison failed to converge. Small offsets while parked demonstrate consistency. A measured movement test is still needed to check accuracy. The original floor check remains in place.

The workstation can replay private recordings from the VS Code task **Argus offline - Replay local LiDAR study**. The second task **Argus offline - Compare 72 and 360 rays** uses synthetic rooms. Both run without the robot. Household scans stay out of GitHub.

### Checking a known movement

Keep drive power off. With the robot stopped, record a baseline and mark a fixed chassis point on the floor. Use a ruler or a reference of known length to measure a small forward displacement. Avoid rotating the chassis. Record a second set only after Argus is stationary again and the reference has been removed. If the chassis resists movement, leave it in place. Never force the wheels or touch the scanner.

The offline comparison reports how far forward the scan matcher thinks Argus moved. It uses the measured distance only to calculate error afterward. Sideways drift and heading are estimates unless measured independently. Multiple scans of the same two positions still represent one move.

The VS Code task **Argus offline - Simulate 0.72 degree sampling** compares 500 evenly spaced synthetic rays with 72 sector minima from those same rays. The finer input reduced median position error from 1.20 to 0.64 mm in this experiment. A short Pi timing check used synthetic input only. The installed bridge still uses 72 sectors. The physical scanner's valid returns can have gaps and uneven spacing.

### Results of the motor-off checks

For the reported 15 cm move, the forward range shortened by 14.98 cm. All 20 scan pairs failed to match, and the displacement exceeded the local 10 cm search window. For the next reported 5 cm move, 17 of 20 pairs matched with a median 4.82 cm forward estimate. Three pairs did not converge. The precision of the hand measurements is unknown.

Two approved temporary pauses allowed a check of individual C1 returns. The first timed out at startup. On the second attempt, the first complete scan took 2.19 seconds. All 20 startup sweeps had gaps. The widest gap was centered about 26° left of forward. Seven sweeps had an empty sector, and the other thirteen failed the detailed matcher's gap check. No high-resolution pose qualified.

The original bridge was restored and verified stopped with fresh LiDAR data. The live controller still uses 5° sectors. No controller software or setting changed. The next investigation should check whether the gap persists after startup and follows the robot when its orientation changes. See the [measurements and offline test commands](https://github.com/minesoil/Argus_Vac_Main_Code/blob/26967956b5d3b046d23647699f3d397fea29c062/robot_control/argus_avoidance/V32-LIDAR.md).

### Earlier weak wall fit

After Argus moved, all 40 sweeps included the sector just left of straight back that had dropped out previously. The modeled forward and pivot margins stayed positive. None of the 40 sweeps gave the software enough straight wall segments to locate Argus. All 20 follow-up wall scores fell below the required 5. This leaves the cause of the earlier dropout unresolved.

The [updated diagnostic](https://github.com/minesoil/Argus_Vac_Main_Code/blob/c33d14ec0ecb04f9d9af5a85415f55e4b63e7633/robot_control/argus_avoidance/V31-SHADOW.md) ran in memory and also reported the expired camera calibration and unavailable guard. The Pi files remain unchanged. The older copy may only print “registration” on this first failed scan.

For the next comparison, keep motor power off and use a spot where the scanner can see long, unobstructed sections of two perpendicular walls at sensor height. Furniture can interrupt a straight stretch even when the floor ahead is open. Keep the same thresholds and compare the wall fit before considering any powered work.

## When the operator returns

1. Press Stop and verify zero wheel commands. With drive power disconnected, place the chassis on open, level floor away from obstacles and drops.
2. Check the camera’s lower-left sample patch visually. It must show bare floor. Follow the [stopped calibration procedure](../ASSISTED-MANUAL.md#calibration-and-preview) only then. The profile expires after 15 minutes. Camera assistance applies to assisted manual driving.
3. Run the check below from the isolated V3.1 directory on the Pi. The existing bridge keeps ownership of the scanner.

```sh
../v3-test/.venv/bin/python -B -m argus_avoidance.v3.floor_check --profile ../avoidance/.state/roam.json
```

**BLOCKED** means keep the robot stopped and investigate the listed issues. **STATIONARY_CHECK_ONLY** means the sampled conditions passed this diagnostic. Neither result is permission to energize the motors.

## Ethernet disconnected with motor power off

On December 19, the Pi recorded 86 fresh sweeps during 17.23 seconds without Ethernet. It observed the ESP32 operator Stop 6.23 seconds after the link dropped. The bridge stayed up and the reported wheel commands remained zero. This demonstrates the phone command reached the stopped controller. Braking under load remains unverified.

The next floor check still failed LiDAR registration. Twenty subsequent sweeps supported only one of the two perpendicular wall directions. Straight-ahead distance alone cannot locate the robot. The active camera calibration was expired and an in-memory calibration check still flagged one region. Leave drive power off.

## What happened on the Pi

The live check sampled 41 ticks over eight seconds. The oldest scan was 203 ms old. The camera’s floor calibration had expired and the ESP32 reported its guard unavailable. Forward clearance and pivot reserve both failed. The starting cell was excluded and none of 12 strips qualified. These are model results from real scans. Do not reduce the clearance thresholds to force a route.

The stopped state was verified again afterward. The active package and profile matched their backup. Leaving the isolated program stopped requires no rollback. The C1 watchdog and cancellation fix are staged only.

Before any powered trial, resolve the sensor freezes, verify the body and stopping distances, establish measured motion feedback, and separately review the drive interface and Stop behavior with the operator present. No automatic start, service replacement or powered test was performed.
