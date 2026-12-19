# Argus navigation V2 · request for comments

**Offline prototype · not commissioned.** [Results and six simulation videos](RESULTS.md) · [Code PR](https://github.com/minesoil/Argus_Vac_Main_Code/pull/4)

[December 18 classroom notes](../progress/2026-12-18-classroom.md) · [December 19 verification](../progress/2026-12-19-navigation-v2.md)

Can Argus keep exploring when a particular turn fails, without guessing that an unseen path is clear?

### Proposed operating conditions

The first milestone is autonomous navigation, not vacuum pickup. Start in a supervised, closed, stair-free test area. Disconnect Ethernet before the run. No Wi-Fi, phone, remote computer or global map is required for decisions. Export evidence afterwards.

[December trials](../progress/2026-12-16-navigation.md) showed two different failures: a short face did not qualify as a wall, and a wider target did not yield a verified exit. Neither proves another route was clear. Keep both as regression cases, not mandatory square turns. This expands the [V1 reactive proposal](../V1-BUILD-PLAN.md) without replacing its historical record.

| Review question | Design |
| --- | --- |
| Who controls motion? | [Architecture](SYSTEM-ARCHITECTURE.md) |
| What happens at a blocked route? | [State machine](STATE-MACHINE.md) |
| Which observations count? | [Sensors](SENSOR-INTEGRATION.md) |
| When can a pause clear? | [Recovery and safety](RECOVERY-AND-SAFETY.md) |
| When is a run finished? | [Mission control](MISSION-CONTROL.md) |
| How will we know it works? | [Validation](TESTING-AND-VALIDATION.md) |
| What should we build first? | [Roadmap](IMPLEMENTATION-ROADMAP.md) |

**Justin:** Which local start and independent stop are available without radio? Which arena and reference width should we score? Can the original run folders and profiles be exported?
