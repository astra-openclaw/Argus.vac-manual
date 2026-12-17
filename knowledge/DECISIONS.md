# Argus Vac decisions and chronology

> **Archived notes.** Links into `updates/`, `text/`, `objects/`, `plans/` and `../workspace/` point to private working files that were not published with this manual, so many of them do not open here. Current documents are listed in [DOCUMENTS.md](../DOCUMENTS.md).

2026-12-17 scope revision: Justin confirms room coverage rather than exact corner execution as the objective. Prefer simple reactive exploration with verified clearance and fault stops; defer complex mapping. Use school 3D printing for adjustable modular suction-only hardware and retain side brushes, with roller deferred. See [printable vacuum](../robot_control/V1-PRINTABLE-VACUUM.md) and updated [task register](../robot_control/V1-BUILD-PLAN.md). No physical fit or electrical compatibility verified.

2026-12-17 planning checkpoint: adopt the [V1 build plan and BOM](../robot_control/V1-BUILD-PLAN.md) as the current task register. Prioritize measured navigation and actual debris pickup; preserve the ESP32 control path as rollback, plan Pi-hosted UI and conditional Cudy WU650 v1.0 purchase, defer internet login and remote operation. No hardware test, purchase or deployment verified. Historical records below retain their dates.

2026-11-22 source reconciliation: use the calibrated raw 7.5° heading and the
later 14 November loaded trials in place of older 90°/pending-drive summaries.
Keep the normal systemd phone profile capped at 20 seconds and 12%; the
separate no-duration-limit room profile was tested only briefly before a
control-session stop. Do not claim unlimited roaming commissioned. Justin
chooses automation for his next 2–3 hours of project work; the December 31
prototype date in Drive is a target. Record 21 November N20 side-brush parts
as printed/motors fitted, with no operational test. Source:
[22 November review](updates/2026-11-22-context-refresh.md).

2026-11-14 heading correction: use raw C1 front 7.5° from a direct front
marker-bag target, superseding 90°. Treat older no-contact curves as motion
checks only, not validated obstacle-direction checks. Keep `commissioned` and
`continuous` false. Enable only a phone-launched 20-second, 12% supervised
trial with `wall_gap=0.25` for corrected-direction commissioning. Motor power
OFF during final 951472-byte app flash, which passed hash verification.

2026-11-14 evening: keep the private roaming profile uncommissioned and
continuous mode disabled after two eight-second loaded checks. Use
`--wall-gap 0.20` only for a bounded supervised trial; its coupled side-steer
threshold is 0.14 m beyond the inflated footprint. Justin observed a smooth
curve without contact but estimated ~35 cm to a marker bag, so close-wall
cleaning and stopping distance are not validated. Final phone map image was
hash-verified; motor power switched OFF afterward. Systemd bridge unit is
enabled but inactive; manual bridge currently provides control and scans.

2026-11-14 about 21:11 Asia/Taipei — Recovery succeeds: ESP32 app 950160 bytes
at `0x10000`, flash hash verified, hard reset. Justin confirms restored phone
live map, reports slight lag and requests a more technical UI. Original Pi
profile restored; systemd service inactive after clean stop, manual
unprivileged bridge PID 16802 running the exact service command. State
stopped/zero and sweep has 72 bins. Stationary preview at revised geometry
reports fresh 72 bins/1.115 m forward clearance/forward decision without a motor
command. Supersede incomplete-app/phone-outage condition; do not equate manual
process recovery with systemd running, or preview decisions with a floor test.
Latest motor-power confirmation OFF, profile uncommissioned.
[Dated recovery](updates/2026-11-14-arc-map-flash-interruption.md).

2026-11-14 later ESP32 recovery checkpoint — Justin confirms motor power OFF.
Keep it OFF while recovering the application after the flash failed at 2.7%
following sector erase amid a CH340/bridge-service clash. Phone controller is
unavailable; private pre-write flash backup retained privately. Do not mark
deployment complete. Smooth arcs/`--wall-gap` have 133 Pi tests passing twice,
host/browser checks and a 950160-byte target compile; Pi map-hub is installed.
Use radius 0.15 m and approximate lidar x=+0.08 m/y=0 with `commissioned=false`.
Continuous/outdoor/close-wall physical validation remains pending.
[Dated evidence](updates/2026-11-14-arc-map-flash-interruption.md).

2026-11-14 geometry correction: use Justin's 30 cm diameter and approximate
8 cm forward C1 scan-center offset as working dimensions. Update Pi private
profile to radius 0.15 m and sensor_x +0.08 m, leaving `commissioned: false`
through dinner. Supersedes zero-offset/0.23 m placeholder and the hypothetical
+0.16 m blocked preview. No further motion commanded.

2026-11-14 dinner pause: stop physical trials and leave continuous mode
disabled until C1 scan-center offset and robot turning radius are measured.
The last ESP32 state was stopped with zero outputs. Justin was asked to turn
motor power OFF; confirmation is pending. His 6 cm estimate is housing-rear to
wheel-midpoint, not the scan-center offset.

2026-11-14 later commissioning decision: retain Stop/pivot in tight clearance,
add gentle moving steering only with an open forward path, and keep the private
roaming profile uncommissioned until sustained floor behavior and geometry are
checked. Justin directly observed a contact-free loaded right turn then forward
motion; 120 Pi Python tests pass. Continuous and outdoor runs remain pending.
[Evidence](updates/2026-11-14-lidar-floor-commissioning.md).

2026-11-14: Justin requests C1 autonomous obstacle avoidance tonight and an outdoor showcase tomorrow. Outdoor area may be open, marked with floor tape only; lidar does not see floor tape, so plan supervised runs with Stop available. Justin confirms motor power OFF and Pi/lidar/Ethernet connected; laptop network sharing must be toggled off/on after laptop restart. Pi is reachable but SSH authentication remains unresolved. Lidar roaming prototype implemented and 114 Python, C++ host, browser and ESP32 dummy-config target checks pass; source published commit 6bd87628f51f2fd9345c1af18892e6f21554da92. It is not installed, scanner runner is not live-tested, and robot motion/braking and outdoor coverage remain unverified. See workspace/robot_control/progress/2026-11-14-lidar-roaming.md.


2026-11-14 verified laptop bench test: CP2102 on COM3; C1 identity responds at 460800 8N1 (model 0x41, firmware 1.02). Health status/error both zero before and after a bounded three-second scan. Received 4584 valid nodes, including 4153 positive nonzero-quality ranges at 138.5–3376 mm. STOP sent, subsequent idle stream zero bytes, port closed. Short live ranging passes; sustained power, calibrated accuracy, scan-rate stability, physical standstill and Pi/ROS integration remain unverified. Supersedes earlier unknown communication/function; no robot drive commanded. Evidence: updates/2026-11-14-c1-laptop-bench-test.md.


2026-11-14 follow-up: Justin reports finishing the C1-to-USB-TTL wiring and wants to connect it to his laptop. Interpreted his wording in the context of the CP2102 discussion; exact terminations/soldering, pin mapping, supply capability and working lidar remain unverified. This supersedes wiring-not-yet-reported only. A read-only Windows baseline shows COM13/COM14 Bluetooth and USB Serial Device COM15; none identified as this CP2102. No serial command, scan or motor operation performed.


2026-11-14 — Record Justin's arrived five-pin CP2102 USB-to-TTL module and C1
red/yellow/green/black wires in a user-described JST-XH connector. Supersede
November 7 order-pending only. Keep exact module/connector, electrical checks,
physical wiring, fault diagnosis and working lidar unverified; no hardware
operation performed. [Direct evidence](updates/2026-11-14-cp2102-arrival.md).

2026-11-10 — While Justin is at school without Argus, prepare
`workspace/argus-handbook`: recovered Pi command ledger, relevant source files,
human reproduction steps and beginner Linux/ROS explanations. Clearly distinguish
exact recorded commands from reconstructed recipes and unknown earlier setup.
Publish only reviewed project material; raw private logs, authentication,
private config and credential-containing binaries remain excluded. GitHub
publication completed in f8af59b with fallback refresh3f4c25f. The handbook
packages93 files including74 reviewed source files; offline tests/compile,
dashboard checks, copied hashes and authored links pass. No robot access used.
[Request and evidence](updates/2026-11-10-assisted-checkpoint-and-handbook.md).

2026-11-10 recovered November 9 checkpoint — Correct stale not-installed and
93-test summaries: assisted-manual Pi/ESP32 code was installed; 103 Pi/local
tests and final flash hash verification passed. Real phone blocked-drive
refusal/warning passed, and paper-surface preview became CLEAR. Leave actual
held-joystick object stop and physical braking pending; do not extend those
observations into obstacle-performance claims. Latest ESP USB was Pi-connected
for programming, and post-update bank restoration is unconfirmed. Preserve the
November 9 date of the last motor-OFF statement; no hardware check today.

2026-11-09 checkpoint — After framing and reduced-forward tight-turn changes
(93 Pi checks pass), user reports sharper but incomplete corner tracking and
delegates when to end tape tests. Stop tape tuning here; next work is stationary
camera obstacle preview for assisted manual warning/braking. Preserve stopped
outputs and disclose incomplete corner/untethered and manual-guard validation.

2026-11-09 — Justin keeps the sharp 45° tape corner, overlaps joins, and confirms
camera/caster mounting cannot be tilted independently. Use software framing
tests rather than assume a remount. He restates primary goal as assisted manual
driving: camera warns and stops on detected obstacles, rather than automatic
detours. Manual obstacle protection remains unimplemented.

2026-11-09 commissioning — Phone Start/Stop and phone-lock stop pass motors-off;
restore bank-powered ESP with GPIO control; reboot services autostart; user
confirms raised-wheel forward/Stop, supported by live AUTO23/27 then zero state.
Untethered floor result pending. These supersede software-only completion.

2026-11-09 — Resume commissioning after reconnection: identify ESP by MAC,
run 88 tests on actual Pi, hash-verify phone Start upload, restart GPIO bridge.
No new physical movement; real phone tests await user/tape setup. Supersedes
the previously disconnected/upload-pending handoff.

2026-11-09 — Justin explicitly requests historical chats/docs/images in the public
dashboard. Publish sanitized project copies with dates, source identity and an
omission manifest; preserve immutable local originals. Historical instructions
remain reference material. Import commit d230ad62add6f2432dd276a3d44c27950b3e555f.

2026-11-09 — Justin requests a less AI-looking dashboard. Prefer a restrained,
practical notebook style with direct labels over slogans and decorative cards.
Implemented and published as 1a1a2a979606716be0a5a10cf918dcbb13a72e72.

2026-11-09 — Replace the Onshape guide at the GitHub Pages root with the Argus
file dashboard, per Justin. Preserve old content in Git history. Auto-discover
new files and label generic explanations and dated milestone snapshots.

2026-11-09 — Justin requests GitHub records for code and documentation and
selects minesoil/Argus.vac-manual. Exclude credentials and private raw archives.
After the tape demo, prioritize camera obstacle warning/stop; steering detours
require verified clearance. Phone Start local tests pass, installation incomplete
because Ethernet is unavailable. See workspace/robot_control/PROJECT-STATUS.md.

Dates below describe the evidence, not a guarantee of physical implementation.

| Date / period | Change or milestone | How to interpret it |
|---|---|---|
| February–May 2026 | Early Arduino/AIVac material; circular Raspberry Pi 4, Pi camera and RPLIDAR A1 concepts. | Historical designs and budgets; superseded hardware concepts. |
| May 2026 | AIVac build specification, CAD modules, material-cost document and component order. | Preserve original dimensions/costs as dated plans; later revisions differ. |
| June 2026 | ArgusVac Roboflow model training notifications. | Provider-reported training metrics; no claim of current deployment or real-world accuracy. |
| July 2026 | Portfolio/FRC/science-fair/vacuum presentations describe the evolving project. | Mixed-topic documents preserved whole because they contain project history. |
| August 2026 | Obsidian manuals, Fritzing wiring, legacy letter protocol and MediaPipe detector development. | Historical implementation branch; retain for troubleshooting and perception work. |
| 2026-08-25 | 10 A fuse / 12 AWG inline-holder preference; native 640×480 inference; decimal versioning. | Preserve dated preference and supporting benchmarks. |
| 2026-08-29 | Dead Mega pin 2 reported; historical left A4988 pins moved to STEP 5 / DIR 6. | Applies to that wiring branch; physical condition was not rechecked during collection. |
| 2026-09-27 | NEMAs moved beneath chassis, camera/lidar mounted, most parts arrived, power-tool battery adapter pending. | Latest physical-status update in the vault; supersedes earlier missing-parts lists and between-plate motor mounting. |
| 2026-09-30 onward | ROS 2/Gazebo workstation setup and GUI driving/navigation. | Desktop simulation development, separate from commissioning the robot. |
| 2026-10-03 | A4988 bench diagnostics and low-speed/noise work; low resistance at MS1 remains unresolved. | Historical A4988 work. Keep its firmware and pin assignments separate from TB6600 code. |
| 2026-10-05 | Wheel shaft variants; final recorded direct-hex/M3/40 mm/uniform-13 mm geometry. | CAD geometry checks reported; physical strength and fit remain open. |
| 2026-10-07–08 | User confirms two TB6600s, two NEMA 17s, 70 mm wheels; 16×12 m world, 1.5 m/s simulation; RobotLab designer and separate hardware package. | Supersedes A4988 as the stated current drive design and old 6 cm bench-wheel assumptions. |
| 2026-10-10 | Barebones TB6600/current-pot discussion; user says motor rating is 1.7 A. | Exact driver variant remains unidentified in text; do not assume the optocoupled module used by the generated hardware guide. |
| 2026-10-10 | This archive compiled, deduplicated and verified. | Snapshot and retrieval infrastructure; no new robot validation implied. |
| 2026-10-13 | Justin requests CAD matching his current physical robot and offers photos from requested angles. [Direct-message evidence](CAD_RECONSTRUCTION.md). | Sets the reconstruction objective; does not supersede confirmed hardware facts. Current photos and scale measurements are pending, and existing CAD estimates are unverified. |
| 2026-10-13, later update | Justin supplies current build stage, Library photos, M12 3 Ah adapter identity, 300 × 300 × 10 mm plates and three triangularly arranged 60–70 mm spacers; requests a completed wiring version and identifies slipping, balance and space issues. [Direct evidence](updates/2026-10-13-current-build-user.md). | Supersedes adapter-pending and installed-computer/cleaning assumptions, and generated chassis/spacer dimensions. C1 is on the detached lid; Orange Pi 5, San Ace/N12 motors and their drivers are uninstalled. Exact models, coordinates and electrical commissioning remain unverified. |
| 2026-10-13, latest correction | Justin corrects acrylic thickness to **3 mm**: “wait nvm the board is 3 mm!!”. [Direct correction](updates/2026-10-13-plate-thickness-correction.md). | Supersedes his earlier10mm statement and reconfirmation. Photos show circular plates;300 ×300 mm describes stated bounds. Exact spacer length remains60–70 mm. |
| 2026-10-13, draft delivery | Saved an editable [current robot draft](../workspace/designs/argus-as-built-v1.json) and [completed-layout proposal](../workspace/designs/argus-complete-layout-v1.json), using seven archived photos and the 3 mm correction. Workshop default now opens the current draft; the original is preserved as [legacy-layout-estimate.json](../workspace/designs/legacy-layout-estimate.json) and in revision history. | Resolves draft generation and delivery. Layout exports and software checks are recorded in the [export notes](../workspace/exports/cad-reconstruction-v1/README.md); exact reconstruction, physical fit, measured balance and terminal wiring remain unverified. |
| 2026-11-07 | Justin requests a basic obstacle-avoidance plan first, implementation later, targeting physical Argus with simulator testing first. [Direct evidence](updates/2026-11-07-obstacle-avoidance-request.md). | Confirms work sequence and target only. The [LiDAR stop-and-turn proposal](plans/2026-11-07-basic-obstacle-avoidance.md) remains an assistant proposal; no existing hardware fact is superseded and no deployment or physical validation is established. |
| 2026-11-07, physical follow-up | Justin confirms the lidar lid still is not fitted, primarily because excess wiring makes the assembly too tall for the current spacers. [Direct evidence](updates/2026-11-07-lidar-lid-wiring-clearance.md). | Reconfirms October's detached-lid state and adds its cause; supersedes any assumption of later lid installation. No new dimensions or other installation changes confirmed. Resolve physical clearance and installed lidar pose before physical avoidance trials; simulator work can proceed. |
| 2026-11-07, latest fit/control update | Justin says the lid now fits and asks to continue; confirms current manual Wi-Fi → ESP32 → Mega control, intentionally removed simulator, and a later Orange Pi/Ethernet/SSH/VS Code idea. [Direct evidence](updates/2026-11-07-lid-fits-and-control-path.md). | Supersedes the same-day fit blocker and uncertainty about the manual route. Does not establish fastening, changed dimensions, protocol, installed Pi or physical avoidance. Small local simulation replaces reliance on the removed environment for this software stage. |
| 2026-11-07, software delivery | Wrote [first avoidance package](../workspace/robot_control/argus_avoidance/README.md); 44 offline tests and nine standalone 2D scenarios pass with zero modeled contact substeps. [Verification](../workspace/robot_control/argus_avoidance/reports/VERIFICATION.md). | Implementation supersedes planning-only software status. Output remains disabled; ESP32 path is not integrated and live ROS, sensor, motor, serial/firmware and physical performance are unverified. |

For each later decision, append its date, Justin's statement or verified artifact,
the previous fact it supersedes, and any remaining physical validation.

2026-11-07, later setup intake: Justin requests assisted Orange Pi configuration
while connecting it to his laptop; explicitly not plugged in yet. This extends
the Ethernet/SSH/VS Code idea without confirming OS, boot or connectivity.
[Direct intake](updates/2026-11-07-orange-pi-setup-intake.md). No hardware state
other than the reported lack of connection is superseded.

2026-11-07, Linux confirmation: Justin says Linux is already installed on the
Orange Pi, resolving the setup intake's OS-installation uncertainty. No reflash
is assumed. Distribution/version, boot medium and SSH access remain unknown.
[Direct confirmation](updates/2026-11-07-orange-pi-setup-intake.md).

2026-11-07, verified Pi setup: Justin connected Ethernet and requested beginner
controls. Use the existing Jammy/Humble installation and a separate workspace
beside his camera scripts. Board tests and an isolated synthetic-scan ROS
preview passed. This supersedes connectivity and software-version uncertainty.
Endpoint of the CH340, physical sensor and wheel behavior remain open.
[Evidence](updates/2026-11-07-verified-orange-pi.md).

2026-11-07, subsequent device check: the CH340 disappeared after Justin unplugged
the ESP32. Treat that association as likely and identify the C1 independently.
Two distinct camera frames confirmed live output, superseding camera-enumeration
evidence alone. [Observation](updates/2026-11-07-esp32-unplug-camera.md).

2026-11-07, later C1 update: Justin reports ordering an adapter while the failed
component remains uncertain. The manual sketch search now has candidate sources.
Confirm flashed versions before changing command handling.
[Evidence](updates/2026-11-07-c1-replacement-and-manual-sketches.md).

2026-11-07, camera course preparation: Justin confirms reliable ESP32/Mega
manual driving and chooses black tape on a light floor. Retrieved recent chats
support the joystick/camera firmware baseline. Prepare a stationary preview,
then explicit manual/automatic ownership before physical automatic steering.
Pi Python checks pass74. Real tape and new firmware upload remain pending.
[Evidence](updates/2026-11-07-current-manual-code-and-tape-preview.md).

2026-11-08, live camera integration: retain the phone on the ESP32 hotspot and
use the existing Pi USB cable for automatic commands and small camera previews.
The new ESP32 firmware is uploaded and hash verified; 115200 baud supersedes
the unreliable initial 460800-baud control transport. The single USB owner is
the existing bridge service with a systemd drop-in. Fifty read-only requests
and all 83 Pi checks pass; the actual lit tape is detected. Phone Stop and
physical wheel/floor behavior remain pending at this checkpoint.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, later transport change: persistent USB disconnects recur after
reseating, changing Pi USB controllers and pausing phone video. Both attempted
wheel pulses fail before arming. Justin prefers onboard Pi control over a
laptop relay and confirms three jumper wires. A separate ESP32 GPIO UART
(RX25/TX26) is implemented, host-tested, target-compiled and flash-hash verified.
Pi uart0-m2 is enabled and ttyS0 verified. Bridge targets ttyS0; all 83 Pi checks
pass. Pi is powered down for user wiring; physical jumpers and GPIO/movement
tests remain pending. Actual Pi pin map: physical8 TX, 10 RX, 6 GND.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, latest wire trace: Justin confirms Pi8→ESP plain RX label and
Pi10→ESP plain TX label. Keep Pi-side positions and GND; move the ESP ends to
printed GPIO25 and GPIO26 to match the uploaded dedicated UART. Pi shut down
again before this physical change. Rewiring and GPIO verification pending.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, corrected GPIO wiring: after Justin moves ESP ends to printed
GPIO25/26 and restores USB power, the ttyS0 bridge returns valid state replies.
All 50 read-only checks pass with zero outputs. Renewed phone Stop check uses
a real zero-speed GPIO automatic session. Physical movement remains untested.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, raised-wheel physical integration: GPIO phone Stop passes570
zero-speed heartbeats. Justin powers motors with wheels raised. He observes
forward motion and stop from a one-second5% pulse, and movement/stop from a
two-second real camera follower. Wheel-channel identity remains under test
because speed comparison was inconclusive. Ground following remains pending.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, floor speed update: a centered-tape one-second6% ground session
completes but Justin reports barely moving and100% manual speed slow. After
motor-off confirmation, upload paired25% cruise/35% cap firmware and Pi client.
All83 Pi checks, actual-sketch handler checks and flash hash verification pass.
GPIO zero-speed handshake ends stopped and cap35 is reported live. Camera
mounted and physical left-channel identity are confirmed. Await motor-on
readiness for a short new-profile ground run.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08, power-path check: user reports power restored after the requested
move of ESP USB supply to the same bank as Pi/Mega. Sixty read-only GPIO state
checks pass with one epoch and zero outputs. A four-second floor run then starts
and improves tape offset, but stops early on insufficient tape coverage. User
observation and longer-term power reliability remain pending.
[Evidence](updates/2026-11-08-usb-tape-following.md).

2026-11-08: Justin requests phone-started untethered following and confirms Pi
and power bank secured on Argus. Phone Start and Pi supervisor remain pending;
the local arm client preserves a caller-supplied epoch and passes13 checks.
[Design](../workspace/robot_control/argus_avoidance/PHONE-START-DESIGN.md).

<!-- WORKSHOP_NOTES_START -->
## Dated Workshop notes

Read these notes alongside the source-backed snapshot above. Only an explicit newer claim supersedes an older claim. [All Workshop notes](../workspace/notes/INDEX.md).

- 2026-10-11: [Argus Workshop purpose and collection scope](../workspace/notes/note_f91a410c8fcc.md)
<!-- WORKSHOP_NOTES_END -->
