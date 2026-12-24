# Argus Vac | Home handoff for Justin and the next AI
**24 December 2026 · End of classroom session · Start here**

**Next task: calibrate the camera on the floor, not the motors.** Justin plans to print the target at home. The real Pi decided to go forward and exchanged five acknowledged **zero-speed** messages with the Mega. It stopped on time. That proves the message path, not autonomous driving or braking on the floor. No powered autonomous floor run has occurred.

## Paste this into your next AI session

> Help me continue Argus Vac from the December 24 handoff. Read this file and the pinned code first; don't assume main has the new work. Explain each test at high-school level: what, why, what passed, what I decide next. Check GitHub before asking me to repeat measurements. Start with camera-to-floor calibration using the A4 target. Keep motor power physically disconnected. No arming, serial commands, service restarts, firmware flashing, automatic driving, merging or changing calibration. Treat all classroom approvals as expired. Ask me for the actual printed grid dimensions, then help me test the five-frame fit on the Pi and independently validate it. Do not mistake image motion for measured robot movement. Keep private data local.

## 1. Find the right work

- [Code PR #11](https://github.com/minesoil/Argus_Vac_Main_Code/pull/11) targets Justin's **work/v31-shadow**, not main. [Exact source tree](https://github.com/astra-openclaw/Argus_Vac_Main_Code/tree/131f9b81d0e6f06f30abad943a199a06e61c7aea/robot_control/argus_avoidance) · branch **astra/usb-link-guard**, commit **131f9b81d0e6f06f30abad943a199a06e61c7aea**, 16 commits above 7fbb548 at handoff.
- [Manual PR #7](https://github.com/minesoil/Argus.vac-manual/pull/7) targets **docs/v31-shadow**. Fork branch **docs/c1-front-70mm**. Both PRs were open, not merged at handoff. Check current heads before editing.
- [Classroom field record](../progress/2026-12-24-argus-direct.md) · [motion and braking evidence](../progress/2026-12-24-motion.md) · [earlier LiDAR handoff](HANDOFF-V32.md) · [project goal](../V1-BUILD-PLAN.md).
- [Print this PDF](https://raw.githubusercontent.com/astra-openclaw/Argus_Vac_Main_Code/131f9b81d0e6f06f30abad943a199a06e61c7aea/robot_control/argus_avoidance/Argus-Floor-A4.pdf) · [calibration instructions](https://github.com/astra-openclaw/Argus_Vac_Main_Code/blob/131f9b81d0e6f06f30abad943a199a06e61c7aea/robot_control/argus_avoidance/FLOOR-CALIBRATION.md).
- [Video 1: delayed stop](stop-study/Argus-Stop-1.mp4) · [Video 2: obstacle and start refusal](stop-study/Argus-Stop-2.mp4). Download if GitHub does not play inline. Both are simulations, not camera footage.

### Get a separate study checkout

Use an existing clone of the **code** repo. These commands leave Justin’s working files alone. Run from the repository root; use an unused sibling path. Inspect local changes first. If no checkout exists, obtain Justin’s repository first. Do not overwrite ~/argus/manual33.

~~~sh
git status -sb
git fetch https://github.com/astra-openclaw/Argus_Vac_Main_Code.git refs/heads/astra/usb-link-guard
git rev-parse FETCH_HEAD
git worktree add --detach ../argus-dec24-study 131f9b81d0e6f06f30abad943a199a06e61c7aea
cd ../argus-dec24-study
git rev-parse HEAD
~~~

The last hash must match the pinned commit. A newer fork tip is not necessarily the same experiment. If the object is missing, stop and inspect PR #11 instead of resetting anything. Create a separate branch for new work. Run the tests in an environment with Python, NumPy, OpenCV (including findChessboardCornersSB), pySerial, Node and a C++17 compiler. ReportLab is only needed to regenerate the PDF. Use a temporary directory outside Git for network-profile tests.

~~~sh
python -B robot_control/check_offline.py
cd robot_control/argus_avoidance
python -B -m unittest discover -s tests -p test_floor_calibration.py
python -B -m argus_avoidance.v33.stop_study
~~~

Last baseline: 645 Python tests plus available browser and firmware host checks passed. This did not compile or flash a board or validate physical braking. On the Pi, use the existing Python environment if available. If the Pi is offline, transfer the pinned **study** tree to a separate location over an existing authorized connection. The camera tools require the Pi's loopback service, not a PC's localhost.

## 2. What is actually installed?

**Last observed, not a guarantee after moving or rebooting.** Orange Pi 5 runs the camera and Argus-Direct hotspot. Manual V3.3 uses USB directly to the Mega; ESP32 is outside this path. The installed manual copy at ~/argus/manual33 received the USB stale-handle guard, retaining the earlier camera buffering settings. New diagnostic modules were tested in memory or on the workstation, not permanently installed into that service. Normal manual firmware was not replaced in this session.

Motor supply was last reported disconnected. Keep it that way. After the successful qualification the manual service and old bridge were intentionally inactive, both USB ports released; the camera remained available. No qualification process was left running. A reboot can change service states. The manual website being unavailable is expected when manual33 is inactive. Do not start it just to calibrate the camera. Never run two C1 readers together.

**Read-only checks on the Pi**, after confirming drive power is physically isolated:

~~~sh
hostname
systemctl is-active argus-camera argus-manual33 argus-bridge argus-network-hostapd argus-network-dnsmasq
ls -l /dev/serial/by-id/
curl -sS --max-time 2 -D - -o /dev/null http://127.0.0.1:8080/snapshot | grep -i X-UStreamer-Online
~~~

The service lines follow the order above. Inactive services make the command return nonzero. Verify the online header says true: an offline placeholder can also return HTTP 200. Don't open USB serial ports as a diagnostic; doing so can reset the Mega. A query to the manual state endpoint can initiate Stop on expired ownership. The camera-only tests need neither.

The shared USB-C hub dropped camera and Mega together. Linux removed the whole dual-role USB bus. A reappearing serial device does not repair an old open handle. Disconnect protection was tested: lockout persisted on replug, deliberate supervised restart recovered. Root cause (cable, hub, supply, role switching) unproven. Keep the hotspot private: manual clients can control without another pairing step. Do not publish credentials, private profiles, raw scans, video of people or room images.

Direct Ethernet: repeated 45 s DHCP timeouts deactivated eth0 on a direct Mac cable. The Pi's Auto Ethernet profile now uses IPv6 link-local with IPv4 DHCP retained. A 199 s check passed. Windows sharing was not retested. Interface names and addresses vary by host. Inspect rather than hard-code them. No internet required to run navigation.

## 3. First home experiment — print and measure

1. Print landscape A4 at **actual size / 100%**, not fit-to-page. Use flat thin paper. Check the 100 mm bar and measure the entire checkerboard, excluding margins. Nominal 216 × 162 mm, 8 × 6 squares. **Use actual measurements**, not the PDF dimensions if different. No ruler? Wait for a reference; a good fit cannot detect a uniformly resized print.
2. Leave Argus stationary on the intended level floor with drive power disconnected. Place the target flat, near edge toward the robot, square to the wheel axle. The native 640 × 480 image must show every square and a white border. Avoid shadows, reflections, curling and moving people. Don't reposition the camera to make the target fit.
3. From the **study checkout** on the Pi, in robot_control/argus_avoidance, use the existing environment. Example only if the actual grid is 216 by 162 mm:

~~~sh
~/argus/v3-test/.venv/bin/python -B -m argus_avoidance.v33.floor_calibration --width-mm 216 --height-mm 162
~~~

4. Save stdout privately with the physical setup notes. No live profile is overwritten. Expect a 3×3 matrix, pixel boundary, capture timestamp, square dimensions and board_fit_peak_mm. The matrix converts **full-frame** pixel locations to floor coordinates inside the measured patch only. Its origin is the middle intersection of the nearest internal row; x is right, y is away from the near edge. This is not the axle frame.
5. Five fresh captures must agree. Of 35 interior corners, 18 fit the transform and 17 check it. The current software rejects excessive drift, tiny or tilted targets, peak error over 3 mm or withheld RMS over 1.5 mm. Rejection means adjust the setup and repeat, not relax the checks. A 0.31 mm synthetic fit is **not** physical accuracy.
6. Verify with a second measured reference not used for fitting. Keep the camera still. Compare known floor separations near, far, left and right inside the patch using FloorMap.mm. Repeat independently; log actual vs estimated distance and failures. Recalibrate after camera position, resolution, crop, chassis pitch or floor height changes.

## 4. What the next AI should build

- **First:** a private calibration loader and validation report. Validate matrix, resolution, boundary, scale, session and mount. Reject bad or expired inputs. Do not use the printed target itself as the only test. The present command prints JSON; no automatic profile loader or calibrated odometer is installed.
- **Then:** a camera-only runner for floor_shift on two timestamped full frames. Use a textured floor, reject errors as unknown, log paired shifts in mm and timing. camera_motion crops from row 320; don't pass its average pixel displacement into the projection. A stationary floor appears to move opposite the camera when the robot moves straight. Rotation, tilt and objects above the floor invalidate that shortcut.
- **Next:** with teacher approval and drive power isolated, plan independent measured translations and rotations. Do not force unpowered wheels or back-drive the drivetrain. Use a safe fixture agreed with the supervisor. Compare multiple repeats and held-out distances with a separate measuring reference. A manually moved target tests image maths, not chassis odometry. A lifted placement tests endpoints, not continuous tracking.
- **Compare, don't blindly average:** align data on a common time base. Camera uses CLOCK_MONOTONIC_RAW; C1 uses monotonic time. Measure clock offset and latency. Report loss rate, worst gaps, errors and false claims of stillness. Neither sensor currently measures separate wheel speeds. Decide whether wheel encoders are needed after evaluating the results.
- **Only later:** independent feedback, calibrated sensor heading, measured loaded stopping and drift, physical cutoff, watchdog isolation, low obstacles and drop-offs, and a new supervised engineering review. The simulation has no real motor binding. Do not turn the zero-only test into a powered controller or route automatic commands through the manual joystick. No previous start signal authorizes any new test.

Longer term: one verified straight movement and automatic stop, then turns, corner recovery and repeatable room coverage. The goal is onboard navigation without Ethernet or Wi-Fi. Vacuum integration is later.
