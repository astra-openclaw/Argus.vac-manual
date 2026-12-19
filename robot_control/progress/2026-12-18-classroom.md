# December 18 · Classroom LiDAR observations and Navigation V2

[Previous powered trials](2026-12-16-navigation.md) · [V1 plan](../V1-BUILD-PLAN.md) · [Navigation V2 design](../navigation-v2/README.md)

## What changed at school

The December 16 trials stopped before the planned right turn. The December 18 work explored a different question. If one route is blocked, can Argus stop, check a fresh scan and choose another direction without losing track of the mission?

### Stationary observation

In two classroom samples of 60 complete C1 sweeps each, the reported median forward range changed from about 4.74 m to 0.63 m when a box was introduced. The offline clearance check still allowed a short forward segment with the provisional footprint. Other captures had missing sectors.

The sensor registered the box. These samples do not establish where Argus would brake or whether it would avoid the box while moving. The [classroom record](../navigation-v2/RESULTS.md) reports no drive commands during these observations. Raw captures remain local.

### Simulation

The [original code contribution](https://github.com/minesoil/Argus_Vac_Main_Code/pull/4) separates mission timing and stop decisions from route selection. The simulated robot can pause, reconsider a turn and use recent travel to rank alternatives. The scorer measures traversal independently of the controller.

In 48 matched cases per controller, the recovery version reached five minutes 29 times and the delay-aware version reached it 36 times. The latter covered an average of 21.24% of the reference area and had a higher repeat rate. In office B with seed 73 and combined disturbances, only the recovery version reached the timer.

[Original results and six replays](../navigation-v2/RESULTS.md) · [Proposed validation](../navigation-v2/TESTING-AND-VALIDATION.md)

## What remains open

The Pi still uses its separate deployment. The next physical decision depends on measured body dimensions, braking and independent stop verification. The [December 16 cases](2026-12-16-navigation.md) remain useful checks for short obstacles and uncertain exits.
