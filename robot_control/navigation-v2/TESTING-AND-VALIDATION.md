# Validation plan

[Navigation V2](README.md) · Proposed tests, not results

1. **Offline:** exercise every transition, simultaneous fault and timeout, stale and repeated scans, unavailable camera, blocked exit, failed stop and oscillation. Assert zero motion while waiting, no stale restart and bounded termination. Replay December captures if available. Compare stop reasons and first divergent scan; label synthetic fixtures separately.
2. **Closed-loop simulation:** compare against the old controller in identical layouts with varied delay, drift and obstacle positions. Replay alone cannot predict the world after a different turn. Reject contact, unsafe commands or false completion.
3. **Before powered trials:** confirm loaded clearance, geometry, installed firmware, fault handling, independent stop, local start and command-loss behavior under qualified supervision. Resolve the ESP32 reset risk. Validate stopping distances and position error in separate controlled calibration before autonomous motion. Stop on any unexplained behavior.
4. **Proposed demonstration:** three consecutive supervised five-minute runs with no network, contact, unintended motion or intervention. Log every stop. Inspect failures before retrying. A clean timed run is not by itself a coverage pass.

Mark out the same reachable floor and start pose for each controller. Use a measured grid or independent overhead recording, never an external steering signal. Score unique reachable area swept by a declared reference width divided by reachable area. Count overlaps once; report repeated area separately, minimum clearance, stops and interventions. Propose 70% per run for discussion, not a validated threshold. This measures traversal, not cleaning.

Include HOLD → fresh evidence → reassessment without a fault, deadline mid-pivot, and ESP32 reset, bridge crash and Pi reboot during a mission. Verify inhibition and no automatic restart. Count recovered pauses separately from faults. Fail any unexpected latch from an isolated recoverable input; never disable an existing latch to pass.
