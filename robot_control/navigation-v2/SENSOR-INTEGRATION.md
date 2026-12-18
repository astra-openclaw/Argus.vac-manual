# Sensor roles

[Navigation V2](README.md) · Proposed, not deployed

- **C1:** retain acquisition timestamps and sensor offset. Check fresh observations of the whole required corridor. Unknown, stale or invalid evidence cannot establish clearance. Preserve existing stricter scan checks. Stop if a required observation is lost.
- **USB camera:** capture once on the Orange Pi. Use timestamped local frames for offline comparison with LiDAR, not video through the ESP32. Test occlusion, lighting, blind areas, detection misses, false alarms and processing delays. Shadow observations have no command authority and must not replace existing interlocks. Once explicitly qualified as required, a hazard or failed guard inhibits motion through the latching path. A clear image never authorizes movement.
- **Motion:** requested wheel speeds are not measured travel. Compare position and heading estimates against independent observations. Until validated, estimates may inform diagnostics, not completion or clearance.

Use only a controlled arena with scan-visible barriers until low-object protection is demonstrated. No stairs, drop-offs, people or pets in the path. Do not depend on an unverified bumper.

**Evidence required before arming:** qualify onboard motion feedback (candidate: timestamped LiDAR scan matching checked against independent marked-floor measurements) for translation and standstill separately. Specify confidence, uncertainty and a sustained low-motion window. Require confirmed drive inhibit plus validated independent motion evidence for standstill; a zero request is insufficient. If ambiguous geometry defeats that test, add a qualified independent sensor before proceeding. Until calibration passes, estimates remain diagnostic only and autonomous arming stays blocked. Global map accuracy is a separate requirement for coverage completion.
