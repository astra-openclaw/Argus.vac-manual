# Argus robot control

## 24 December 2026 · Home handoff

**[Start here: Justin and the next AI](navigation-v31/HANDOFF-HOME-2026-12-24.md)** · [Motion evidence and simulation videos](progress/2026-12-24-motion.md)

[Connection guide, boot recovery and field results](progress/2026-12-24-argus-direct.md)

The Pi hosts the controller on Argus-Direct and sends manual commands to the Mega over USB. The camera worked at the last check. The manual service was left inactive after the supervised zero-output test. Keep motor power disconnected. Powered autonomy and braking on the floor are unverified.

**20 December 2026** · [V3.2 handoff](navigation-v31/HANDOFF-V32.md) · [20 December field record](progress/2026-12-20-v32.md) · [Stationary checks](navigation-v31/FLOOR-CHECK.md)

Use the draft branches linked in the handoff for current LiDAR experiments. The earlier Roam controller is documented for historical reference. Keep motor power off.

[Open the code repository](https://github.com/minesoil/Argus_Vac_Main_Code/tree/main/robot_control) for the Orange Pi, ESP32 and Mega. Run offline checks from its repository root with `python robot_control/check_offline.py`.

- [Project status](PROJECT-STATUS.md)
- [LiDAR run record](LIDAR-ROAMING.md)
- [Corner demo](argus_avoidance/CORNER-DEMO.md)
- [Pi commands and phone operation](argus_avoidance/START-HERE.md)
- [Camera-assisted manual prototype, archived](https://github.com/minesoil/Argus.vac-manual/blob/008314700ceffd8e293f86914eb7509237ac2245/robot_control/ASSISTED-MANUAL.md)
- [Pi/ESP32 wiring](argus_avoidance/PI-ESP32-WIRING.md)
- [ESP32 guide](firmware/esp32_wifi_controlcam_auto/README.md)
- [Rebuild and learning handbook, archived](https://github.com/minesoil/Argus.vac-manual/tree/008314700ceffd8e293f86914eb7509237ac2245/handbook)

The physical camera/manual route uses Python and GPIO UART. ROS 2 Humble is
installed for a separate, output-disabled LiDAR preview; it does not currently
control this drive route. The Pi bridge provided live C1 sweeps on 14 December
2026. Local changes require a separate deployment or firmware upload.
