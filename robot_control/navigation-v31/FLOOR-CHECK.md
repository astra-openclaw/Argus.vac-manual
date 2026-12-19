# V3.1 stationary floor test

19 December 2026 · [Implementation and tests](https://github.com/minesoil/Argus_Vac_Main_Code/blob/1cebde013e533da90221cce8de3d2cbf4df5095f/robot_control/argus_avoidance/V31-SHADOW.md) · [Offline results](RESULTS.md)

**Keep motor power off.** The existing phone Roam button still selects the old corner demo. V3.1 reads the bridge’s LiDAR feed and cannot drive.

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
