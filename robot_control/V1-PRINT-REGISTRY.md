# Argus V1 print registry

Updated 2026-12-17. Development geometry only; no printed, installed, mechanically qualified or physically validated status is implied. This new public registry records the PLA development plate; the local/private historical registry was not accessible.

## Evidence

- [V1 printable vacuum specification](V1-PRINTABLE-VACUUM.md) and [V1 build plan](V1-BUILD-PLAN.md).
- [Current build notes](../knowledge/CURRENT_BUILD_STATE.md), [historical CAD](../archive/indexes/cad-protos.md), [October photo index](../archive/indexes/current-build-photos.md); overhead, wheel-side and front/caster photographs reviewed. User's Dec 17 video reviewed; no scaled dimensions inferred.
- Earlier FLOW32 manifold v1 source and long-side v2 STL excerpts reviewed from the project Library; full latest local CAD/registry unavailable. Reuse existing N20 mounts and legacy manifold if fit passes; do not duplicate them.

## Plate V1-PLA-D01

48 pieces, 24 unique CAD/STL variants; one nominal 256 x 256 mm A1 bed. Alternative staged plates: 10 coupons and 38 remaining hardware pieces (not additional quantities). Parametric CadQuery source, STLs and generic 3MF exported in the ChatGPT session, not committed as binary files or released production CAD. Mesh checks, single-solid checks, bed bounds, spacing, 3MF package and nominal interface checks pass. No Bambu slicer run, structural load test, thermal test, full robot interference check, or independent agent signoff. Geometry is a prototype.

| Part | Qty | Nominal envelope mm | Status |
|---|---:|---|---|
| Universal M3 rails | 4 | 70 x 13 x 4 | digital prototype |
| Ribbed L brackets, root fillet | 4 | 26 x 28 x 25 | structural prototype |
| M3 spacers | 4 each | diameter 10 x 2/5/10 | digital prototype |
| San Ace 40 adapter | 1 | 61 x 50 x 7 | fit only; 32 mm assumed pitch, 34 mm bore; recessed screw heads |
| Duct spigot / socket | 1 each | 61 x 46 x 15.8 | fit only; 32 mm bore, 38 mm OD / 39.8 mm socket ID for assumed legacy bead |
| Nozzle | 1 | 106 x 60 x 9 | static fit only; 85 x 45 opening assumption |
| Continuous nozzle shims | 1 each | 106 x 60 x 2/5 | fit only |
| Bin slide guide | 2 | 78 x 15 x 8 | structural prototype; independent positive retention required |
| Screw-on bin stop | 4 | 17 x 10 x 3 | prototype; raised above lip with 5 mm spacer, verify screw reach |
| Slide comb, 8 mm key, M3 hole coupon | 1 each | 52 x 20 x 3; 8 x 20 x 3; 36 x 12 x 3 | print first |
| Sacrificial snap detent samples | 2 | 13.4 x 19 x 3 | nonstructural only, no forced insertion |
| Acrylic edge fit gauges | 5 | 2.8/3.0/3.2/3.4/3.6 mm internal gaps | nonstructural only |
| M3 zip-tie cable clips | 6 | 24 x 13 x 4 | prototype |

Use PLA, 0.4 mm nozzle, 0.2 mm layer, 4 walls, 5 top/bottom layers, 20–30% gyroid, supports off initially; verify bridges in slicer. Solid PLA mass upper bound ~155 g at 1.24 g/cm3, excluding brim/purge; actual sliced material/time unknown. No snap-only structural retention. Keep away from hot motors/drivers, avoid loaded PLA creep, use metal washers/nuts and existing holes. No fan impeller, no additional brush assemblies, no new rear underside parts. Fan fit/guarding/electrical/thermal review and corrected chassis clearance are gates. No fan effectiveness claimed.

### Physical validation checklist

- [ ] Print and measure coupon holes, slide clearances and acrylic gaps; no forced clips.
- [ ] Measure loaded floor clearance around intake, rear and sides; identify rubbing and correct chassis before operating with nozzle.
- [ ] Record actual intake opening, existing mounting holes, free deck area, wheel/caster swept clearance and filter envelope.
- [ ] Verify exact San Ace label, screw pitch/length, actual FLOW32 outlet/bead, gasket and duct fit. No powered testing until qualified adult review.
- [ ] Verify bin service access and positive vertical and end retention, fastener access, load/creep and temperature suitability with mentor.
- [ ] Record actual slice time, mass, orientation and print outcomes; then update registry per part. All items presently unprinted in this session and unvalidated.
