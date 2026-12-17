# Argus V1 — low-cost modular printable vacuum

## 17 December PLA development plate D01

See [V1 print registry](V1-PRINT-REGISTRY.md) for the 48-piece prototype plate, including universal M3 mounting rails, ribbed brackets, spacers, fan adapter, gasketed detachable duct interfaces, 9 mm fit-only nozzle and continuous shims, bin guides and retention stops, coupons and cable anchors. The school printer has PLA only. This supersedes the PETG printing assumption for these development parts; it does not establish PLA suitability near heat or for permanent structural loads. Historical FLOW32 and side-brush designs are reused as interfaces, not reprinted. Source and STLs were generated for download in the session; do not release as final CAD or label as physically validated. Print and measure coupons first; correct chassis pitch before nozzle installation or operation. No full bin/filter assembly is frozen until measured. All parts unvalidated; no actual slice or physical test.

2026-12-17. Design specification and fit-check plan, not released STL/CAD, not a verified physical fit. Use school printer and existing stock where possible. The goal is hard-floor dry crumb pickup, with no main roller needed for V1.

## 17 December revision — existing San Ace 40 and low chassis clearance

Justin confirms he owns a San Ace 40 axial fan; exact model/rating and filtered pickup remain unverified. New reported clearance: front approximately 20 mm, rear nearly touching the floor. This supersedes the earlier ~51 mm estimate for current under-deck design. Identify whether the plate, mount, wiring or another component is lowest; measure on a flat floor with normal load and power off. Check both sides, axle and caster geometry. Correct mechanical pitch/rubbing before finalizing suction CAD, and repeat footprint and LiDAR pose measurements. Aim provisionally for 10–15 mm clearance at rigid chassis low points for a hard-floor prototype; nozzle clearance around 3–5 mm is an initial fit-test target only. Do not lower caster or buy wheels until the cause is identified. Existing cutout and internal envelope remain unverified. No final CAD release.

V1 purchase targets, NT$ (planning allowances, not checkout quotes):

| Item | Qty | Target |
| --- | ---: | ---: |
| Roborock S5/S50 pleated replacement filter | 2 | 80 |
| Xiaomi/Roborock three-arm flexible side brush | 2 | 80 |
| Closed-cell EVA foam sealing tape, 10 mm wide, 2–3 mm thick | 1 roll | 50 |
| Flexible rubber/silicone sheet around 1 mm | 1 | 60 |
| M3 × 8/12/16/20 mm screws, nuts, washers | 1 set | 80 |
| Cable ties 100–150 mm | 1 pack | 30 |
| KW11 lever microswitch (bumper) | 2 | 40 |
| Cudy WU650 v1.0, conditional revision/kernel compatibility | 1 | 299 |
| USB 2.0 extension, 30–50 cm | 1 | 60 |
| Total | | 779 |

Cleaning and bumper subtotal NT$420; communications NT$359. Reuse school stock first. Prices are planning targets, not verified cart prices; Shopee [S5/S50 consumables](https://shopee.tw/i.782842360.21416654514) and [WU650](https://shopee.tw/i.1604919208.54653752625) listings found, options/delivery unconfirmed. Use existing fan and existing compatible drivers if qualified adult review confirms safe operation. If driver, protection or fan replacement is necessary, assess separately before any purchase or powered operation. Chassis fit correction is print-first, actual geometry pending; no purchased wheels/caster yet. No cliff sensors, main roller or other stretch items in this V1 cart; stair-free closed supervised area only. School printing assumed available at no cost. Existing fan may not meet pickup goal; do not mark it validated.

## Air path and layout

Floor → adjustable low-profile intake → short duct through existing acrylic cutout → removable dust bin (settling space and inlet deflector) → replaceable pleated filter with compressed perimeter gasket → clean-air plenum → purchased enclosed centrifugal blower → exhaust away from floor and sensors. Keep debris out of blower; never print an impeller or use an exposed rotating assembly. Avoid fine dust/liquid during prototype testing.

Place nozzle under bottom deck near existing intake, bin and blower on a lower/middle deck if clearance and service access allow. Keep the caster/camera support, wheels, wiring, battery and top C1 clear. Bin should slide sideways out of the chassis without removing a deck, if fit check allows. Blower and bin each get independent adjustable mounting rails; a short detachable gasketed adapter joins them. Use an enclosed purpose-built blower if specifications and electrical review allow; cheap computer blowers are only an experimental alternative.

## Starting envelope (mm, not actual measurements)

| Feature | CAD starting assumption | How to resolve |
| --- | --- | --- |
| Acrylic | 300 diameter, 3 thick; 3 decks reported | measure actual thickness, available hole coordinates and free deck space |
| Floor intake cutout | 85 × 45 from older discussion | measure opening, corner radius, distance to caster and wheel axle |
| Under-deck floor clearance | ~51 from older discussion | measure loaded floor clearance at four points |
| Bin external envelope | 170 wide × 95 deep × 50 high | cardboard mockup first; if too wide choose smaller real filter and resize |
| Bin capacity | ~0.8 L outer bounding box; target 0.3–0.5 L usable | measure actual internal volume after filter/plenum, no capacity guarantee |
| Filter candidate | Roborock S5/S50 or Xiaomi Mi 1st gen, nominal 165 × 52 × 13–15 | sellers differ; measure actual purchased filter; likely horizontal or inclined seat because 52 > 50 |
| Nozzle | use measured cutout; provisional 85 wide; short narrow floor-facing slot | keep brush/caster clearance, adjust height; do not obstruct airflow |
| Blower | actual label and dimensions TBD; 9733 class approx 97 × 97 × 33 only if selected | print separate adapter after actual purchase and measurement |
| Chassis interface | slotted rails, existing holes first | measure hole diameters/coordinates; use metal washers, no forced acrylic clips |

A filter nominally 165 mm long leaves little room in a 170 mm outer bin; widen as needed or choose a shorter filter before final CAD. Design CAD around the actual parts, not listing images. Exact fit is impossible to promise without physical checks.

## Print inventory

| Part | Qty | Fit/retention |
| --- | ---: | --- |
| Nozzle flange and lower shoe | 1 each | separate flange; slotted mounting and replaceable soft skirt |
| Intake duct/transition and removable collar | 1 each | short, smooth, gasketed; avoid tight bends and support traps |
| Dust bin body with inlet deflector | 1 | removable, rounded internal corners, stiff gasket rim |
| Dust bin lid | 1 | gasket compression; removable captive screw or tested snap latch with secondary retention |
| Filter cassette and retainer | 1 each | changeable dimensions; seal against filter frame, not media |
| Clean-air plenum / blower adapter | 1 each | replaceable adapter, no printed impeller |
| Exhaust deflector | 1 | only if required; do not obstruct ventilation |
| Bin cradle / slide rails / end stop | 1 set | long slots and positive stop; latch plus secondary retaining screw |
| Adjustable blower cradle and strap brackets | 1 set | manufacturer mounting points, mechanical retention; no clamp pressure on fan shell |
| Side-brush adapters and adjustable brackets | 2 each if required | reuse existing N20 mounts first; actual hub/shaft size required |
| Bumper shell and switch brackets | 1 set | optional if existing parts suffice; keep collision sensing and physical safeguards |
| Fit coupons and mockup blocks | 1 small set | slot, rail, gasket seat and latch samples before long prints |

Print order: 1) cardboard templates and small coupons, 2) nozzle and duct, 3) bin/lid/filter cassette, 4) plenum/adapter and rails after blower arrives, 5) brush/bumper improvements. PETG preferred for final clips and mounts if available; PLA acceptable for cool stationary fit models. Starting guidance: 0.2 mm layers, 3–4 perimeters, 4–5 top/bottom layers, 2–3 mm bin walls with ribs, around 0.25–0.5 mm clearance per side on sliding interfaces, M3 clearance holes 3.3–3.5 mm; verify with school printer coupons. Start with ±10 mm travel on noncritical mount slots and use removable spacers for height. Use compression gasket rather than relying on tight printed plastic for an air seal. No snap-only retention for blower or structural mounts; do not force clamps on 3 mm acrylic. Guard all moving parts and leave access to stop switch.

## Measurements before CAD release

Record bottom-deck opening width/depth and its position from axle midpoint; floor clearance loaded; free width/depth/height in proposed bin and fan locations; existing mounting hole centers/diameters and plate thickness; wheel/caster swept envelopes; side brush motor/hub labels and existing mounts; physical filter length/width/thickness/flange; exact enclosed blower model, mounting holes, inlet/outlet and datasheet; available route for bin removal. A ruler in overhead and side photos helps but does not replace fit checks.

## Earlier purchase allowance (superseded by revision above; retained for contingencies)

| Part | Qty | NT$ | Buy / gate |
| --- | ---: | ---: | --- |
| Enclosed robot-vacuum replacement suction blower | 1 | 399–510 | Preferred conditional; confirm voltage/current/control and dimensions with qualified adult before purchase. Actual replacement examples below, compatibility unknown. |
| Pleated replacement filters | 2 | 40–100 | S5/S50 or smaller measured variant; buy before bin CAD |
| Compatible side brush heads | 2 | 40–100 | skip if already owned; print hub adapter |
| Closed-cell foam gasket tape | 1 roll | 30–70 | air seals |
| Thin flexible silicone/rubber strip | 1 | 30–80 | nozzle skirt, if not in school stock |
| M3 screws/nuts/washers, assorted lengths | 1 small set | 40–100 | check school stock |
| Cable ties/retention/foam pads | 1 set | 20–50 | check existing stock |
| Lever microswitches | 2 | 40–100 | bumper backup, if not owned |
| Compatible brush driver | 1 | 0–150 | reuse existing L298N if suitable; TB6612FNG only if rated for actual motors |
| Compatible blower controller | 1 | 0–150 | only if required and rated; vendor interface may require different part |
| Cliff sensing | 2–3 | 80–180 | separate allowance; stair-free closed test area only until validated |
| Wi-Fi adapter Cudy WU650 v1 + extension | 1 each | 330–450 | separate communications budget, conditional on compatibility |

Core cleaning + bumper purchases subtotal NT$639–1,410 including conditional controllers, excluding shipping, cliff sensors and Wi-Fi. With Wi-Fi: NT$969–1,860. Reuse stock to reduce cost; additional electrical protection/stop hardware, if absent or inadequate, remains a separately assessed requirement, not covered by these estimates. Printing costs assumed zero only if school supplies material; estimate material in slicer. No purchased bin, custom metal mounting, main roller, roller motor or upgraded camera needed for base V1.

### Shopping evidence, 17 December

- [Shopee Roborock original blower category](https://shopee.tw/search?brands=1802379): NT$399 replacement listing surfaced; [Mijia repair category](https://shopee.tw/list/米家%20掃地機器人維修): NT$504 example. Neither proves M12 compatibility or next-day delivery. Do not order a 14.4 V/unknown-control part assuming it works with the existing power rail.
- [Shopee filters and brush consumables](https://shopee.tw/list/米家%20掃地機器人配件): low-price variants around NT$20–42 surfaced; select actual filter/brush variants, not advertised minimum price. [S5 filter example](https://distrinode.mt/jettools-2x-hepa-replacement-filter-for-xiaomi-roborock-s50-s55-s51-s5-s6-e4-e5-5904647826823) is 165×52×15; actual thickness can differ.
- [Yunhe BFB1012VH search](https://shopee.tw/search?keyword=0319): NT$185–195 observed; [Huwei 9733 listing](https://shopee.tw/i.21692630.1720278198): NT$240, next-day advertised in search. These are low-cost centrifugal cooling blowers, not proven vacuum modules. [Delta BFB1012VH-A distributor specification](https://www.digikey.sg/en/products/detail/delta-electronics/bfb1012vh-a/11563466): 486 Pa max static pressure, 18 W rated, not the pressure at working airflow; real filtered pickup unknown. Test existing fan for free first if safe; do not buy a cooling blower just because it is centrifugal. Preferred path is a documented compatible vacuum blower. No exact blower selection or combined delivery claim.
- No live stock/checkout/next-day delivery verification; prices are observed category/listing indications plus planning estimates.

## Validation

Fit all components with power off; verify removable bin, unobstructed wheels/caster/sensors, secure mounts and seal. Have school mentor/qualified adult check existing power budget/protection and enclosed blower/driver compatibility before energizing. Keep the existing fuse/protection unless professionally reviewed. Compare debris pickup on identical hard-floor patches with known small masses of ordinary dry crumbs, record mass recovered and repeats. Do not declare effective suction from fan specs alone. No fine hazardous dust or liquids. No unattended testing.

No final CAD or hardware produced in this documentation session. Source CAD and STLs should be committed only after dimensions are collected, fit coupons pass and files are checked for printable geometry.