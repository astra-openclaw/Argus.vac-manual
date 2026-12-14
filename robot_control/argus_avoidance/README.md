# Argus Pi software

Read [START-HERE.md](START-HERE.md), [LiDAR status](../LIDAR-ROAMING.md)
and the [archived handbook](https://github.com/minesoil/Argus.vac-manual/tree/008314700ceffd8e293f86914eb7509237ac2245/handbook).

## Physical camera path

Ordinary Python reads camera snapshots. Tape following and opt-in manual
camera assistance share one GPIO UART bridge on `/dev/ttyS0`,115200baud.
ESP32 hosts phone controls and sends Mega percentage commands. ROS2 is not
in this drive path.

- `line_preview.py`: timestamped snapshots and tape decisions.
- `follow.py`: bounded tape sessions; preview unless `--drive` is explicit.
- `serial_control.py`: framed Pi/ESP32 requests.
- `usb_bridge.py`: one serial owner, local API and phone-start supervisor.
- `obstacles.py`: calibrated appearance preview on localhost:8767.
- `manual_guard.py`: fresh guard reports forwarded by the bridge.
- `systemd/`: observer service and bridge drop-in.

[The assisted manual record](https://github.com/minesoil/Argus.vac-manual/blob/008314700ceffd8e293f86914eb7509237ac2245/robot_control/ASSISTED-MANUAL.md) explains limits and pending
real-object stop checks. Unassisted manual and tape mode are unprotected.

## Offline LiDAR algorithm and small simulator

`core.py` implements stop/turn decisions; `simulate.py` supplies simplified2D
scans and modeled motion. These use Python3.10+ and the standard library.
Camera features/tests need OpenCV/NumPy; serial runtime needs pyserial.

```bash
python -m unittest discover -s tests -v
python -m argus_avoidance.simulate --output reports/standalone-simulation.json
```

For the full offline suite, run `python -B ../check_offline.py` here.
Check for skipped tests if dependencies are absent. Simulation cannot establish
physical clearance or braking distance.

## Optional ROS2 preview

`node.py` wraps the pure algorithm with ROS subscriptions, TF and status.
Verified physical Pi distribution is Humble. Guarded launch selects its
Humble Collision Monitor schema; package/config/launch files describe this
separate path. `./argus preview` uses isolated `/avoidance/` topics with
output disabled. It starts no lidar driver or motor bridge. Missing scans,
TF or guard health keep it disarmed. `/avoidance/set_auto` is not wired to
the ESP32 drive path.

Physical integration still needs a single guarded command owner, measured
geometry, unit conversion and commissioning. Provisional radius0.22m plus
0.03m margin, forward0.05m/s and turn0.30rad/s are software estimates, not
measured hardware settings. Unknown/stale/replayed data deny clearance.

The [archived reports](https://github.com/minesoil/Argus.vac-manual/tree/008314700ceffd8e293f86914eb7509237ac2245/robot_control/argus_avoidance/reports)
cover earlier synthetic ROS tests and incomplete tape turns.
