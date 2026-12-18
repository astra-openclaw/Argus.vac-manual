# Recovery and safety

[Navigation V2](README.md) · Proposed, not deployed

| Event | Immediate action | Exit |
| --- | --- | --- |
| Wall fit lost or intended route closed | Stop; discard that preference | Reassess fresh local evidence; no wall fit required |
| Isolated unusable scan | Inhibit motion; wait stationary | Resume only after fresh valid evidence and all grants remain valid; never clear a latch |
| Repeated blocked headings | Penalize recent failures; wait or choose a verified alternative | End INCOMPLETE if healthy but no progress within budget |
| Persistent required sensor loss, command loss, unexpected movement, emergency stop or failed watchdog | Request zero, revoke motion authority and invoke independent stopping protections | FAULT STOP; inspect and deliberately reset |

Set both a retry count and monotonic no-progress deadline before arming. Neither resets on state changes, scan arrivals or turning in place. Reset only on verified translation beyond measurement uncertainty. If progress cannot be verified, do not assume it. A separate required-sensor deadline escalates loss even during retries. Missing bounds block arming. No retry may change a lease duration or suppress a fault.

Check the swept outline of tires, caster and all protrusions, not just the chassis center. Include measured worst-case observation and command delays, braking travel, uncertainty and margin for each speed and turn. Reject equality at a strict clearance limit. If no tested envelope exists, do not move.

**HOLD is a proposed protocol change.** Current scan failures can end a session. In a healthy reviewed V2 session send only fresh sequenced zero commands during stationary waits, at a validated cadence inside the command lease (documented 350 ms; verify installed firmware). Never replay a motion command. Expiry, loss of authority or an existing latch overrides HOLD. Camera alerts in shadow are logged only; a future non-latching advisory may request HOLD, never override a latched guard. Do not downgrade existing camera stops.

Before trials specify retry count, no-progress interval, sensor-loss and standstill deadlines, and command cadence. All are unset pending measurement. Record them in the trial profile.
