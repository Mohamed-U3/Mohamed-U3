<p align="center">
  <img src="./assets/header.svg" alt="Mohamed Yousry Ragab, Embedded Systems and Hardware Engineer" width="100%" />
</p>

<p align="center">
  <a href="https://linkedin.com/in/mohamed-u3" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0f172a?style=flat-square&logo=linkedin&logoColor=38bdf8" alt="LinkedIn" />
  </a>
  <a href="https://www.youtube.com/@ArduinoWithU3" target="_blank">
    <img src="https://img.shields.io/badge/ArduinoWithU3-0f172a?style=flat-square&logo=youtube&logoColor=f87171" alt="YouTube" />
  </a>
  <a href="https://x.com/mmyrali" target="_blank">
    <img src="https://img.shields.io/badge/@mmyrali-0f172a?style=flat-square&logo=x&logoColor=e2e8f0" alt="X" />
  </a>
  <a href="mailto:engineer.mo.u3@gmail.com">
    <img src="https://img.shields.io/badge/Email-0f172a?style=flat-square&logo=gmail&logoColor=34d399" alt="Email" />
  </a>
  <a href="https://drive.google.com/file/d/1tVv1Lu00eQRbBPdc9qmouGpFTJU11Axw/view?usp=drive_link" target="_blank">
    <img src="https://img.shields.io/badge/Resume%20%2F%20CV-0f172a?style=flat-square&logo=googledrive&logoColor=38bdf8" alt="Resume / CV" />
  </a>
</p>

---

### About me

Based in Egypt, most of my work sits between hardware design and firmware. I draw schematics and PCBs in KiCad, simulate power stages in LTspice (24V H-bridges, Li-Ion BMS boards, laser diode drivers), and write C/C++ for STM32, ESP32, and AVR microcontrollers, either bare-metal or on FreeRTOS. When I need a desktop tool or a test script, I write it in Rust or Python.

Outside work, I build Home Assistant ESP32 hardware and motor controllers on my own bench, and I share electronics tutorials on [@ArduinoWithU3](https://www.youtube.com/@ArduinoWithU3).

---

### Selected projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/Haptic"><strong>Haptic (Assistive Wearable)</strong></a><br/>
      Two-part wearable for visually impaired users. A 3D-printed headset with an <code>ESP32-S3</code>, three <code>VL53L0X</code> ToF sensors, an <code>MPU6050</code> for fall detection, and an <code>ESP32-CAM</code> sends alerts over <code>ESP-NOW</code> to a LILYGO T-Watch for vibration and voice feedback.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/Autotracking-with-camera"><strong>Camera Auto-Tracking System</strong></a><br/>
      Pan/tilt object tracker running on a 72 MHz <code>STM32F103C8T6</code>. Uses <code>FreeRTOS</code> tasks and a closed-loop <code>PID</code> controller to drive two NEMA 17 steppers through <code>A4988</code> or <code>DRV8825</code> drivers.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/HomeAssistance_ESP32C3Mini_Firmware"><strong>Home Assistant ESP32-C3 Relay Firmware</strong></a><br/>
      Firmware for an 8-channel <code>ESP32-C3-MINI</code> smart relay board with MQTT Auto-Discovery (15s LWT), a local WebSocket UI, Wi-Fi fallback portal, and OTA updates.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/H-bridge-PCB"><strong>24V MOSFET H-Bridge Motor Driver PCB</strong></a><br/>
      KiCad PCB (v2.1) for driving bidirectional DC motors. Built around <code>IRLZ44N</code> MOSFETs (47A, 55V, 22mΩ), two <code>IR2110</code> gate drivers, and onboard 24V to 15V and 5V rails.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/3S-parallel-Lithium-ion-Battery-charging-circuit"><strong>Modular Li-Ion Charger and Active BMS</strong></a><br/>
      KiCad schematic and board pairing a <code>BQ24090</code> charger, <code>XB8889D</code> protection IC, and an inductor-based active cell balancer for multi-cell Li-Ion packs.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/U3Picasa"><strong>U3Picasa (Native Rust Image Viewer)</strong></a><br/>
      Native Rust photo viewer and organizer (~12 MB binary, no Electron). Indexes 100k+ photos with SQLite WAL/FTS5, parallel <code>rayon</code> + SIMD thumbnailing, and non-destructive edits.
    </td>
  </tr>
</table>

---

### Tools

| Area | Tools |
| :--- | :--- |
| Languages | C, C++, Rust, Python, Bash |
| Embedded and MCUs | STM32, ESP32 / ESP8266, AVR (ATmega32), Arduino, FreeRTOS, PlatformIO |
| Hardware and EDA | KiCad, LTspice, Proteus |
| IoT and dev | Home Assistant, MQTT, ESP-NOW, Linux, Git |

---

### GitHub stats

<p align="center">
  <img src="./assets/stats.svg" alt="Mohamed-U3 GitHub Overview and Most Used Languages" width="100%" />
</p>
