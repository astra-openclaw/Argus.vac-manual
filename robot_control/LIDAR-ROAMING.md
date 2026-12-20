# Lidar roaming — implementation and commissioning record

## 20 December 2026 · Which controller is active?

The phone Roam action still uses the older controller. The V3.2 travel experiments read stopped-state scans and replay private captures. No live roaming behavior was changed. The [V3.2 handoff](navigation-v31/HANDOFF-V32.md) covers the next review and the [20 December field record](progress/2026-12-20-v32.md) separates the two strict failures from the offline endpoint estimate. Keep motor power off. The older trial profiles below are historical.

## 14 December 2026 review

The Pi ran a bounded right-wall trial profile with a 30-second timeout.
It ends on a confirmed wall end or three front-obstacle scans at or below
0.30 m of modeled clearance. The peak of 35% is available for at most
ten seconds with front stopping enabled. Slow speed is capped at 18%
and pivot commands are 12%. The 0.1854 m tracked-wall bound remains an
assumption. The profile has no room coverage route.

The local workbench now requires a fitted wall heading for peak speed.
Replay reports include elapsed time and the nearest point relative to the
axle in metres, with positive x forward and positive y left. A zero side
clearance means the return projects inside the inflated side corridor.
It does not measure a wheel touching an object. The simulator accepts
`--stop-ahead` to match the phone trial. These edits have not been deployed.

The [November box trials](https://github.com/minesoil/Argus.vac-manual/blob/008314700ceffd8e293f86914eb7509237ac2245/robot_control/progress/2026-11-22-wall-follow-demo.md)
and earlier measurements below describe different profiles.

Goal requested 14 November 2026: drive around a closed room, curve around an
obstacle when the scan leaves room, otherwise stop, pivot and continue. On 15
November Justin plans an outdoor showcase in Hsinchu. He cannot guarantee an
enclosure and may mark an area with floor tape. Tape is an operator marker,
not a lidar boundary.

## Pipeline

`C1 USB (460800) → one Pi scanner owner → complete revolutions → local /lidar/sweep → body-relative clearance → STOP / FORWARD / SLOW / TURN → Pi HTTP bridge → GPIO UART → ESP32 leased session → Mega → wheels`

The same Pi scanner owner can send a display copy over the separate Pi-to-ESP32 USB
serial link. The ESP32 serves that copy to the phone's LiDAR canvas. This map
path is independent of the GPIO UART drive link and does not command motion.

This reuses the reviewed state machine and drive arbitration. ROS mapping,
localization and navigation are not prerequisites for this reactive demo.
It is not room coverage planning; loops and unvisited patches are possible.

Each revolution is reduced to 72 five-degree bins. Wall following uses all 72
when every bin has a return. Otherwise, as in ordinary roaming, adjacent pairs
are grouped into 36 ten-degree control bins using the nearest measured return.
A pair without a return stays unknown. All control bins must have a
valid observation; receipt age uses the start of the revolution, with a 600 ms
limit. Acquisition corruption invalidates that revolution; large UART backlogs
and disconnects stop the run. The conservative policy may refuse to run in open
outdoor space or when the robot's own structure occludes the scanner.

Forward clearance is calculated across the full footprint width with sensor
translation and orientation applied. Justin's latest working dimensions are a
150 mm maximum body radius from the drive-wheel midpoint and a C1 scan centre
roughly 80 mm forward, centred left-to-right. The Pi private profile uses
`radius=0.15`, `sensor_x=0.08`, `sensor_y=0`; these are user estimates. Later
bounded loaded motion passed without contact, but the exact dimensions and
stopping gap are still unmeasured. They supersede the earlier
230 mm radius/zero-offset placeholders. The runner adds a 60 mm margin, giving
a 210 mm inflated circular footprint for the current profile. A standalone
command without that profile still defaults to its old 230 mm radius, so pass
the measured arguments explicitly.

Distance thresholds are measured beyond the inflated footprint: slow at
600 mm, stop at 300 mm, resume above 400 mm after three distinct clear scans.
`--wall-gap` sets front stop clearance beyond the inflated footprint from
200–400 mm; the default is 300 mm and front resume remains 100 mm farther
away. Side steering begins at the requested gap minus the 60 mm margin, measured
beyond the inflated footprint (240 mm at the default, 140 mm at the 200 mm
setting). This makes the requested value roughly a side body-to-wall steering
gap, while front stopping still includes the extra 60 mm margin relative to the
body. The 50 mm hard side-stop threshold and the 60 mm footprint margin do not
change. The same optional `wall_gap` field can be put in the private roaming
profile. These are control thresholds, not a guaranteed final physical gap to
a wall. The lower limit must not be used to claim close-wall cleaning until the
loaded stopping distance, scan-origin pose and full chassis extent have been
checked.
Forward travel also stops when either side has less than 50 mm beyond the
inflated footprint, to catch drift toward a wall before the turn clearance is lost.
With an obstacle narrowing the front clearance to 680 mm, the controller can
start a forward-moving left or right curve at slow speed. It checks a 240 mm
lookahead for the whole inflated circular footprint against current scan points
over straight and several plausible arc curvatures. It chooses a scanned-clear
side and holds that direction until the front opens; both wheels keep turning
forward, with the inner wheel slowed by at most half the requested power.
This sampled path check cannot replace wheelbase or loaded braking measurements.
When the front is otherwise open, the robot can also gently steer away from a
nearer side obstacle after checking the same short path. If a forward curve is
not clear, the front and side stop rules still apply: stop, wait 250 ms, then
pivot toward the clearer side. The side need not
fit a forward path for an in-place pivot; the full swept footprint must still
be clear. An obstacle inside the rotation footprint stops the run. A turn that
cannot clear in 15 s latches
BLOCKED instead of repeatedly reversing or spinning.

Default commands are 18% cruise, 12% slow, 15% pivot. Percent is not a calibrated
linear/angular speed. Confirm that both wheels move reliably at these values
and measure stopping before a floor trial. The old core SI speed fields select
states; this runner deliberately uses commissioned wheel percentages rather
than claiming an unmeasured metres/second conversion.

## Phone LiDAR view

The phone page opens on **LiDAR map**. It draws 72 five-degree rays
with robot-forward at the top, a body outline, the roughly 8 cm forward scan
origin, selectable range and a visible stale/disconnected state. The Pi encodes
each raw range in 5 cm steps and sends at most one map packet every 200 ms over
the ESP32 USB serial port. Zero means unknown. The ESP32 serves `/lidar`; the
browser polls every 200 ms and marks data stale after one second. A display-only
filter blends small range noise but shows newly appearing or missing returns
immediately; the drive controller always receives the unfiltered C1 sweep.
This is a live relative
range view, not a persistent room map or localization. A **Camera** selection
remains as an optional preview placeholder for future use.

The bridge owns the C1 port so the phone and roaming runner do not compete for
USB serial access. The runner reads the latest sweep from the bridge's loopback
`/lidar/sweep` endpoint. In a GPIO-control installation, set `"map_port": null`
in the private roaming profile and restart the bridge to disable the phone map
relay. C1 acquisition and the GPIO control path stay available. The phone map
will show stale or disconnected while relaying is disabled. Omitting `map_port`
uses the default ESP32 USB port. Stale or invalid C1 data still stops roaming.

## Operator behaviour

For a low-speed edge pass, set `"follow_wall": "right"` or `"left"` in
the roaming profile. The controller fits a nearby side wall and steers on a
modeled body gap of about 10 cm. It aims at that gap over a short lookahead
and steers parallel when the wall enters the forward corridor. A separate
front obstruction can still trigger a moving curve or a stop. Use a straight wall with an open route ahead for
the first test, and verify the real gap, footprint and wheel response. The
ordinary wall trial permits up to 20 seconds, 15% forward and 12% pivot.
A wall trial above 15% is capped at three seconds and 35% forward. It uses
the faster setting when the corridor is clear and the wall is aligned, with
slower commands close to the wall. The log records each
state transition, requested wheel outputs and normal timer expiry. With a
valid fit, `wall_gap_estimate_m` and `wall_heading_rad` report the estimated
gap from the configured body and the wall angle relative to robot forward.

For stationary testing, use the existing preview command with
`--follow-wall right` or `--follow-wall left`.

The updated ESP32 page adds **START LIDAR ROAMING**, separately from tape
following. Start is a one-shot request bound to the stopped epoch. The bridge
claims its selected kind, so a roaming request cannot fall back to the tape
follower. Missing roaming configuration disables that Start. A private
`trial_enabled: true` profile can expose a supervised phone trial without
marking roaming commissioned. The bridge rejects continuous mode or durations
over 20 seconds. Trials without wall following are capped at 12% per wheel.
Phone Stop, page hidden/locked, lost phone heartbeat, manual takeover, expired
350 ms drive lease, bad scans or connection faults end the session. New clear
scans never rearm a faulted/stopped run. Only another deliberate Start can do so.

The last recorded private showcase profile caps phone Start at 20 seconds and 12%
wheel commands. A separate private indoor profile sets `continuous: true`
with the same wheel limits; the manually launched bridge used that indoor
profile for a supervised room attempt. The enabled systemd unit still
points to the capped showcase profile for its next boot. The phone must stay
open: a missed heartbeat stops the ESP32 within one second. Battery, motor
temperature, traction,
people and sensor performance still limit the run: continuous means no software
duration cap, not an assurance of indefinite or unattended operation.

## Install and commission in order

1. Connect Pi Ethernet and C1 USB; leave drive-motor power OFF. Confirm the actual
   Pi address, working SSH access, current stopped controller state and existing
   service configuration. Preserve a backup before installation. Give C1 a stable
   `/dev/serial/by-id/...` path, distinct from the GPIO control `/dev/ttyS0`.
2. Copy the updated Python package and matching ESP32 sources. Run Python tests
   on the Pi. Build/flash the matched ESP32 only with motor power OFF and verify
   the upload; retain private `config.h` without publishing it. Restore its normal
   power arrangement afterward and check GPIO Stop/zero outputs.
   For this Pi, staged Python files and a stopped, uncommissioned bridge installer
   are under `/home/orangepi/argus/roam-stage-20261114/`.
3. Stationary preview, with no drive client:

   ```sh
   cd /home/orangepi/argus/avoidance
   ./argus roam --lidar bridge --front-deg 7.5 --sensor-x 0.08 --sensor-y 0 --radius 0.15 --seconds 30
   ```

   This `bridge` form applies once the single-owner Pi bridge is running with
   the C1 profile; stop that bridge before using a direct serial reader. A
   healthy control stream needs all 36 grouped bins, fresh ages and no sensor
   fault. Raw diagnostics may show 71 of 72 bins because the 10–15° slice
   intermittently lacks returns on this indoor setup. If control refuses on
   missing coverage, investigate power, scanner occlusion and targets. Do not
   convert missing returns into invented clear distances.
4. Measure raw scanner direction by placing a broad upright target in front of
   the robot, at lidar height. Use `python3 -m argus_avoidance.c1_preview` to print
   its nearest raw-angle bins. Justin's later front-target check found 5–10°,
   correcting an earlier 90° assumption. That earlier heading made the phone
   map appear rotated and means previous floor curves did not validate obstacle
   direction. Verify front, left and right. Set `front_deg` to
   the raw clockwise angle pointing forward. Measure sensor x/y from the drive
   rotation centre (x forward, y left) and a radius containing every protrusion.
5. Copy `config/roam.example.json` to private `.state/roam.json`. Its heading,
   offset and size reflect the estimated 14 November Argus calibration, not a
   universal C1 mounting. Confirm them on the actual robot. Fill measured
   geometry and device path; leave `commissioned` false until checks below pass.
   The map can run from this profile while driving remains disabled. Optional
   `map_port` selects the ESP32 USB device and `wall_gap` sets the bounded front
   stop clearance; neither enables roaming by itself.
   Add `--roam-config .state/roam.json` to the existing bridge's ExecStart, keeping
   `--serial /dev/ttyS0 --no-phone-preview --manual-guard`. The optional drop-in
   template is `systemd/argus-bridge-roam.conf`. Boot never starts moving.
6. With wheels raised, check both forward and in-place left/right direction
   using short supervised sessions. Check phone Stop, phone lock and dropped
   lidar/control link. Confirm no automatic restart. On the floor, use a short
   low-speed approach to a large upright box with Stop ready and ample space;
   measure the stopped gap. Stop and retune if the margin is inadequate.
   The ordinary command-line `--trial` mode is limited to 20 seconds and 12% wheel
   commands for that first supervised floor check; pass `--cruise 12 --turn 12`
   or lower. It does not mark the profile commissioned or enable the phone
   roaming Start by itself. A private `trial_enabled: true` with seconds <=20,
   `continuous: false`, cruise/slow/turn <=12 enables a phone-launched trial.
   Check a moving curve as well as a pivot with Stop in hand.
7. After those physical checks, set `commissioned: true`, restart the bridge,
   press Stop, then **START LIDAR ROAMING** for a bounded supervised room test.
   Validate several different walls/corners and a placed object, then extend
   duration. Only then consider `continuous: true` while supervising. The
   14 November 60-second CLI drive passed without contact, but the subsequent
   phone no-duration-limit attempt stopped early because its control session
   ended. Resolve that stop before claiming sustained phone roaming.

## Outdoor showcase

Test in the actual lighting and on the actual level floor before the demo. The
manufacturer rates ambient-light resistance to 40,000 lux; this is not a promise
of reliable ranging under every sunlight condition. Missing coverage stops the
run. Prefer shade, large upright obstacles, slow speed and short supervised runs.
Keep the phone page open and Stop reachable. Floor tape does not constrain this
controller: an open arena needs an operator to stop/reset it at the marked line.
Upright barriers crossing lidar height can provide detectable boundaries.

The horizontal scanner does not establish clearance below its plane or detect
steps/drop-offs. It is not suitable for running loose among moving people, near
roads/steps, or unattended. This mode does not use the camera guard for low
objects; that remains a separate assisted-manual prototype.

## Verification status

For repeatable tuning, run these commands from the `argus_avoidance`
directory. Capture reads the existing Pi bridge and can run while a
supervised trial is started normally. Replay runs the roaming controller
against that sequence without sending wheel commands.

```sh
python3 -m argus_avoidance.replay capture .state/wall-pass.jsonl --seconds 15
python3 -m argus_avoidance.replay replay .state/wall-pass.jsonl --profile .state/roam.json
```

Keep raw scans and the site profile local. Replay checks decisions against
the recorded trajectory. Use the simulator to test how different commands
change a trajectory, and a physical pass to verify actual wheel clearance.

```sh
python3 -m argus_avoidance.wall_trial_sim --seconds 25 --seam 0.08
```

The simulation reports where the wheel commands change along a synthetic
box row. Its wheel track and command-to-speed gain are adjustable assumptions.
For a single row pass, pair `--follow-wall` with `--finish-at-wall-end`, or
set `"finish_at_wall_end": true` in the phone profile. This option finishes
when three fresh scans show the tracked wall ending beside the robot.
For a longer supervised pass use a cruise setting of 15% or below and a
bounded trial of up to 20 seconds.

For a 35% peak trial with front stopping and row-end finishing, use
`cruise: 35`, `slow: 12`, `turn: 12`, `seconds: 10`, `stop_ahead: true`
and `finish_at_wall_end: true` in the private wall-follow profile. The
controller limits speed when alignment or clearance is tight. The wheel
speed difference for steering stays capped by the slow setting.

```sh
python3 -m argus_avoidance.wall_trial_sim --seconds 10 --seam 0.08 --cruise 35 \
    --finish-at-wall-end --start-side-gap 0.18 --tire-width 0.0254
```

The simulator reports the circle clearance and a separate projected clearance
at the axle's outer tire edge. The latter uses the supplied tire width and an
assumed wheel track. It does not measure the installed wheel position.
The roaming controller now targets 8 cm outside the modeled body circle
while tracking a fitted wall, with a 7 cm side clearance floor for that wall.
If the tracked wall crosses the forward corridor, the controller can align
at low speed after checking its path against every range return. Separate
obstacles and obstacles within the swept footprint still stop the pass.

An optional low-speed trial uses a smaller buffer only for returns that
match a well-aligned side wall. Other returns keep the full footprint
check, and the normal clearance is required to start or pivot. The CLI
takes `--close-wall-radius` and the phone profile takes
`close_wall_radius_m` alongside the wall-end option. For hardware, use a
radius verified against the full rigid outline and a measured stopping
margin. A close-wall trial can use 35% cruise during its initial clear
approach, with up to 18% slow speed. The fast window remains three seconds,
or ten with front stopping enabled. The close tracking speed tapers to
13% at the tightest part of the pass when the slow setting allows it.
The pass can run up to 30 seconds when configured to finish at the wall
end. The shorter fast window still applies within that pass. Distant
returns keep their obstacle checks, but only local returns can tighten
the tracked wall distance used for the swept path.

This simulation uses assumed dimensions and starts about 3.8 cm from the
outer tire:

```sh
python3 -m argus_avoidance.wall_trial_sim --seconds 20 --cruise 35 --slow 18 \
    --track 0.3254 --seam 0.08 --row-end 0.90 --start-side-gap 0.063 \
    --finish-at-wall-end --close-wall-radius 0.1854
```

The earlier C1 laptop test passed identity, health and three seconds of live
ranging. Later Pi and bounded loaded trials established C1 scans, forward motion,
turns and curves in the cramped room. A corrected-heading phone trial avoided
a marker bag without contact; a separate 60-second supervised CLI run completed
with no contact and final Stop/zero. The actual closest body gap and stopping
distance were not measured. A no-duration-limit indoor phone attempt ended
early with a control-session stop of unknown cause. Source now
also checks arc path selection, wall stop, stale/unknown scans, swept-footprint
hazards, phone Stop, turn timeout, raw-angle conversion and separate phone
request routing. Test results and installation status are recorded in
`progress/2026-11-14-lidar-roaming.md`. Source, simulations and a compiled
target do not establish close-wall physical validation or unattended roaming.

Source: [SLAMTEC C1 specification](https://www.slamtec.com/en/c1/spec).
