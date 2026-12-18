# Implementation roadmap

[Navigation V2](README.md) · Proposed work, not a deployment

1. **Justin and reviewers:** agree on the state model, local controls, trial geometry, evidence and termination criteria. Record open questions before approving any powered activity.
2. **Software:** build a separate, default-off candidate with fake clock and command recorder. Reuse existing scan and path checks where validated. Extend replay support in parallel; missing historical logs need not delay synthetic tests. Do not require the old corner routine to succeed.
3. **Justin and supervisor:** establish physical measurements and preconditions in the [test plan](TESTING-AND-VALIDATION.md). Collect logs onboard; retrieve via Ethernet afterwards.
4. **Reviewers:** compare simulation and non-driving shadow decisions. Require separate approval for powered trials. Keep the previous controller selectable only while stopped; no automatic fallback while moving.
5. **Later:** qualify camera veto and coverage termination separately. Recalibrate when the vacuum changes mass or footprint. Consider mapping only if measured performance warrants it.
