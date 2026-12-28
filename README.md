<p align="center">
  <img src="./assets/header.svg" alt="Mohamed Yousry Ragab — Embedded Systems & Hardware Engineer" width="100%" />
</p>

<p align="center">
  <a href="https://linkedin.com/in/mohamed-u3" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://www.youtube.com/@ArduinoWithU3" target="_blank">
    <img src="https://img.shields.io/badge/ArduinoWithU3-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube" />
  </a>
  <a href="https://x.com/mmyrali" target="_blank">
    <img src="https://img.shields.io/badge/X_(@mmyrali)-000000?style=for-the-badge&logo=x&logoColor=white" alt="X / Twitter" />
  </a>
  <a href="mailto:engineer.mo.u3@gmail.com">
    <img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://drive.google.com/file/d/1tVv1Lu00eQRbBPdc9qmouGpFTJU11Axw/view?usp=drive_link" target="_blank">
    <img src="https://img.shields.io/badge/Resume_/_CV-0EA5E9?style=for-the-badge&logo=googledrive&logoColor=white" alt="Resume" />
  </a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=mohamed-u3&label=Profile%20Views&color=0ea5e9&style=flat-square" alt="Profile views" />
  <img src="https://img.shields.io/github/followers/Mohamed-U3?label=Followers&style=flat-square&color=34d399" alt="GitHub followers" />
  <img src="https://img.shields.io/badge/Location-Egypt-38bdf8?style=flat-square" alt="Location: Egypt" />
</p>

---

### 👋 About Me

I'm **Mohamed Yousry Ragab**, an **Embedded Systems & Hardware Design Engineer** at **Arab International Optronics** based in Egypt. I work across the full hardware–software stack—taking products from schematic capture, SPICE simulation, and multi-layer **KiCad PCB** layout through **real-time bare-metal / FreeRTOS firmware**, **IoT systems**, and **native Rust / Python** tooling.

- 🔧 **Hardware & PCB Design:** Power electronics (24V MOSFET H-bridges, active-balancing Li-Ion BMS, laser diode drivers), schematics, PCB layout, and circuit simulation in **KiCad** & **LTspice**.
- ⚙️ **Embedded Firmware:** Deterministic real-time control, closed-loop PID, bare-metal drivers, and wireless protocols on **STM32**, **ESP32**, and **AVR** with **C/C++** & **FreeRTOS**.
- 🏠 **IoT & Connected Products:** Production Home Assistant MQTT integrations, resilient Wi-Fi failover, live WebSocket UIs, ESP-NOW wearables, and dual OTA updates.
- 🎥 **Technical Education:** Publishing hands-on electronics and embedded engineering tutorials on [**@ArduinoWithU3**](https://www.youtube.com/@ArduinoWithU3).
- 🎯 **Engineering Philosophy:** *Pick the right tool for the layer—deterministic C/C++ on silicon, clean KiCad layouts on copper, and memory-safe Rust or Python on the host.*

---

### 🚀 Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/Haptic"><strong>🦯 Haptic — Assistive Wearable</strong></a><br/>
      Multi-MCU wearable for visually impaired users: 3D-printed headset (<code>ESP32-S3</code>, 3× <code>VL53L0X</code> ToF, <code>MPU6050</code> fall detection, <code>ESP32-CAM</code>) paired over low-latency <code>ESP-NOW</code> with a LILYGO T-Watch for real-time haptic &amp; voice alerts.<br/><br/>
      <code>C++</code> <code>ESP32-S3</code> <code>ESP-NOW</code> <code>Wearable</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/Autotracking-with-camera"><strong>🎯 Camera Auto-Tracking System</strong></a><br/>
      Real-time pan/tilt object-tracking platform built on a 72 MHz <code>STM32F103C8T6</code> driving dual NEMA 17 steppers (<code>A4988</code>/<code>DRV8825</code>) with <code>FreeRTOS</code> task scheduling and closed-loop <code>PID</code> control.<br/><br/>
      <code>C++</code> <code>STM32</code> <code>FreeRTOS</code> <code>PID</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/HomeAssistance_ESP32C3Mini_Firmware"><strong>🏠 Home Assistant ESP32-C3 Relay Firmware</strong></a><br/>
      8-channel <code>ESP32-C3-MINI</code> smart relay firmware with MQTT Auto-Discovery, <code>15s</code> LWT availability, non-blocking FreeRTOS broker probe, WebSocket Web UI, NVS persistence, auto Wi-Fi failover portal, and dual OTA.<br/><br/>
      <code>C++</code> <code>ESP32-C3</code> <code>MQTT</code> <code>FreeRTOS</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/H-bridge-PCB"><strong>⚡ 24V MOSFET H-Bridge Motor Driver PCB</strong></a><br/>
      Bidirectional DC motor driver PCB (<code>v2.1</code>) designed in KiCad with high-current <code>IRLZ44N</code> MOSFETs (47A / 55V / 22mΩ), dual <code>IR2110</code> gate drivers, and onboard 24V → 15V/5V regulation.<br/><br/>
      <code>KiCad</code> <code>PCB</code> <code>IR2110</code> <code>Power Electronics</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/3S-parallel-Lithium-ion-Battery-charging-circuit"><strong>🔋 Modular Li-Ion Charger &amp; Active BMS</strong></a><br/>
      Complete KiCad battery management design combining a <code>BQ24090</code> charger, <code>XB8889D</code> fault protection, and an inductor-based active cell balancer for safe multi-cell Li-Ion packs.<br/><br/>
      <code>KiCad</code> <code>BMS</code> <code>Li-Ion</code> <code>Hardware</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Mohamed-U3/U3Picasa"><strong>🖼️ U3Picasa — Native Rust Image Viewer</strong></a><br/>
      Single ~12 MB native Rust photo organizer &amp; smoked-glass viewer (zero Electron) scrolling 100,000+ photos at 60–144 FPS using <code>rayon</code>, SQLite WAL + FTS5 search, SIMD thumbnails, and non-destructive edits.<br/><br/>
      <code>Rust</code> <code>SQLite</code> <code>SIMD</code> <code>Cross-Platform</code>
    </td>
  </tr>
</table>

---

### 🛠️ Engineering Toolbox

| Domain | Technologies & Tools |
| :--- | :--- |
| **Languages** | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) ![C++](https://img.shields.io/badge/C++-004482?style=flat-square&logo=cplusplus&logoColor=white) ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white) |
| **Embedded & MCUs** | ![STM32](https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white) ![ESP32](https://img.shields.io/badge/ESP32_/_ESP8266-E7352C?style=flat-square&logo=espressif&logoColor=white) ![Arduino](https://img.shields.io/badge/Arduino-00979D?style=flat-square&logo=arduino&logoColor=white) ![AVR](https://img.shields.io/badge/ATmega32_AVR-1E293B?style=flat-square) ![FreeRTOS](https://img.shields.io/badge/FreeRTOS-0F766E?style=flat-square) ![PlatformIO](https://img.shields.io/badge/PlatformIO-F5822A?style=flat-square&logo=platformio&logoColor=white) |
| **Hardware & EDA** | ![KiCad](https://img.shields.io/badge/KiCad-314CB0?style=flat-square&logo=kicad&logoColor=white) ![LTspice](https://img.shields.io/badge/LTspice-0067B9?style=flat-square) ![Proteus](https://img.shields.io/badge/Proteus-1B4F72?style=flat-square) ![PCB Design](https://img.shields.io/badge/PCB_Layout-0EA5E9?style=flat-square) ![Power Electronics](https://img.shields.io/badge/Power_Electronics-10B981?style=flat-square) |
| **IoT, Cloud & Dev** | ![Home Assistant](https://img.shields.io/badge/Home_Assistant-18BCF2?style=flat-square&logo=homeassistant&logoColor=white) ![MQTT](https://img.shields.io/badge/MQTT-660066?style=flat-square&logo=mqtt&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white) ![Firebase](https://img.shields.io/badge/Firebase-FFCA28?style=flat-square&logo=firebase&logoColor=black) |

---

### 📊 GitHub Analytics

<p align="center">
  <img src="./assets/stats.svg" alt="Mohamed-U3 GitHub Overview and Most Used Languages" width="100%" />
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Mohamed-U3&theme=tokyonight&background=0f172a&border=1e293b&ring=38bdf8&fire=34d399&currStreakLabel=38bdf8" alt="GitHub Streak" />
</p>
