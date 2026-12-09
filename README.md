# Star Trek Tricorder TS-120

![TRICORDER](./images/TS-120.png)

### A functional 3D-printed tricorder inspired by Star Trek: Strange New Worlds

This fan-made project brings the iconic Star Trek tricorder to life by combining a highly detailed 3D-printed replica with modern microcontroller technology, real-time sensor measurements and authentic retro-style scanner animations.

Powered by a Waveshare RP2350 microcontroller and programmed in MicroPython, the tricorder features five interactive operating modes. The project combines 3D printing, electronics, software development and a passion for the Star Trek universe.

The objective is to create not only a visually authentic replica, but also an interactive device that responds to its physical environment through integrated sensors.

## 1. 3D Model and Modified STL Files

The physical design of this tricorder is based on the excellent original 3D model created by **UniMatrixRed**, published under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

The original STL files are available on Printables:

[Star Trek Strange New Worlds Tricorder – UniMatrixRed](https://www.printables.com/model/1222143-star-trek-strange-new-worlds-tricorder)

To accommodate the microcontroller, display and additional electronic components, several elements of the original model have been modified.

This repository does not contain the complete original 3D model. Instead, it provides modified STL files designed to complement the original model.

To build the functional tricorder:

1. Download the original STL files from UniMatrixRed on Printables.
2. Download the modified STL files from the `stl` directory of this repository.
3. Replace the corresponding original elements with the modified versions.
4. Print the resulting set of components and assemble the tricorder.

### Required modifications

The following three modified elements are essential for integrating the electronic components:

| Element | Modification | Requirement |
|---|---|---|
| 1 | Adapted for electronics integration | Mandatory |
| 14 | Adapted for electronics integration | Mandatory |
| 22 | Adapted for electronics integration | Mandatory |
| All other modified elements | Cosmetic refinements | Optional |

**Elements 1, 14 and 22 must be replaced with the modified versions provided in this repository to accommodate the electronics.**

All other modified STL files contain cosmetic changes intended to improve the appearance of the tricorder. These modifications are optional and are not required for the operation of the electronics.

The modified STL files are released under the Creative Commons Attribution 4.0 International License (CC BY 4.0), with full credit to UniMatrixRed for the original design.

## 2. Professional 3D Printing

Special thanks go to **Maximilian Stiller** from **Max3DFactory**, who was responsible for the professional 3D printing of the individual components and helped achieve the realistic appearance of the finished tricorder.

His expertise, precision and attention to detail made a significant contribution to bringing this project to life.

[Max3DFactory – Professional 3D Printing](https://max3dfactory.de/)

<p>
    <img src="images/TRICORDER.jpg" alt="TRICORDER" width="450">
</p>

## 3. Hardware

The tricorder is built around the **Waveshare RP2350-Touch-LCD-2**, a compact microcontroller board featuring an integrated touchscreen and a six-axis inertial measurement unit (IMU).

The integrated sensors allow the tricorder to respond to physical movement, rotation and acceleration in real time. An internal temperature sensor and battery voltage monitoring provide additional functionality.

The compact hardware configuration allows the electronic components to be integrated into the modified 3D-printed enclosure.

### Required components

| Component | Purpose | Source |
|---|---|---|
| Waveshare RP2350-Touch-LCD-2 | Microcontroller, touchscreen and integrated sensors | [Waveshare](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2) |
| Push-button switch | Physical power control | [Amazon](https://www.amazon.de/dp/B0CB8D2HW3) |
| JST cables | Electrical connections | [Amazon](https://www.amazon.de/dp/B0CNW51GCZ) |
| Rechargeable battery | Portable power supply | [Amazon](https://www.amazon.de/dp/B0GJDBDY45) |

<p>
    <img src="images/ELEKTRONIK.jpg" alt="ELEKTRONIK" width="450">
</p>

### Technical specifications

| Specification | Description |
|---|---|
| Microcontroller | RP2350 |
| Display | 2-inch LCD touchscreen |
| Display resolution | 320 × 240 pixels in landscape orientation |
| Display controller | ST7789 |
| Touch controller | CST816D |
| Inertial measurement unit | QMI8658 |
| Accelerometer | Three axes (X, Y, Z) |
| Gyroscope | Three axes (X, Y, Z) |
| Temperature sensor | Internal RP2350 temperature sensor |
| Battery monitoring | Voltage-based charge level estimation |
| Programming language | MicroPython |
| User interface | Touchscreen-based mode selection |
| Operating modes | Five interactive scanner and system interfaces |

For detailed hardware specifications, pin assignments and firmware resources, please refer to the official Waveshare documentation:

[Waveshare RP2350-Touch-LCD-2 – Documentation and Resources](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2)

Before connecting the battery and switch, verify the electrical specifications, connector polarity and wiring against the manufacturer's documentation.

## 4. Tricorder Operating Modes

The tricorder features five interactive operating modes, combining fictional scanner interfaces inspired by Star Trek with actual sensor measurements.

Each tap on the touchscreen switches to the next operating mode.

### MEDICAL SCANNER

<p>
    <img src="images/MEDICAL.jpg" alt="MEDICAL SCANNER" width="450">
</p>

A simulated medical diagnostic interface inspired by the Star Trek universe.

Features:

- Six independently animated diagnostic indicators
- Simulated pulse and respiratory rate
- Humanoid classification display
- Smooth transitions between diagnostic readings
- Color-coded diagnostic scales

The MEDICAL SCANNER recreates the appearance of a fictional medical tricorder.

All medical readings are simulated for entertainment purposes. No actual medical or biological measurements are performed.

### AREA SCANNER

<p>
    <img src="images/AREA.jpg" alt="AREA SCANNER" width="450">
</p>

An animated radar-style interface combining fictional environmental scanning with real sensor data.

Features:

- Rotating radar sweep
- Simulated lifeform indicators
- Simulated unknown-object indicator
- Movement indication based on gyroscope measurements
- Approximate temperature indication
- LIVE and DEMO modes

The movement indication is derived from the integrated gyroscope. If the motion sensor is unavailable, the scanner switches to simulated movement data.

The temperature indication is derived from the internal RP2350 temperature sensor using an empirical calibration offset.

The radar visualization and lifeform detection are simulated. The temperature indication is an approximation rather than a calibrated ambient-temperature measurement.

### SIGNAL SCANNER

<p>
    <img src="images/SIGNAL.jpg" alt="SIGNAL SCANNER" width="450">
</p>

An oscilloscope-inspired interface that responds dynamically to physical movement.

Features:

- Three continuously animated signal traces for the X, Y and Z axes
- Sensor-driven changes in amplitude and waveform displacement
- Gravity-baseline filtering
- Real dynamic acceleration readings expressed in g
- Automatic sensor error indication

The animated carrier waves are combined with actual accelerometer measurements to create an interactive scanner experience.

Physical movement of the tricorder directly influences the displayed waveforms and numerical readings.

This mode does not detect external radio signals or electromagnetic radiation.

### MOTION SCANNER

<p>
    <img src="images/MOTION.jpg" alt="MOTION SCANNER" width="450">
</p>

A real-time visualization of the integrated accelerometer and gyroscope.

Features:

- Three-axis acceleration measurements
- Three-axis angular velocity measurements
- Six animated bar graphs
- Green, yellow and red intensity indicators
- Automatic movement classification
- NORMAL MOVEMENT and CRITICAL MOVEMENT indicators

Unlike the simulated scanner interfaces, the MOTION SCANNER directly visualizes actual measurements from the integrated QMI8658 sensor.

Movement classification is based on configurable software thresholds that distinguish normal movement from sudden acceleration or rapid rotation.

The classification is intended for interactive visualization and does not constitute a safety-critical measurement.

### SYSTEM STATUS

<p>
    <img src="images/STATUS.jpg" alt="SYSTEM STATUS" width="450">
</p>

A system-monitoring interface combining a stylized tricorder schematic with battery monitoring.

Features:

- Animated tricorder schematic
- Estimated battery charge level
- Color-coded battery indicator
- Display status indicator
- Animated self-test sequence
- ALL SYSTEMS NORMAL and CHECK SYSTEMS indicators

The battery charge level is estimated from the measured battery voltage using an approximate single-cell LiPo discharge curve.

The system status indicator takes battery charge and IMU availability into account. The animated schematic and self-test sequence are visual effects rather than comprehensive hardware diagnostics.

### Overview of operating modes

| Operating mode | Real sensor measurements | Simulated elements |
|---|---|---|
| MEDICAL SCANNER | None | Medical diagnostic readings |
| AREA SCANNER | Movement and approximate temperature | Radar sweep and lifeform detection |
| SIGNAL SCANNER | Dynamic acceleration | Animated carrier waves |
| MOTION SCANNER | Acceleration and angular velocity | Visual presentation of sensor readings |
| SYSTEM STATUS | Battery voltage | Schematic and self-test animation |

## 5. Software

The software is written in MicroPython and provided in the `software` directory of this repository.

The modular software architecture separates hardware communication, individual scanner modes and the central application launcher.

All five operating modes share a single 320 × 240 RGB565 framebuffer, reducing memory consumption and enabling smooth transitions between the different scanner interfaces.

The complete application consists of nine Python scripts.

### Hardware drivers and display adapter

| File | Description |
|---|---|
| `LCD.py` | Original Waveshare driver for the ST7789 LCD and CST816D touchscreen. Provides display initialization, SPI communication and basic display operations. |
| `qmi8658.py` | Driver for the integrated QMI8658 inertial measurement unit. Reads three-axis acceleration and angular velocity via I²C. |
| `lcd_adapter.py` | Project-specific display adapter that configures landscape orientation, provides a shared RGB565 framebuffer and handles color conversion and display updates. |

The `LCD.py` file is the original hardware driver developed and provided by **Waveshare** as part of the software resources accompanying the RP2350-Touch-LCD-2 microcontroller.

It is included to simplify the installation process and is explicitly identified as third-party software.

Full credit for the original driver goes to Waveshare.

The original driver and additional hardware resources are available from the manufacturer:

[Waveshare RP2350-Touch-LCD-2 – Documentation and Software Resources](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2)

### Tricorder operating modes

| File | Description |
|---|---|
| `tricorder_med.py` | Implements the simulated medical scanner, including animated diagnostic indicators, pulse and respiratory rate. |
| `tricorder_area.py` | Implements the radar-style area scanner, simulated lifeform indicators, temperature estimation and movement visualization. |
| `tricorder_sig.py` | Implements the animated signal scanner with real-time, accelerometer-driven waveforms and dynamic acceleration readings. |
| `tricorder_motion.py` | Implements the motion scanner using real accelerometer and gyroscope measurements, including threshold-based movement classification. |
| `tricorder_status.py` | Implements the system status interface, battery charge estimation and animated system indicators. |

### Main application

| File | Description |
|---|---|
| `main.py` | Central application launcher. Initializes the hardware, manages touchscreen input, coordinates all five operating modes and controls the main rendering loop. |

The software automatically starts in MEDICAL SCANNER mode after a five-second startup delay.

The touchscreen allows the user to cycle through all five operating modes without restarting the device.

**MEDICAL → AREA → SIGNAL → MOTION → SYSTEM STATUS → MEDICAL**

### Software architecture

The application is organized into three functional layers:

- **Hardware layer:** Display communication, framebuffer management and sensor communication.
- **Application layer:** Five independent modules implementing the individual tricorder operating modes.
- **Control layer:** Central application launcher responsible for hardware initialization, touchscreen interaction, mode selection and rendering.

This modular architecture makes it possible to modify individual scanner interfaces, adjust sensor thresholds or implement additional operating modes without redesigning the entire application.

## 6. Software Installation

The easiest way to install the tricorder software on the RP2350 microcontroller is to use **Thonny**, a free and beginner-friendly Python IDE with integrated MicroPython support.

[Download Thonny](https://thonny.org/)

### Step 1 – Install Thonny

Download and install Thonny on your computer.

Thonny is available for Windows, macOS and Linux.

### Step 2 – Prepare the microcontroller

Connect the Waveshare RP2350-Touch-LCD-2 to your computer via USB.

If compatible MicroPython firmware is not already installed, follow the firmware installation instructions provided in the official Waveshare documentation.

[Waveshare MicroPython Documentation](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2)

### Step 3 – Configure Thonny

Open Thonny and select the appropriate MicroPython interpreter and USB connection for the RP2350 microcontroller.

Verify that the connection is working by accessing the MicroPython shell.

### Step 4 – Download the Python scripts

Download all nine Python scripts from the `software` directory of this repository:

- `LCD.py`
- `qmi8658.py`
- `lcd_adapter.py`
- `tricorder_med.py`
- `tricorder_area.py`
- `tricorder_sig.py`
- `tricorder_motion.py`
- `tricorder_status.py`
- `main.py`

Make sure that all filenames remain unchanged, including uppercase and lowercase characters.

### Step 5 – Transfer the software

Using Thonny, transfer all nine Python scripts to the root directory of the microcontroller's filesystem.

The scripts must be located in the same directory so that the main application can import the required modules.

It is recommended to transfer `main.py` last.

### Step 6 – Start the tricorder

Restart the microcontroller.

The `main.py` script is executed automatically when the microcontroller starts. After a five-second startup delay, the tricorder displays the MEDICAL SCANNER.

Tap the touchscreen to switch between the five operating modes.

To interrupt the running application for development or debugging, use the Stop button in Thonny or press Ctrl+C in the MicroPython shell.

### Additional software resources

- [Thonny – Python IDE](https://thonny.org/)
- [MicroPython – Python for Microcontrollers](https://micropython.org/)
- [Waveshare RP2350-Touch-LCD-2 – Documentation](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2)

## 7. Repository Structure

The repository is organized into three main directories:

| Directory | Contents |
|---|---|
| `images/` | Project photographs, technical drawings and scanner interface images |
| `stl/` | Modified STL files for electronics integration and cosmetic refinements |
| `software/` | MicroPython application, hardware drivers and scanner modules |

The original, unmodified STL files must be obtained separately from UniMatrixRed on Printables.

## 8. Acknowledgements

This project would not have been possible without the work and contributions of the following creators, companies and communities:

**UniMatrixRed**

Creator of the original Star Trek: Strange New Worlds tricorder 3D model, which provides the foundation for the physical design of this project.

[Original 3D Model on Printables](https://www.printables.com/model/1222143-star-trek-strange-new-worlds-tricorder)

**Maximilian Stiller / Max3DFactory**

Professional 3D printing of the individual components and a significant contribution to the realistic appearance of the finished tricorder.

[Max3DFactory](https://max3dfactory.de/)

**Waveshare**

Manufacturer of the RP2350-Touch-LCD-2 microcontroller board and developer of the original LCD hardware driver.

[Waveshare](https://www.waveshare.com/)

**MicroPython Community**

Development and maintenance of the MicroPython programming environment.

[MicroPython](https://micropython.org/)

**Thonny Development Team**

Development of an accessible and user-friendly Python IDE with integrated MicroPython support.

[Thonny](https://thonny.org/)

## 9. License

This repository contains modified 3D models, project-specific software and third-party software. Different licensing conditions apply to these components.

### 3D Models – CC BY 4.0

The original 3D model, **Star Trek Strange New Worlds Tricorder**, was created by **UniMatrixRed** and released under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

- Original creator: UniMatrixRed
- Original model: [Star Trek Strange New Worlds Tricorder](https://www.printables.com/model/1222143-star-trek-strange-new-worlds-tricorder)
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

The modified STL files provided in this repository are derived from the original model and are also released under the CC BY 4.0 license.

Modifications by Dennis Klinkhammer:

- Elements 1, 14 and 22: Structural modifications to accommodate the microcontroller and electronic components.
- All other modified elements: Cosmetic refinements to improve the appearance of the tricorder.

Full credit for the original 3D model and its design goes to UniMatrixRed.

### Project-specific Software – MIT License

The project-specific MicroPython software developed for the Star Trek Tricorder TS-120 is released under the MIT License.

Copyright (c) 2026 Dennis Klinkhammer

The MIT License applies to the following project-specific Python scripts:

- `qmi8658.py`
- `lcd_adapter.py`
- `tricorder_med.py`
- `tricorder_area.py`
- `tricorder_sig.py`
- `tricorder_motion.py`
- `tricorder_status.py`
- `main.py`

See the MIT license file in the `software` directory for the complete license terms.

### Third-party Software – Waveshare LCD Driver

The `LCD.py` file is the original hardware driver developed and provided by Waveshare as part of the software resources accompanying the RP2350-Touch-LCD-2 microcontroller.

Full credit for this driver goes to Waveshare.

The file is explicitly excluded from this project's MIT License. No ownership or independent licensing rights over the original driver are claimed.

The applicable third-party licensing terms remain unaffected. No explicit redistribution license for the original driver has been identified.

Original source:

[Waveshare RP2350-Touch-LCD-2 – Documentation and Software Resources](https://www.waveshare.com/wiki/RP2350-Touch-LCD-2)

### License overview

| Component | License / Attribution |
|---|---|
| Original 3D model | CC BY 4.0 – UniMatrixRed |
| Modified STL files | CC BY 4.0 – Dennis Klinkhammer, based on the original model by UniMatrixRed |
| Project-specific MicroPython software | MIT License – Dennis Klinkhammer |
| Original `LCD.py` driver | Third-party software – Waveshare; excluded from the MIT License |

## 10. Disclaimer

This is an unofficial, fan-made project inspired by Star Trek: Strange New Worlds. The tricorder is intended as an interactive replica, a technical demonstration and an educational electronics project. It is not a medical device, a calibrated scientific measurement instrument or a safety-critical monitoring system.

Star Trek and all associated names, designs and trademarks belong to their respective rights holders. This project is not affiliated with or endorsed by the official Star Trek franchise.

The licenses applicable to the 3D models and software do not grant rights to third-party trademarks or other protected intellectual property.

---

**Live long and prosper. 🖖**
