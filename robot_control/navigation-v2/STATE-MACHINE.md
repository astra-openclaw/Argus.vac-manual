# Navigation states

[Navigation V2](README.md) · Proposed, not deployed

```mermaid
stateDiagram-v2
  [*] --> STOPPED
  STOPPED --> Active: explicit local start and checks pass
  state Active {
    [*] --> ASSESS
    ASSESS --> EXPLORE: forward corridor verified
    ASSESS --> REORIENT: alternate turn verified
    EXPLORE --> HOLD: obstruction or uncertainty
    REORIENT --> HOLD: turn ends or evidence changes
    ASSESS --> HOLD: uncertain observation
    HOLD --> ASSESS: stopped and fresh evidence
    ASSESS --> RECOVER: no admissible direction
    RECOVER --> HOLD: stationary retry
  }
  Active --> Ending: supervisor interrupts any active state
  state Ending {
    [*] --> Reason
    state Reason <<choice>>
    Reason --> CANCELLED: operator
    Reason --> TIMEOUT: deadline
    Reason --> COMPLETE: validated goal
    Reason --> INCOMPLETE: stuck
  }
  Active --> FAULT_STOP: fault
  Ending --> FAULT_STOP: fault or stop unconfirmed by deadline
  Ending --> STOPPED: stopped and outcome recorded
  FAULT_STOP --> STOPPED: verified standstill and deliberate reset
```

ASSESS means STOP & ASSESS. Require confirmed standstill before selecting each maneuver. HOLD inhibits motion immediately. RECOVER resamples while stationary and discounts failed headings; even a pivot requires a new swept-outline check including the rear. Reorientation never implies permission to advance.

The [mission supervisor](MISSION-CONTROL.md) interrupts waits and turns alike. All outcomes inhibit motion; reset never starts a mission.
