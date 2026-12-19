# System architecture

[Navigation V2](README.md) · Proposed, not deployed

```mermaid
flowchart TD
  L[C1 LiDAR] --> G[Local clearance gate]
  C[USB camera on Pi] --> V[Shadow detection or validated veto]
  V --> G
  P[Explorer and short memory] --> G
  M[Mission supervisor] --> G
  G --> B[Orange Pi bridge]
  B --> E[ESP32 command arbitration]
  E --> A[Mega motor control]
  S[Independent physical stop] --> D[Drive inhibit]
  A --> D
```

The Orange Pi proposes straight segments, arcs or pivots. Only the local gate may admit a candidate. Check every cycle, including the full turn and stop envelope. Rank admissible choices by forward progress, clearance and recent failed directions. Expire memory; it cannot certify free space. Later mapping can suggest a heading through the same interface.

Keep one command owner, existing session, sequence, lease, stop latch and watchdog checks. Do not bypass the ESP32 or use the website as a safety mechanism. The diagram shows requirements, not verified hardware. The current phone-dependent control path does not establish offline arming. A reviewed local start, stop and reset path preserving those protections is a prerequisite, not permission to auto-arm on boot.

**Offline means Ethernet unplugged, no Wi-Fi or external heartbeat.** Today's phone heartbeat cannot provide that. A separate ESP32 firmware proposal must make the Pi the sole supervised session owner over UART in autonomous mode, with physical start, independent physical stop and deliberate local reset. Disable hotspot takeover. Preserve freshness, sequencing and watchdog protections; reject stale sessions after reset. Never synthesize phone activity or keep an expired session alive. Until validated, offline arming is blocked.
