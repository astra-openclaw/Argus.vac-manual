# Argus robot control

This VS Code checkout contains the Pi controller, ESP32 phone controls and Mega
firmware. Start with [the LiDAR run record](LIDAR-ROAMING.md). Run
`python -B check_offline.py` here for the Python, phone and firmware host tests.

- [Pi commands and phone operation](argus_avoidance/START-HERE.md)
- [Camera-assisted manual prototype, archived](https://github.com/minesoil/Argus.vac-manual/blob/008314700ceffd8e293f86914eb7509237ac2245/robot_control/ASSISTED-MANUAL.md)
- [Pi/ESP32 wiring](argus_avoidance/PI-ESP32-WIRING.md)
- [ESP32 source](firmware/esp32_wifi_controlcam_auto/README.md)
- [Rebuild and learning handbook, archived](https://github.com/minesoil/Argus.vac-manual/tree/008314700ceffd8e293f86914eb7509237ac2245/handbook)

The physical camera/manual route uses Python and GPIO UART. ROS 2 Humble is
installed for a separate, output-disabled LiDAR preview; it does not currently
control this drive route. The Pi bridge provided live C1 sweeps on 14 December
2026. Local changes require a separate deployment or firmware upload.
