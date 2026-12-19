# Argus V1: prototype build plan and bill of materials

## 19 December V3 simulation follow-up

The [V3 report](navigation-v3/RESULTS.md) separates simulated brush width from body clearance. The 38 and 44 cm widths are hypotheses. Before changing the hardware record, measure actual brush reach and pickup on the assembled robot. All physical validation items below remain open.

## 19 December navigation update

The [Navigation V2 prototype](navigation-v2/README.md) implements the reactive approach in simulation. See the [classroom observations](progress/2026-12-18-classroom.md) and [offline verification](progress/2026-12-19-navigation-v2.md). The physical navigation and obstacle-stop tasks below remain open. The original December 17 plan follows.

## 17 December printable hardware checkpoint

[V1 PLA development plate registry](V1-PRINT-REGISTRY.md) records a 48-piece digitally checked prototype plate and alternatives for staged printing. CAD/STL/3MF were exported in the session, not installed or physically tested. Next gates: coupon fit, loaded clearance correction, actual fan and duct dimensions, bin/filter envelope, secure hardware/thermal review and safe test plan. Do not mark any P0 hardware task complete from CAD checks alone. Preserve N20 mounts and FLOW32 where physically suitable; no new rear underside parts.

Updated 2026-12-17 (Asia/Taipei). Target: supervised, untethered, autonomous floor cleaning by 2026-12-31. This is a planning checkpoint, not a hardware test, purchase receipt or deployment.

## Evidence and scope

- [16 December field report](progress/2026-12-16-navigation.md): 88/88 and 241/241 complete sweeps; both trials stopped before the right pivot. 239 Python tests and board builds were reported; only Pi code was deployed. Short face failed wall fit; wider board reached the clearance gate. Pose error versus slip remains unmeasured. ESP32 watchdog reset remains unexplained.
- [Project status](PROJECT-STATUS.md), [physical build archive](../knowledge/CURRENT_BUILD_STATE.md), [22 November review](../knowledge/updates/2026-11-22-context-refresh.md), [board architecture](../handbook/01_HOW_IT_WORKS.md), [current code](https://github.com/minesoil/Argus_Vac_Main_Code).
- Current Pi: Orange Pi 5, Ubuntu 22.04 ARM64/ROS 2 Humble. Existing Python controller reads C1 directly; ROS preview is not commissioned motor control. Current phone website and command arbitration are on ESP32, with GPIO Pi bridge and Mega drive. Retain this as rollback.
- Earlier physical records conflict on wheel diameter, gear ratio and brush motor names. Measure rather than infer; use 370 mm tire span, C1 +80 mm forward and 7.5 degree heading only as latest profile estimates. October record states 300 mm circular acrylic, 3 mm thickness; later reported three decks. No current physical inventory or local AGENTS.md access.

## Bill of materials

**Later Dec 17 revision:** [low-cost printable vacuum design and purchase list](V1-PRINTABLE-VACUUM.md) is authoritative for cleaning-system procurement. Print the bin, nozzle, duct, filter cassette, plenum, cradles and adjustable mounts using school resources; do not buy commercial bins or custom metal brackets. Latest revision: reuse the owned San Ace 40. Target NT$420 for cleaning and bumper parts, NT$359 for Wi-Fi and extension, total NT$779 before shipping; allow NT$700–1,000 after checking school stock. Drivers, protection or fan replacement are conditional and excluded. Cliff sensors and other stretch items are not in this V1 cart; restrict tests to a supervised stair-free closed area. These are planning targets, not checkout quotes. The table below retains original component IDs; its initial budget is superseded for cleaning parts.

Status: have = documented/reported present, not necessarily tested; check = inspect stock/specification before ordering; buy = proposed, not ordered. Prices are rough NT$ allowances for planning only, not live quotes. Do not duplicate existing stock. For electrical changes use qualified adult supervision, manufacturer ratings and protected assemblies; do not increase fuse size or alter battery protection based on this list.

| ID | Part / specification | Qty | Status | Budget NT$ | Gate |
| --- | --- | ---: | --- | ---: | --- |
| H01 | Orange Pi 5, reported 8 GB; boot storage and cooling | 1 set | Have | 0 | verify image, free USB ports, cooling |
| H02 | Arduino Mega 2560 and existing terminal shield | 1 | Have | 0 | identify installed firmware |
| H03 | ESP32 and existing GPIO/serial harness | 1 | Have | 0 | preserve working fallback |
| H04 | RPLIDAR C1 and CP2102 interface | 1 set | Have | 0 | stable scan stream, strain relief |
| H05 | USB UVC camera, existing mount | 1 | Have | 0 | enumerate actual formats/FPS |
| H06 | NEMA 17 drive motors, reported 1.7 A | 2 | Have | 0 | identify model, gear ratio, rated driver |
| H07 | TB6600 drive boards | 2 | Have | 0 | exact variant and installed configuration |
| H08 | Drive wheels, hubs/shafts, front caster | 2 + 1 | Have | 0 | measure loaded wheel size and track |
| H09 | Acrylic plates, standoffs, fasteners, mounts | 3 decks reported | Have | 0 | check flex, secure every component |
| H10 | Existing M12 3 Ah pack/adapter, protected distribution, cutoff/fuse, DC converter, Pi power bank | 1 set | Have/check | 0 | adult-assisted electrical inspection; actual ratings and fuse unverified |
| H11 | N20 12 V side brush motors and printed mounts | 2 reported | Have/check | 0 | verify label (older N12 reference), brush fit and load |
| H12 | San Ace 40 axial fan and old drive hardware | 1 fan owned | Have/check | 0 | exact label, driver and filtered pickup unverified |
| B01 | Cudy WU650 AC650 v1.0 USB Wi-Fi, expected RTL8811CU | 1 | Buy conditional | 280–350 | confirm revision and delivery; AP test on Pi |
| B02 | Short USB 2.0 extension, strain relief | 1 | Buy/check | 50–100 | mount clear of motor wiring and C1 |
| B03 | Enclosed, rated low-voltage centrifugal suction blower with published pressure/flow/current data | 1 | Select after fit/power review | 350–800 | no purchase until dimensions, filter pressure loss and available current checked |
| B04 | Compatible blower control module, if required by blower | 1 | Check/buy | 100–250 | match vendor rating and control interface |
| B05 | Removable dust bin, filter media, seals, washable prefilter if suitable | 1 set | Buy/check | 150–350 | sealed air path, serviceable filter |
| B06 | Printed nozzle/duct, flexible skirt, mounting hardware | 1 set | Fabricate/check | 100–250 | dimensions measured; guarded intake |
| B07 | Side brush heads | 2 | Check/buy | 60–150 | confirm existing stock and hub |
| B08 | Rated dual DC brush driver (TB6612FNG candidate only if measured motor current/voltage fit) | 1 | Check/buy | 70–150 | validate each motor's rated/stall current; use suitable alternative if needed |
| B09 | Bumper switches and compliant bumper material | 2–3 | Buy/check | 80–180 | low obstacle backup, independent stop path |
| B10 | Downward cliff sensing modules | 2–3 | Buy/check | 100–250 | validate floor response; exclude stairs until proven |
| B11 | Physical motor stop hardware, secure connectors and cable management | 1 set | Check/buy | 150–350 | qualified adult review; preserve current protection |
| B12 | Main roller 100–150 mm, compatible bearings/coupler, guarded enclosure | 1 set | V1 stretch | 150–350 | optional for hard-floor suction prototype |
| B13 | JGA25-370 geared motor and matched controller | 1 set | V1 stretch | 250–550 | select only after roller load, shaft, speed and current requirements measured |
| B14 | Optional wheel encoder/IMU or improved camera | TBD | Defer | TBD | evidence of need first |

Original (superseded) procurement allowance B01–B11 = NT$1,490–3,180 before shipping; roller stretch B12–B13 adds NT$400–900. Recalculate if parts are already owned. No seller, availability, actual delivery or exact blower/driver compatibility verified today. Budget does not authorize purchases.

## Implementation checklist

### P0 — safety and baseline (Dec 17–18)
- [ ] Inventory and photograph current assemblies; record exact labels, wheel dimensions, full footprint including tires/brushes, C1 offset, clearance, power rail ratings and available USB ports.
- [ ] With qualified adult supervision, inspect battery protection, wiring, secure mounts and physical motor stop; confirm actual fuse and power budget before adding any load. Do not bypass protection.
- [ ] Identify installed Mega firmware and verify independent timeout/stop; retain ESP32 rollback and known working profile. Back up Pi and capture service state.
- [ ] Confirm stopped boot, phone stop, disconnect, stale sensor and command-loss behavior in stationary checks. No automatic restart after fault.

### P0 — simple reactive coverage and obstacle detection (Dec 18–23)
- [ ] Prioritize Justin's Dec 16 room-coverage goal over precise corner maneuvers. Implement a small, inspectable state machine in a separate candidate profile: stopped, forward exploration, edge follow when appropriate, choose verified alternate direction, fault stop. Use fresh local clearance across the full measured footprint; never force a turn or override uncertain clearance. Preserve command leases, independent stopping and previous controller rollback.
- [ ] Make global mapping/pose estimation optional for initial movement; track coverage independently with overhead observation or coarse measured pose estimates. Compare against the old controller using the same bounded room and time. Record actual reachable area, repeats and stops; reactive roaming does not guarantee complete coverage.
- [ ] Defer precise corner geometry and full SLAM/Nav2 migration until simple coverage is proven inadequate. Keep Dec 16 trials as regression evidence rather than a required exact maneuver.
- [ ] Capture repeatable stationary scans with measured targets; record raw and binned scan, freshness, valid samples, angle and timestamps.
- [ ] Measure pose error against independent straight/turn ground truth; quantify slip and calibration uncertainty.
- [ ] Replay both Dec 16 failures; compare short-face extraction and clearance geometry without relaxing safety thresholds. Preserve logs and regression tests.
- [ ] Compare simple clearance-aware exploration with current wall-following; stop when no verified route, choose another verified route rather than forcing a square corner.
- [ ] Only after V1 or clear evidence of need, evaluate SLAM Toolbox/Nav2 with actual C1 driver, transforms and credible odometry. No dependency on SLAM for initial reactive navigation.
- [ ] Track cleaned footprint, reachable coverage, repeat passes, collisions and intervention count. Unknown areas remain unknown, not cleaned.
- [ ] Check camera actual frame formats and calibration; record limitations of floor appearance detector (not classifier/range sensor).
- [ ] Verify obstacle detection and latched stop for low objects, dark/similar objects, stale camera/scan, blocked path; start with stationary checks and progress only under adult-supervised controlled testing. Bumper and cliff protections are additional layers. No stairs, pets or bystanders in test area.
- [ ] Record repeatable physical results rather than only unit-test totals.

### P0 — modular printed cleaning assembly (Dec 17–26, parallel)
- [ ] Follow [printable vacuum specification](V1-PRINTABLE-VACUUM.md): inventory school stock and measure chassis, actual filter and existing San Ace 40; make cardboard envelopes and small tolerance coupons first.
- [ ] Design parametric CAD with separate adjustable nozzle, duct, removable bin, filter cassette, clean-air plenum, blower adapter, slotted rails, positive latches and mechanical secondary retention. Do not rely on rigid snap-fit alone on acrylic.
- [ ] Validate unpowered fit; revise dimensions, export source CAD and individual STLs, check slicer and print in stages. Do not claim exact fit without physical checks.
- [ ] Make suction-only hard-floor pickup and existing side brushes V1 scope; roller/roller motor and upgraded camera deferred.
- [ ] Resolve newly reported front ~20 mm / rear nearly zero clearance first; identify lowest part, measure all corners, axle/caster geometry, correct rubbing/pitch, recheck footprint and LiDAR pose. Supersedes old ~51 mm clearance estimate. No final suction CAD before fit check.
- [ ] Measure intake and usable space (older 85 x 45 mm intake is an unverified working estimate); design sealed nozzle, bin/filter upstream of blower, clean-air exhaust away from floor and sensor.
- [ ] Identify existing San Ace 40 model and verify filtered pickup under supervised conditions; only consider a replacement blower if it fails. Obtain qualified adult review of electrical compatibility before energizing.
- [ ] Print fit-check ducts/bin and secure serviceable filter; avoid exposed moving parts; no loose wiring near brushes.
- [ ] Verify side brush motor labels, mounts, direction, driver match and guarded operation; evaluate main roller only after basic pickup works.
- [ ] With qualified adult supervision, verify electrical load/thermal stability and stopped behavior under combined loads; do not increase fuse to solve overload.
- [ ] Measure pickup using a small known mass of ordinary dry crumbs on hard floor (no fine hazardous dust/liquids); record before/after debris, passes, filter condition and failures.

### P1 — Wi-Fi and local Pi control (Dec 19–26, not a blocker if ESP32 works)
- [ ] Order B01 only after confirming v1.0/revision, actual chipset and checkout estimate; earlier NT$288 recommendation is not a verified current price.
- [ ] Record kernel, USB ID (expected 0bda:c811, not guaranteed), bound driver and supported interface modes. Verify both AP and station separately with motor power off; do not assume simultaneous AP+STA.
- [ ] Test reboot/reconnect, local camera throughput, latency, dropout, interference and range. Earlier indoor 15–20 m is a test target, not a guarantee; nano antenna may limit it.
- [ ] Reuse current HTML/CSS/JS where practical; FastAPI + WebSockets candidate for Pi-side UI/API, NetworkManager for networking, systemd for services, existing camera service/µStreamer for first video, pySerial or current bridge for serial, ROS bridge only where needed. Preserve exclusive drive ownership, session/epoch/sequence checks, stop latch, speed bounds and watchdogs.
- [ ] First migrate read-only UI with ESP32 still authoritative; then verify direct Pi–Mega USB serial compatibility and independent Mega watchdog before any cutover. Existing GPIO ESP32 bridge is not direct Mega control. Keep rollback until parity physically proven.
- [ ] Camera: start 640x480 at confirmed FPS, then benchmark 720p30 and optional 720p60 if supported by camera. Measure actual FPS/latency/CPU/USB/network load, not advertised link speed. Consider hardware H.264/WebRTC after baseline; 60 FPS and <150 ms are aspirations, not proven.
- [ ] Local hotspot offline UI and home-router client mode separately; keep actual credentials private.

### P0 — integrated V1 release (Dec 27–31)
- [ ] Repeat controlled supervised run with safety checks; record no-contact, stop/dropout, coverage and pickup metrics.
- [ ] Target 3 repeatable supervised 5-minute hard-floor runs, no unintended motion/collision, measured debris pickup and logged coverage in a closed test area. Proposed thresholds: at least 70% of reachable test area and 70% of standardized crumb mass, report actual values; no claim of full-home cleaning.
- [ ] Record measured runtime, power/thermal observations and faults, and remaining issues; publish video/demo and versioned reproducible setup with no private footage/credentials.
- [ ] Dec 30–31 reserve for fixes; if gates fail, document partial prototype rather than mark commissioned or relax safeguards.

### P2 — after V1
- [ ] Private remote monitoring via Tailscale first (read-only camera/health/map, explicit access controls and revocation). Internet mode needs home Wi-Fi; offline AP remains separate.
- [ ] Browser login via Cloudflare Tunnel + Access if warranted; private authenticated Pi backend, HTTPS, no public raw ROS, motor, camera or SSH endpoints; no router port forwarding.
- [ ] GitHub Pages remains public static documentation, not backend/auth or secret storage. Private dashboard and public documentation separated.
- [ ] Remote movement is out of V1; only consider supervised testing after local physical safety, independent stop, connection-loss handling, authorization and privacy are verified. No unsupervised internet driving.
- [ ] Main roller/rugs, encoders/IMU, full SLAM/Nav2 migration, docking, persistent maps, scheduling and polished UI are stretch/future depending on evidence.

## Reference links

- [Cudy WU650 v1 product](https://www.cudy.com/en-nordic/products/wu650-1-0), [v1 driver downloads](https://www.cudy.com/pages/download-center/wu650-1-0), [v2 downloads](https://www.cudy.com/pages/download-center/wu650-2-0). Product family support does not establish installed kernel AP support.
- [Tailscale private web server](https://tailscale.com/docs/solutions/host-private-server-docker), [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/self-hosted-public-app/).
- Today’s decisions: Pi-hosted UI, Wi-Fi purchase candidate, optional 60 FPS, remote login as future work; none implemented or tested on robot today.
- Local agent instructions: Justin reports a newer local orchestrator/executor/reviewer arrangement; exact mode definitions unavailable. Archived AGENTS.md is historical. This checklist is not a multi-agent review or hardware verification.
