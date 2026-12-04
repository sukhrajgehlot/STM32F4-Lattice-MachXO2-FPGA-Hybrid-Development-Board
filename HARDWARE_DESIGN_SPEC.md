# STM32 NUCLEO-F411RE Hardware Design Specification & User Guide

**Document Revision:** 1.0  
**Target MCU:** STM32F411RET6 (Arm Cortex-M4 @ 100MHz, 512KB Flash, 128KB SRAM)  
**Board Dimension:** 70.0 mm x 54.0 mm  
**PCB Layer Count:** 2-Layer (1.6mm FR4, 1oz Copper, Lead-Free HASL / ENIG)  
**Compatible Standard:** Arduino Uno Revision 3 & STMicroelectronics Morpho Connector  

---

## 1. Executive Summary & Design Highlights
This project delivers a complete, real-world, production-ready KiCad PCB design for the STM32 Nucleo-F411RE development board. It encompasses everything from the electrical schematic to PCB routing, DRC validation, Gerber file generation, Bill of Materials (BOM), and Pick-and-Place (CPL) centroid data.

Key architectural features:
1. **Modern Power & Connectivity:** Replaced legacy USB Mini-B with a modern USB Type-C interface, equipped with CC1/CC2 5.1kΩ pull-down resistors for standard UFP negotiation, 500mA PTC polyfuse protection, and USBLC6-2SC6 low-capacitance ESD clamp array.
2. **Ultra-Low Noise Power Regulation:** On-board Diodes Inc AP2112K-3.3 (or AMS1117-3.3) 600mA low-dropout linear regulator providing clean 3.3V power with 10µF input and 22µF output ceramic capacitors.
3. **Decoupling & Core Stability:**
   - Dedicated 100nF high-frequency ceramic capacitor adjacent to every single VDD pin (VDD_1, VDD_2, VDD_3, VDD_4).
   - Low-ESR 4.7µF ceramic capacitor dedicated to pin 30 (`VCAP1`), meeting ST's strict core regulator stability requirement.
   - Separate analog domain (`VDDA`/`VSSA`) isolated through a 600Ω@100MHz SMD ferrite bead and dual filter caps (1µF + 10nF).
4. **Dual Crystal Precision Clocks:**
   - **HSE:** 8.000 MHz fundamental crystal with dual 20pF C0G capacitors.
   - **LSE:** 32.768 kHz RTC crystal with dual 12pF C0G capacitors for ultra-low power standby and real-time clock tracking.
5. **Standard Connectors & Debug:**
   - **SWD Header:** 6-pin 2.54mm connector (VDD, SWCLK, GND, SWDIO, NRST, SWO) compatible with ST-LINK, J-Link, and DAPLink.
   - **Arduino Uno R3:** Headers CN6 (Power), CN8 (Analog), CN9 (Digital Low), CN5 (Digital High).
   - **ST Morpho:** Dual-row 2x19 (38 pins each) headers breaking out all 64 pins of the MCU.
6. **User Interaction:**
   - Blue User Push Button (PC13) with RC debouncing (10kΩ pull-up + 100nF).
   - Black System Reset Button (NRST) with filter capacitor.
   - Boot0 button/jumper for STM32 system memory DFU bootloader.
   - User Green LED (PA5 / Arduino D13) and Power 3.3V Green LED.

---

## 2. Electrical Schematic Architecture

### 2.1 Power Distribution Tree
```
 USB Type-C (5V) ---> [ 500mA Polyfuse ] ---> [ SS14 Schottky ] ---> +5V Bus
                                                                        |
                                                    +-------------------+
                                                    |
                                            [ AP2112K-3.3 LDO ]
                                                    |
                        +---------------------------+---------------------------+
                        |                           |                           |
                 [ +3.3V Digital ]           [ Ferrite Bead ]             [ Arduino IOREF ]
                        |                           |
                +-------+-------+             [ VDDA Analog ]
                |       |       |                   |
               VDD1   VDD2    VDD3/4           1uF + 10nF Filter
```

### 2.2 Microcontroller Pinout Assignment (LQFP-64)
| Pin # | Pin Name | Net Name | Function / Peripheral Connection |
|:-----:|:---------|:---------|:---------------------------------|
| 1 | VBAT | +3V3 | Backup power supply (decoupled with 100nF C1) |
| 2 | PC13 | B1_USER | User Push Button B1 with 10k pull-up & 100nF debounce |
| 3 | PC14 | OSC32_IN | 32.768 kHz Low Speed External Crystal |
| 4 | PC15 | OSC32_OUT | 32.768 kHz Low Speed External Crystal |
| 5 | PH0 | OSC_IN | 8.000 MHz High Speed External Crystal |
| 6 | PH1 | OSC_OUT | 8.000 MHz High Speed External Crystal |
| 7 | NRST | NRST | Reset Button B2 with 10k pull-up & 100nF filter |
| 8 | PC0 | ARD_A5 | Arduino Analog Input A5 |
| 9 | PC1 | ARD_A4 | Arduino Analog Input A4 |
| 12 | VSSA | GND | Analog Ground reference |
| 13 | VDDA | VDDA | Analog Power supply via Ferrite Bead L1 + 1uF + 10nF |
| 14 | PA0 | ARD_A0 | Arduino Analog Input A0 / WKUP |
| 15 | PA1 | ARD_A1 | Arduino Analog Input A1 |
| 16 | PA2 | ARD_D1_TX | Arduino D1 / USART2 TX |
| 17 | PA3 | ARD_D0_RX | Arduino D0 / USART2 RX |
| 18 | VSS_1 | GND | Digital Ground |
| 19 | VDD_1 | +3V3 | Digital Power supply (100nF C10) |
| 20 | PA4 | ARD_A2 | Arduino Analog Input A2 |
| 21 | PA5 | LED_USER | User Green LED LD2 / Arduino D13 / SPI1_SCK |
| 22 | PA6 | ARD_D12_MISO | Arduino D12 / SPI1 MISO |
| 23 | PA7 | ARD_D11_MOSI | Arduino D11 / SPI1 MOSI |
| 26 | PB0 | ARD_A3 | Arduino Analog Input A3 |
| 29 | PB10 | ARD_D6 | Arduino D6 (PWM) |
| 30 | VCAP1 | VCAP1 | **Internal 1.2V Core Regulator: 4.7µF Low-ESR Ceramic to GND** |
| 31 | VSS_2 | GND | Digital Ground |
| 32 | VDD_2 | +3V3 | Digital Power supply (100nF C12) |
| 38 | PC7 | ARD_D9 | Arduino D9 (PWM) |
| 41 | PA8 | ARD_D7 | Arduino D7 |
| 42 | PA9 | ARD_D8 | Arduino D8 / USART1 TX |
| 43 | PA10 | ARD_D2 | Arduino D2 / USART1 RX |
| 44 | PA11 | USB_D_N | USB Full Speed OTG D- (via 22Ω series resistor & ESD array) |
| 45 | PA12 | USB_D_P | USB Full Speed OTG D+ (via 22Ω series resistor & ESD array) |
| 46 | PA13 | SWDIO | Serial Wire Debug I/O (J1 Pin 4) |
| 47 | VSS_3 | GND | Digital Ground |
| 48 | VDD_3 | +3V3 | Digital Power supply (100nF C13) |
| 49 | PA14 | SWCLK | Serial Wire Debug Clock (J1 Pin 2) |
| 55 | PB3 | SWO | Serial Wire Viewer / Trace Output (J1 Pin 6) |
| 56 | PB4 | ARD_D5 | Arduino D5 (PWM) |
| 57 | PB5 | ARD_D4 | Arduino D4 |
| 58 | PB6 | ARD_D10_SS | Arduino D10 / SPI1 NSS |
| 60 | BOOT0 | BOOT0 | Boot configuration (10k pull-down to GND, button to +3.3V) |
| 61 | PB8 | ARD_D15_SCL | Arduino D15 / I2C1 SCL |
| 62 | PB9 | ARD_D14_SDA | Arduino D14 / I2C1 SDA |
| 63 | VSS_4 | GND | Digital Ground |
| 64 | VDD_4 | +3V3 | Digital Power supply (100nF C14 + 4.7uF Bulk C15) |

---

## 3. PCB Physical & Mechanical Layout

### 3.1 Stackup & Parameters
- **Board Outline:** 70.0 mm x 54.0 mm with 3.0 mm corner radius.
- **Substrate:** FR-4 standard, TG150, 1.6 mm thickness.
- **Copper Layers:** 2 layers, 1 oz (35 µm) finished thickness.
- **Solder Mask:** Matte Black or ST Blue, LPI (Liquid Photoimageable).
- **Silkscreen:** High contrast White, minimum 0.15 mm stroke width.
- **Surface Finish:** Lead-Free HASL or ENIG (Electroless Nickel Immersion Gold).
- **Minimum Trace / Space:** 0.25 mm (10 mil) for signals, 0.4 mm to 0.6 mm for power rails.
- **Minimum Drill:** 0.3 mm (via hole diameter), 0.6 mm annular via pad.
- **Mounting Holes:** 4x M3 (3.2 mm hole diameter, 6.0 mm copper ground pad ring).

### 3.2 Ground Planes & EMI Suppression
- **Top Layer (F.Cu):** Signal routing, power branches, local ground pours with thermal relief on pads.
- **Bottom Layer (B.Cu):** Continuous, uninterrupted Ground reference plane with cross-hatching and stitching vias.
- **Via Stitching:** Array of 0.3 mm / 0.6 mm vias tying top and bottom ground copper every 8-10 mm to minimize ground loops and return path inductance.

---

## 4. Fabrication & Assembly Pack (Deliverables)

| File Name | Description |
|:----------|:------------|
| `nucleo_f411re.kicad_pro` | KiCad 7 / 8 Project definition file |
| `nucleo_f411re.kicad_sch` | KiCad 7 / 8 Full Schematic with symbols & nets |
| `nucleo_f411re.kicad_pcb` | KiCad 7 / 8 Complete Board Layout with routing |
| `nucleo_f411re_gerbers.zip` | Complete RS-274X Gerber & Drill zip package |
| `gerbers/nucleo_f411re-F_Cu.gbr` | Top Copper routing layer |
| `gerbers/nucleo_f411re-B_Cu.gbr` | Bottom Copper ground plane layer |
| `gerbers/nucleo_f411re-F_Mask.gbr` | Top Solder Mask |
| `gerbers/nucleo_f411re-B_Mask.gbr` | Bottom Solder Mask |
| `gerbers/nucleo_f411re-F_Silkscreen.gbr` | Top Component legend & branding |
| `gerbers/nucleo_f411re-B_Silkscreen.gbr` | Bottom Silkscreen |
| `gerbers/nucleo_f411re-F_Paste.gbr` | Top Solder Paste (for SMT stencil) |
| `gerbers/nucleo_f411re-Edge_Cuts.gbr` | Board outline & cutout dimensions |
| `gerbers/nucleo_f411re.drl` | Excellon NC Drill file (PTH & NPTH holes) |
| `BOM_nucleo_f411re.csv` | Bill of Materials with LCSC part numbers |
| `CPL_nucleo_f411re.csv` | Pick & Place Centroid coordinates for SMT |
| `pcb_preview_top.svg` | High-resolution Top View vector graphic |
| `pcb_viewer.html` | Interactive web-based PCB viewer |

---

## 5. Manufacturing & Ordering Guide (e.g. JLCPCB / PCBWay)
1. **Upload Gerbers:** Go to your preferred PCB fabricator (JLCPCB, PCBWay, OSHPark) and upload `nucleo_f411re_gerbers.zip`.
2. **Select Parameters:**
   - Dimensions: 70 x 54 mm
   - Layers: 2
   - PCB Thickness: 1.6 mm
   - PCB Color: Blue (matches ST Nucleo style) or Black
   - Surface Finish: Lead-Free HASL or ENIG
3. **SMT Assembly (Optional):**
   - Upload `BOM_nucleo_f411re.csv` and `CPL_nucleo_f411re.csv`.
   - All passives and ICs in the BOM are standard LCSC parts stocked for pick-and-place assembly.
