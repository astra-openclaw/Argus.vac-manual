# Argus left wall and right corner trial

The separate trial uses the bridge's C1 sweeps and the existing phone start, stop and motor lease. Its configuration leaves drive disabled. It does not replace coverage mode.

## Stationary check

With drive power off, put a flat wall to the left, measure 5 cm from the outer tire and line up parallel. Keep about 1.30 m from the axle center to the perpendicular wall ahead. Leave open floor on the right and along the next wall. Keep cables, low obstacles, people, stairs and pets out of the test area. A planar laser cannot verify floor-level obstructions or drops.

In a staged copy, run the preview with the following command. It has no drive client.

```sh
python3 -B -m argus_avoidance.corner_run --profile demo.json
```

The preview takes up to eight seconds. It logs proposed outputs, phase, estimated tire gap and front distance in a private time-stamped folder under `.state/corner`. A null gap means no reliable wall fit. Compare the estimated clearance with the physical measurement before considering a powered test. An estimate alone cannot establish a 4–5 cm tolerance. The [C1 specifications](https://bucket-download.slamtec.com/6801eb5f9d98927b8397ef40b64ce94049a32a49/SLAMTEC_rplidar_datasheet_C1_v1.0_en.pdf#page=9) list ±30 mm accuracy under test conditions.

## Behavior

The model uses a 37 cm tire span, a 45 mm target beside the tire, a centered C1 8 cm ahead of the axle and the 7.5° forward setting. Close tracking applies only to a confirmed line during forward motion. Other returns retain the indoor obstacle checks. Argus eases away before the turn, verifies the exit in the map and on each sweep, pivots right, approaches the second wall at an angle and straightens out. The target gap applies on straight sections. No tight pivot is attempted against the first wall. The controller ends after a short steady pass on the second wall or the 90-second deadline. It does not search after losing the wall.

## Before a powered trial

The saved wheel span supersedes the old 15 cm body-only radius for lateral spacing. Verify that the complete rigid outline, the sensor alignment, measured stopping behavior and actual wall readings support the clearance. The staged profile cannot arm, even with a supplied epoch. The installed bridge, active profile and firmware are unchanged by staging. A future activation would need a separately reviewed bridge profile preserving the Pi's local C1 and GPIO options, a supervised start and a working stop. The template alone is not a replacement for the installed hardware configuration.

## Offline checks

```sh
python3 -B -m unittest discover -s tests -p test_corner.py
```

The tests exercise the wheel cap, a right turn, blocked paths, dropped data, a close return, stationary startup and phone request handling. They do not move the robot.
