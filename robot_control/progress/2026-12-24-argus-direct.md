# Argus-Direct field record · 23–24 December 2026

## Connecting from the iPad

Power up the Pi with the USB Wi-Fi adapter, camera, C1 and Mega connected. Allow 30–60 seconds for startup and recovery. Join **Argus-Direct** and open **[the controller](https://10.42.0.1:8833/)**. An offline network warning is expected. Keep the Wi-Fi password private because hotspot clients can operate the robot without a separate pairing key.

The installed V3.3 manual controller uses the Orange Pi and USB Mega. The ESP32 is outside this command path. The website shows the live camera and raw C1 returns side by side in landscape and stacked in portrait. Red points use sensor zero at the top. Tap a point for angle and distance in millimetres.

Manual speed defaults to 35% and can reach 100%. The joystick requires fresh video. Releasing it requests Stop, and the Mega has an independent 350 ms command timeout. Manual driving has **no automatic obstacle guard**. Keep motor power disconnected for bench checks. Acknowledged zero targets do not establish physical braking or wheel direction. Powered stopping and floor operation remain unverified.

## Front clearance reference · 24 December

Justin measured **70 mm (7 cm) from the centre of the C1 rotation axis to the front edge of the robot**, horizontally along the robot's forward direction. This is a body dimension, not a braking distance or a safety margin.

For a flat box square to the robot, use the forward distance from the scanner to the face, then subtract 70 mm to get the gap ahead of the nose. A box 250 mm ahead of the nose should be about 320 mm from the C1 on the robot's centreline. This is a placement example, not a test result. Do not subtract 70 mm from an oblique range without projecting it onto the forward axis first.

The [earlier profile](2026-12-16-navigation.md) places the C1 80 mm ahead of the drive axle. That is a different offset. Justin confirmed that the [370 mm tire span](../V1-BUILD-PLAN.md) runs from the outside of the left tire to the outside of the right tire. Using 185 mm per side for the body assumes the sensor is centred and nothing projects beyond the tires. Measure both sides of the assembled robot before using that width for clearance decisions.

## Parked box check · 24 December

With drive power disconnected, a read-only diagnostic sampled the manual controller's C1 feed. The camera confirmed the scene changes. The diagnostic checked 400 mm ahead of the nose across a provisional 185 mm on each side of the scanner, using the configured 7.5° front angle. All 180 samples had advancing sequence numbers, met the 300 ms freshness limit and contained returns in each of the 36 forward 5° sectors.

| Scene | Median nearest forward gap in estimated width | Median centre gap | Sampled zone |
| --- | ---: | ---: | --- |
| Original box placement | 972 mm | 1,457 mm | 60/60 CLEAR |
| Box removed | 1,422 mm | 1,458 mm | 60/60 CLEAR |
| Upright box placed close | 210 mm | 262 mm | 60/60 BLOCKED |

Gaps are forward projections minus the 70 mm nose offset. The centre statistic uses rays within 2° of the configured forward direction. The first placement mainly changed returns to the left of centre. In the close trial the camera showed a roughly centred face, but LiDAR changes were asymmetric. Verify alignment with measured targets before making steering decisions. These are not ground-truth distances or a complete edge test.

**CLEAR only describes the sampled area at LiDAR height.** This was not an automatic braking test. During USB recovery the camera and Mega reappeared, but the running controller still held the disconnected Mega serial device. Live sensors and a running web server did not prove a working motor link. No drive commands were issued by the diagnostic.

## What happened

| Observation | Evidence and outcome |
| --- | --- |
| Hotspot missing after cold boot | The hotspot service reported active while the radio was in client mode. Restarting Direct restored channel 6. The installed recovery timer checks from 25 seconds after boot, then about every 15 seconds, and rechecks a failure after 3 seconds. It skips Development mode. Justin subsequently reported successful iPad association. |
| Camera and Mega disappeared | The camera process stayed active while its source reported offline. At one check both USB devices were missing. Earlier, changing the Mega's hub port restored its CH340 connection. The latest handoff reports live frames again. The cause of the intermittent USB losses remains open. |
| Controller page unavailable | The handoff reports C1 health check failure `status=2 error=0x0004` before the web server began processing requests. Restarting `argus-manual33.service` restored the page. The underlying C1 fault and any installed restart override remain unverified. |
| Video flicker and delay | The browser now decodes offscreen and keeps the previous frame until a fresh one is ready. Native mode targets 60 fps. Earlier Pi-local samples measured 56 fps at the camera and 54 fps through the controller. Connection reuse later exposed about 43 ms per request. The buffering fix is committed, with Pi deployment and actual Safari performance still to verify. |

## Stationary checks over Ethernet SSH

Run from the Pi. These checks leave the Wi-Fi configuration alone.

```bash
systemctl is-active argus-network-hostapd argus-network-dnsmasq argus-camera argus-manual33
systemctl show argus-manual33 -p Restart -p RestartUSec -p DropInPaths
cd ~/argus/manual33 && ~/argus/v3-test/.venv/bin/python -B tools/check-manual33
```

Expect four active services and a PASS covering stopped targets, manual capability, camera and raw LiDAR. If USB devices disappear, check the hub and data cables first. If C1 protection persists, keep drive power off and investigate the fault before retrying. The Wi-Fi recovery timer does not monitor sensor health.

## Network and deployment notes

The RTL8811CU uses hostapd and dnsmasq on 2.4 GHz channel 6. The Pi serves 10.42.0.1/24 with leases from .20 through .90 and advertises neither a router nor DNS. Ethernet was used for SSH through Windows Internet Connection Sharing. Development mode switches the same radio to a trusted LAN while stopped. Confirm SSH within 120 seconds or Direct returns. A full wireless development round trip remains unverified.

The handoff describes temporary forwarding, masquerading and a port 80 redirect to the camera. These were debugging changes. Their current state is unknown. Keep them out of persistent setup. The handoff listed HTTP, while the controller source and earlier Pi checks used HTTPS on 8833. Verify the live protocol if the deployed service differs. The camera snapshot service uses loopback port 8080 and obstacle preview uses 8767.

The last Pi software run passed 39 tests before the final buffering change. The manual service, camera feed and C1 were checked while stopped. V3.4 and V3.5 navigation studies remain offline experiments.

[Code and service details](https://github.com/minesoil/Argus_Vac_Main_Code/blob/work/v31-shadow/robot_control/argus_avoidance/V33.md) · [Hotspot recovery](https://github.com/minesoil/Argus_Vac_Main_Code/blob/work/v31-shadow/robot_control/argus_avoidance/tools/wifi33/README.md)

## Supervised qualification update · 24 December

[Code PR #11](https://github.com/minesoil/Argus_Vac_Main_Code/pull/11) contains the USB guard, parked replay and zero-output trial at 7c2feac. The three results below answer different questions.

- **Manual, wheels raised:** both wheels turned and stopped after a single 10% command was not renewed. The Pi reported lease expiry and zero targets by 496 ms, before the backup Stop at 601 ms. This does not isolate the Mega watchdog or establish floor stopping distance.
- **Simulated wheels, live C1:** the bounded straight run ended at the half-second limit. A separate injected obstacle stopped simulated output on the next observation.
- **Real USB, motor supply disconnected:** the three-second attempt timed out disarmed before three consecutive complete revolutions. Missing-bin counts were 5: 8, 15: 5, 48: 5. These are per-bin counts, not a total of distinct failed sweeps. No arm or drive frames were issued. Calibration was unchanged and both USB ports were released. The manual controller and legacy bridge were left inactive.

### Six-second startup window: motor-off test passed

Two sensor-only tests first got three complete scans in a row at 3.19 and 3.31 seconds. The old test gave up at three seconds. [Revision e8e1d1b](https://github.com/astra-openclaw/Argus_Vac_Main_Code/commit/e8e1d1b9869eeacac493431eeaf9849dbfb0705f) gives the scanner six seconds to get ready **before** arming. It does not relax the rules while running.

- After 3.398 seconds, scan 15 completed the readiness check.
- Scans 16–18 agreed on straight travel. On scans 18–22 the Mega confirmed all five messages. Each requested zero speed on both wheels.
- The half-second timer ended the trial. The controller confirmed stopped targets and released both USB ports. Calibration stayed unchanged.

This proves the decision and communication chain worked in this trial, not that the robot can brake on the floor. The drive supply was disconnected. A separate powered controller, tested motion limits and supervised approval are still needed. The manual service was left inactive.
