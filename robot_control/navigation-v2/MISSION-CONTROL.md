# Mission control

[Navigation V2](README.md) · Proposed, not deployed

Use one onboard monotonic clock from accepted start. Time includes assessment, recovery and turning. Enforce the deadline independently of scan receipt. Record the first cause, concurrent conditions and final stop confirmation. In priority order:

1. **FAULT STOP:** safety failure or an existing latch overrides every normal result. Failed stop confirmation escalates to fault.
2. **CANCELLED:** deliberate operator stop, never an automatic restart.
3. **TIMEOUT:** configured duration elapsed. A normal end, not evidence of coverage.
4. **COMPLETE:** an explicitly enabled, validated coverage target or independently verified task-completion predicate is met.
5. **INCOMPLETE:** healthy system but verified progress is exhausted. No route here does not mean no remaining reachable floor.

Initially use a timer with automatic success detection disabled: report TIMEOUT and separately score the run. No coverage termination until onboard pose, reachable-area denominator and footprint measurement are validated. Never count visible space as visited. Loss of coverage confidence disables that predicate; if it affects safe motion, inhibit movement. All outcomes require confirmed stop before recording a normal end and a new explicit start for another run.
