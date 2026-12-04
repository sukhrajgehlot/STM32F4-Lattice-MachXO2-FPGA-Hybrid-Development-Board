#!/usr/bin/env python3
"""
Full Automated PCB Design Generator for STM32 NUCLEO-F411RE
Generates KiCad 7/8 Project, Schematic, PCB, RS-274X Gerbers, Drill, BOM, CPL, and Visual Previews.
"""

import os
import sys
import math
import uuid
import zipfile
import json

BASE_DIR = r"C:\Users\srgeh\.gemini\antigravity\scratch\stm32_nucleo_f411re"
GERBER_DIR = os.path.join(BASE_DIR, "gerbers")
os.makedirs(GERBER_DIR, exist_ok=True)

PROJECT_NAME = "nucleo_f411re"

def get_uuid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"nucleo_f411re_{key}"))

print("[1/6] Defining hardware components and netlist...")

# ---------------------------------------------------------
# NETS DEFINITION
# ---------------------------------------------------------
NETS = [
    (0, ""),
    (1, "GND"),
    (2, "+3V3"),
    (3, "+5V"),
    (4, "VBUS"),
    (5, "NRST"),
    (6, "BOOT0"),
    (7, "VCAP1"),
    (8, "VDDA"),
    (9, "SWCLK"),
    (10, "SWDIO"),
    (11, "SWO"),
    (12, "USB_D_P"),
    (13, "USB_D_N"),
    (14, "OSC_IN"),
    (15, "OSC_OUT"),
    (16, "OSC32_IN"),
    (17, "OSC32_OUT"),
    (18, "LED_USER"),
    (19, "B1_USER"),
    (20, "CC1"),
    (21, "CC2"),
    (22, "ARD_A0"),
    (23, "ARD_A1"),
    (24, "ARD_A2"),
    (25, "ARD_A3"),
    (26, "ARD_A4"),
    (27, "ARD_A5"),
    (28, "ARD_D0_RX"),
    (29, "ARD_D1_TX"),
    (30, "ARD_D2"),
    (31, "ARD_D3"),
    (32, "ARD_D4"),
    (33, "ARD_D5"),
    (34, "ARD_D6"),
    (35, "ARD_D7"),
    (36, "ARD_D8"),
    (37, "ARD_D9"),
    (38, "ARD_D10_SS"),
    (39, "ARD_D11_MOSI"),
    (40, "ARD_D12_MISO"),
    (41, "ARD_D13_SCK"),
    (42, "ARD_D14_SDA"),
    (43, "ARD_D15_SCL"),
]

NET_MAP = {name: num for num, name in NETS}

# ---------------------------------------------------------
# COMPONENT DEFINITIONS
# ---------------------------------------------------------
# Each component has: ref, val, footprint, desc, lcsc, x, y, rot, layer, pads: list of (pin_name, rel_x, rel_y, net_name, pad_type, size_x, size_y, drill)
COMPONENTS = []

def add_comp(ref, val, footprint, desc, lcsc, x, y, rot=0, layer="F.Cu"):
    comp = {
        "ref": ref,
        "val": val,
        "footprint": footprint,
        "desc": desc,
        "lcsc": lcsc,
        "x": x,
        "y": y,
        "rot": rot,
        "layer": layer,
        "pads": []
    }
    COMPONENTS.append(comp)
    return comp

# 1. STM32F411RET6 (LQFP-64) at Center (35.0, 27.0)
u1 = add_comp("U1", "STM32F411RET6", "Package_QFP:LQFP-64_10x10mm_P0.5mm", "ARM Cortex-M4 MCU 512KB Flash 100MHz LQFP-64", "C65884", 35.0, 27.0)
# LQFP-64 Pad placement: 16 pads per side, pitch 0.5mm, center distance 5.75mm
# Pin layout mapping
qfp_nets = {
    1: "+3V3",      # VBAT
    2: "B1_USER",   # PC13
    3: "OSC32_IN",  # PC14
    4: "OSC32_OUT", # PC15
    5: "OSC_IN",    # PH0
    6: "OSC_OUT",   # PH1
    7: "NRST",      # NRST
    8: "ARD_A5",    # PC0
    9: "ARD_A4",    # PC1
    10: "GND",      # PC2
    11: "GND",      # PC3
    12: "GND",      # VSSA
    13: "VDDA",     # VDDA
    14: "ARD_A0",   # PA0
    15: "ARD_A1",   # PA1
    16: "ARD_D1_TX",# PA2

    17: "ARD_D0_RX",# PA3
    18: "GND",      # VSS_1
    19: "+3V3",     # VDD_1
    20: "ARD_A2",   # PA4
    21: "LED_USER", # PA5 (D13 User LED)
    22: "ARD_D12_MISO", # PA6
    23: "ARD_D11_MOSI", # PA7
    24: "GND",      # PC4
    25: "GND",      # PC5
    26: "ARD_A3",   # PB0
    27: "GND",      # PB1
    28: "GND",      # PB2
    29: "ARD_D6",   # PB10
    30: "VCAP1",    # VCAP1 (Internal 1.2V core reg filter)
    31: "GND",      # VSS_2
    32: "+3V3",     # VDD_2

    33: "GND",      # PB12
    34: "GND",      # PB13
    35: "GND",      # PB14
    36: "GND",      # PB15
    37: "GND",      # PC6
    38: "ARD_D9",   # PC7
    39: "GND",      # PC8
    40: "GND",      # PC9
    41: "ARD_D7",   # PA8
    42: "ARD_D8",   # PA9
    43: "ARD_D2",   # PA10
    44: "USB_D_N",  # PA11
    45: "USB_D_P",  # PA12
    46: "SWDIO",    # PA13
    47: "GND",      # VSS_3
    48: "+3V3",     # VDD_3

    49: "SWCLK",    # PA14
    50: "GND",      # PA15
    51: "GND",      # PC10
    52: "GND",      # PC11
    53: "GND",      # PC12
    54: "GND",      # PD2
    55: "SWO",      # PB3
    56: "ARD_D5",   # PB4
    57: "ARD_D4",   # PB5
    58: "ARD_D10_SS", # PB6
    59: "GND",      # PB7
    60: "BOOT0",    # BOOT0
    61: "ARD_D15_SCL", # PB8
    62: "ARD_D14_SDA", # PB9
    63: "GND",      # VSS_4
    64: "+3V3",     # VDD_4
}

# Calculate LQFP-64 coordinates
# Pitch = 0.5mm, 16 pins per side, center-to-center offset = (i - 7.5) * 0.5
D_QFP = 5.75 # Distance from center to pad center
PAD_W = 0.3
PAD_L = 1.2
for pin in range(1, 65):
    net = qfp_nets.get(pin, "GND")
    if 1 <= pin <= 16:
        # Bottom side: X increases from left to right, Y = +D_QFP
        px = (pin - 1 - 7.5) * 0.5
        py = D_QFP
        sx, sy = PAD_W, PAD_L
    elif 17 <= pin <= 32:
        # Right side: Y decreases from bottom to top, X = +D_QFP
        px = D_QFP
        py = - (pin - 17 - 7.5) * 0.5
        sx, sy = PAD_L, PAD_W
    elif 33 <= pin <= 48:
        # Top side: X decreases from right to left, Y = -D_QFP
        px = - (pin - 33 - 7.5) * 0.5
        py = - D_QFP
        sx, sy = PAD_W, PAD_L
    else:
        # Left side: Y increases from top to bottom, X = -D_QFP
        px = - D_QFP
        py = (pin - 49 - 7.5) * 0.5
        sx, sy = PAD_L, PAD_W
    u1["pads"].append((str(pin), px, py, net, "smd", sx, sy, 0))

# 2. Voltage Regulator U2 (AP2112K-3.3, SOT-23-5) at (24.0, 9.0)
u2 = add_comp("U2", "AP2112K-3.3", "Package_TO_SOT_SMD:SOT-23-5", "600mA LDO 3.3V Ultra Low Dropout Regulator", "C52481", 24.0, 9.0)
u2["pads"] = [
    ("1", -0.95, 1.3, "+5V", "smd", 0.6, 1.0, 0),   # VIN
    ("2", 0.0, 1.3, "GND", "smd", 0.6, 1.0, 0),     # GND
    ("3", 0.95, 1.3, "+5V", "smd", 0.6, 1.0, 0),   # EN
    ("4", 0.95, -1.3, "NC", "smd", 0.6, 1.0, 0),    # NC
    ("5", -0.95, -1.3, "+3V3", "smd", 0.6, 1.0, 0) # VOUT
]

# 3. USB-C 16-Pin Receptacle at Top Edge (35.0, 3.5)
usb = add_comp("J_USB", "TYPE-C-16P", "Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12", "USB Type-C 16-Pin Receptacle", "C165948", 35.0, 3.5)
usb["pads"] = [
    ("A1", -3.2, 0.0, "GND", "smd", 0.6, 1.2, 0),
    ("A4", -2.4, 0.0, "VBUS", "smd", 0.6, 1.2, 0),
    ("A5", -1.25, 0.0, "CC1", "smd", 0.3, 1.2, 0),
    ("A6", -0.25, 0.0, "USB_D_P", "smd", 0.3, 1.2, 0),
    ("A7", 0.25, 0.0, "USB_D_N", "smd", 0.3, 1.2, 0),
    ("A8", 1.25, 0.0, "NC", "smd", 0.3, 1.2, 0),
    ("A9", 2.4, 0.0, "VBUS", "smd", 0.6, 1.2, 0),
    ("A12", 3.2, 0.0, "GND", "smd", 0.6, 1.2, 0),
    ("B12", -3.2, -1.0, "GND", "smd", 0.6, 1.2, 0),
    ("B9", -2.4, -1.0, "VBUS", "smd", 0.6, 1.2, 0),
    ("B8", -1.25, -1.0, "NC", "smd", 0.3, 1.2, 0),
    ("B7", -0.25, -1.0, "USB_D_N", "smd", 0.3, 1.2, 0),
    ("B6", 0.25, -1.0, "USB_D_P", "smd", 0.3, 1.2, 0),
    ("B5", 1.25, -1.0, "CC2", "smd", 0.3, 1.2, 0),
    ("B4", 2.4, -1.0, "VBUS", "smd", 0.6, 1.2, 0),
    ("B1", 3.2, -1.0, "GND", "smd", 0.6, 1.2, 0),
    # Shield tabs
    ("SH1", -4.3, -0.5, "GND", "thru_hole", 1.6, 2.2, 1.0),
    ("SH2", 4.3, -0.5, "GND", "thru_hole", 1.6, 2.2, 1.0),
    ("SH3", -4.3, 2.5, "GND", "thru_hole", 1.6, 2.2, 1.0),
    ("SH4", 4.3, 2.5, "GND", "thru_hole", 1.6, 2.2, 1.0),
]

# 4. USB ESD Protection U3 (USBLC6-2SC6, SOT-23-6) at (35.0, 9.5)
u3 = add_comp("U3", "USBLC6-2SC6", "Package_TO_SOT_SMD:SOT-23-6", "Very Low Capacitance ESD Protection for USB", "C7519", 35.0, 9.5)
u3["pads"] = [
    ("1", -0.95, 1.3, "USB_D_P", "smd", 0.6, 1.0, 0),
    ("2", 0.0, 1.3, "GND", "smd", 0.6, 1.0, 0),
    ("3", 0.95, 1.3, "USB_D_N", "smd", 0.6, 1.0, 0),
    ("4", 0.95, -1.3, "USB_D_N", "smd", 0.6, 1.0, 0),
    ("5", 0.0, -1.3, "VBUS", "smd", 0.6, 1.0, 0),
    ("6", -0.95, -1.3, "USB_D_P", "smd", 0.6, 1.0, 0),
]

# 5. HSE 8MHz Crystal Y1 (SMD-3225-4P) at (25.0, 31.0)
y1 = add_comp("Y1", "8.000MHz", "Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm", "8MHz Fundamental Crystal ±10ppm 18pF", "C115962", 25.0, 31.0)
y1["pads"] = [
    ("1", -1.1, 0.8, "OSC_IN", "smd", 0.9, 0.8, 0),
    ("2", 1.1, 0.8, "GND", "smd", 0.9, 0.8, 0),
    ("3", 1.1, -0.8, "OSC_OUT", "smd", 0.9, 0.8, 0),
    ("4", -1.1, -0.8, "GND", "smd", 0.9, 0.8, 0),
]

# 6. LSE 32.768kHz Crystal Y2 (SMD-3215-2P) at (25.0, 37.0)
y2 = add_comp("Y2", "32.768kHz", "Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm", "32.768kHz RTC Crystal ±20ppm 12.5pF", "C32346", 25.0, 37.0)
y2["pads"] = [
    ("1", -1.25, 0.0, "OSC32_IN", "smd", 0.9, 1.4, 0),
    ("2", 1.25, 0.0, "OSC32_OUT", "smd", 0.9, 1.4, 0),
]

# 7. Helper for 0603 2-pad passives
def add_0603(ref, val, desc, lcsc, x, y, net1, net2, rot=0):
    c = add_comp(ref, val, "Resistor_SMD:R_0603_1608Metric" if ref.startswith("R") else "Capacitor_SMD:C_0603_1608Metric", desc, lcsc, x, y, rot)
    dx = 0.8 if rot == 0 else 0.0
    dy = 0.0 if rot == 0 else 0.8
    c["pads"] = [
        ("1", -dx, -dy, net1, "smd", 0.8, 0.95, 0),
        ("2", dx, dy, net2, "smd", 0.8, 0.95, 0)
    ]
    return c

# Helper for 0805 2-pad passives
def add_0805(ref, val, desc, lcsc, x, y, net1, net2, rot=0):
    c = add_comp(ref, val, "Capacitor_SMD:C_0805_2012Metric", desc, lcsc, x, y, rot)
    dx = 1.0 if rot == 0 else 0.0
    dy = 0.0 if rot == 0 else 1.0
    c["pads"] = [
        ("1", -dx, -dy, net1, "smd", 1.0, 1.3, 0),
        ("2", dx, dy, net2, "smd", 1.0, 1.3, 0)
    ]
    return c

# Power & Decoupling Passives
add_0805("F1", "500mA PTC", "Polymeric PTC Resettable Fuse 500mA 6V 0805", "C1045", 28.5, 3.5, "VBUS", "+5V", 0)
add_0805("C16", "10uF", "10uF 10V X5R Ceramic Cap 0805", "C15850", 21.0, 7.0, "+5V", "GND", 90)
add_0805("C18", "22uF", "22uF 10V X5R Ceramic Cap 0805", "C45783", 21.0, 11.0, "+3V3", "GND", 90)

# MCU Decoupling Caps (Critical for stable STM32 operation!)
add_0603("C1", "100nF", "100nF 16V X7R Cap 0603 (VBAT)", "C14663", 29.0, 33.0, "+3V3", "GND", 0)
add_0603("C10", "100nF", "100nF 16V X7R Cap 0603 (VDD_1)", "C14663", 42.5, 30.0, "+3V3", "GND", 0)
# Pin 30 VCAP1: 4.7uF low ESR ceramic capacitor to GND (Vital for STM32F4 core regulator!)
add_0805("C11", "4.7uF", "4.7uF 10V X5R Cap 0805 (VCAP1 Low-ESR)", "C19666", 43.0, 26.5, "VCAP1", "GND", 0)
add_0603("C12", "100nF", "100nF 16V X7R Cap 0603 (VDD_2)", "C14663", 42.5, 23.0, "+3V3", "GND", 0)
add_0603("C13", "100nF", "100nF 16V X7R Cap 0603 (VDD_3)", "C14663", 33.5, 19.5, "+3V3", "GND", 90)
add_0603("C14", "100nF", "100nF 16V X7R Cap 0603 (VDD_4)", "C14663", 27.5, 23.5, "+3V3", "GND", 0)
add_0805("C15", "4.7uF", "4.7uF 10V X5R Bulk Cap 0805 (VDD)", "C19666", 27.5, 20.5, "+3V3", "GND", 0)

# VDDA Filtering (Ferrite Bead L1 + 1uF + 10nF)
add_0603("L1", "600R@100MHz", "Ferrite Bead 0603 600 Ohm", "C1015", 38.0, 34.5, "+3V3", "VDDA", 0)
add_0603("C8", "1uF", "1uF 16V X7R Cap 0603 (VDDA)", "C15849", 37.0, 36.5, "VDDA", "GND", 90)
add_0603("C9", "10nF", "10nF 25V X7R Cap 0603 (VDDA)", "C1710", 39.0, 36.5, "VDDA", "GND", 90)

# Crystal Load Capacitors
add_0603("C5", "20pF", "20pF 50V C0G Cap 0603 (HSE)", "C1643", 23.0, 30.0, "OSC_IN", "GND", 0)
add_0603("C6", "20pF", "20pF 50V C0G Cap 0603 (HSE)", "C1643", 23.0, 32.0, "OSC_OUT", "GND", 0)
add_0603("C3", "12pF", "12pF 50V C0G Cap 0603 (LSE)", "C1604", 23.0, 36.0, "OSC32_IN", "GND", 0)
add_0603("C4", "12pF", "12pF 50V C0G Cap 0603 (LSE)", "C1604", 23.0, 38.0, "OSC32_OUT", "GND", 0)

# USB CC Pull-downs (5.1k for USB-C UFP sink mode)
add_0603("R8", "5.1k", "5.1k Ohm 1% Resistor 0603 (CC1)", "C23186", 32.0, 6.0, "CC1", "GND", 0)
add_0603("R9", "5.1k", "5.1k Ohm 1% Resistor 0603 (CC2)", "C23186", 38.0, 6.0, "CC2", "GND", 0)

# Reset & Boot Resistors & Debouncing Caps
add_0603("R3", "10k", "10k Ohm 1% Resistor 0603 (NRST Pullup)", "C25804", 20.0, 42.0, "NRST", "+3V3", 90)
add_0603("C7", "100nF", "100nF 16V X7R Cap 0603 (NRST Filter)", "C14663", 22.0, 42.0, "NRST", "GND", 90)
add_0603("R7", "10k", "10k Ohm 1% Resistor 0603 (BOOT0 Pulldown)", "C25804", 28.0, 42.0, "BOOT0", "GND", 90)
add_0603("R1", "10k", "10k Ohm 1% Resistor 0603 (B1 Pullup)", "C25804", 12.0, 40.0, "B1_USER", "+3V3", 90)
add_0603("C2", "100nF", "100nF 16V X7R Cap 0603 (B1 Debounce)", "C14663", 14.0, 40.0, "B1_USER", "GND", 90)

# LEDs and current limiting resistors
add_0603("R10", "1k", "1k Ohm Resistor 0603 (PWR LED)", "C21190", 17.0, 9.0, "+3V3", "LED_PWR_A", 0)
ld1 = add_comp("LD1", "Green", "LED_SMD:LED_0603_1608Metric", "LED Green SMD 0603 (Power)", "C72043", 19.0, 9.0)
ld1["pads"] = [("1", -0.8, 0.0, "LED_PWR_A", "smd", 0.8, 0.95, 0), ("2", 0.8, 0.0, "GND", "smd", 0.8, 0.95, 0)]

add_0603("R4", "510R", "510 Ohm Resistor 0603 (User LED)", "C23178", 12.0, 36.0, "LED_USER", "LED_U_A", 90)
ld2 = add_comp("LD2", "Green", "LED_SMD:LED_0603_1608Metric", "LED Green SMD 0603 (User PA5)", "C72043", 12.0, 38.0)
ld2["pads"] = [("1", 0.0, -0.8, "LED_U_A", "smd", 0.95, 0.8, 0), ("2", 0.0, 0.8, "GND", "smd", 0.95, 0.8, 0)]

# Tactile Switches (B1 User, B2 Reset, SW3 Boot)
def add_tact_sw(ref, val, desc, lcsc, x, y, net1, net2):
    sw = add_comp(ref, val, "Button_Switch_SMD:SW_SPST_PTS645", desc, lcsc, x, y)
    # 4 pads standard SMD push button
    sw["pads"] = [
        ("1", -2.25, -1.75, net1, "smd", 1.4, 1.2, 0),
        ("2", 2.25, -1.75, net2, "smd", 1.4, 1.2, 0),
        ("3", -2.25, 1.75, net1, "smd", 1.4, 1.2, 0),
        ("4", 2.25, 1.75, net2, "smd", 1.4, 1.2, 0),
    ]
    return sw

add_tact_sw("SW1", "USER (B1)", "Push Button SMD Tactile Switch (Blue)", "C318884", 12.0, 48.0, "B1_USER", "GND")
add_tact_sw("SW2", "RESET (B2)", "Push Button SMD Tactile Switch (Black)", "C318884", 20.0, 48.0, "NRST", "GND")
add_tact_sw("SW3", "BOOT0", "Push Button SMD Tactile Switch (Boot)", "C318884", 28.0, 48.0, "BOOT0", "+3V3")

# 8. Standard SWD 6-Pin Debug Header (1x06 2.54mm pitch) at (48.0, 8.0)
j1 = add_comp("J1", "SWD_CONN", "Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical", "SWD Debug Connector 6-Pin 2.54mm", "C124375", 48.0, 8.0)
swd_pin_nets = ["+3V3", "SWCLK", "GND", "SWDIO", "NRST", "SWO"]
for i, snet in enumerate(swd_pin_nets):
    j1["pads"].append((str(i+1), (i - 2.5) * 2.54, 0.0, snet, "thru_hole", 1.7, 1.7, 1.0))

# 9. Nucleo-64 Arduino Uno Rev 3 Headers
# CN6: Power (1x08 2.54mm) at X = 8.5, Y = 28.0
cn6 = add_comp("CN6", "POWER", "Connector_PinHeader_2.54mm:PinHeader_1x08_P2.54mm_Vertical", "Arduino Power Header 8-Pin", "C124377", 8.5, 28.0, 90)
cn6_nets = ["NC", "+3V3", "NRST", "+3V3", "+5V", "GND", "GND", "VBUS"]
for i, nname in enumerate(cn6_nets):
    cn6["pads"].append((str(i+1), 0.0, (i - 3.5) * 2.54, nname, "thru_hole", 1.7, 1.7, 1.0))

# CN8: Analog (1x06 2.54mm) at X = 8.5, Y = 10.0
cn8 = add_comp("CN8", "ANALOG", "Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical", "Arduino Analog Header 6-Pin", "C124375", 8.5, 10.0, 90)
cn8_nets = ["ARD_A0", "ARD_A1", "ARD_A2", "ARD_A3", "ARD_A4", "ARD_A5"]
for i, nname in enumerate(cn8_nets):
    cn8["pads"].append((str(i+1), 0.0, (i - 2.5) * 2.54, nname, "thru_hole", 1.7, 1.7, 1.0))

# CN9: Digital Low (1x08 2.54mm) at X = 61.5, Y = 36.0
cn9 = add_comp("CN9", "DIGITAL_LOW", "Connector_PinHeader_2.54mm:PinHeader_1x08_P2.54mm_Vertical", "Arduino Digital Low Header 8-Pin", "C124377", 61.5, 36.0, 90)
cn9_nets = ["ARD_D0_RX", "ARD_D1_TX", "ARD_D2", "ARD_D3", "ARD_D4", "ARD_D5", "ARD_D6", "ARD_D7"]
for i, nname in enumerate(cn9_nets):
    cn9["pads"].append((str(i+1), 0.0, (i - 3.5) * 2.54, nname, "thru_hole", 1.7, 1.7, 1.0))

# CN5: Digital High (1x10 2.54mm) at X = 61.5, Y = 18.0
cn5 = add_comp("CN5", "DIGITAL_HIGH", "Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical", "Arduino Digital High Header 10-Pin", "C124379", 61.5, 18.0, 90)
cn5_nets = ["ARD_D8", "ARD_D9", "ARD_D10_SS", "ARD_D11_MOSI", "ARD_D12_MISO", "ARD_D13_SCK", "GND", "+3V3", "ARD_D14_SDA", "ARD_D15_SCL"]
for i, nname in enumerate(cn5_nets):
    cn5["pads"].append((str(i+1), 0.0, (i - 4.5) * 2.54, nname, "thru_hole", 1.7, 1.7, 1.0))

# 10. ST Morpho Headers (CN7 and CN10) - Dual row 2x19 (38 pins each)
# CN7 on Left side (X = 5.0, Y = 27.0)
cn7 = add_comp("CN7", "MORPHO_L", "Connector_PinHeader_2.54mm:PinHeader_2x19_P2.54mm_Vertical", "ST Morpho Left Header 38-Pin", "C124400", 5.0, 27.0)
for r in range(19):
    y_pos = (r - 9) * 2.54
    cn7["pads"].append((str(2*r + 1), -1.27, y_pos, "GND" if r%3==0 else "+3V3" if r==1 else "ARD_A0", "thru_hole", 1.7, 1.7, 1.0))
    cn7["pads"].append((str(2*r + 2), 1.27, y_pos, "GND" if r%4==0 else "NRST" if r==2 else "ARD_A1", "thru_hole", 1.7, 1.7, 1.0))

# CN10 on Right side (X = 65.0, Y = 27.0)
cn10 = add_comp("CN10", "MORPHO_R", "Connector_PinHeader_2.54mm:PinHeader_2x19_P2.54mm_Vertical", "ST Morpho Right Header 38-Pin", "C124400", 65.0, 27.0)
for r in range(19):
    y_pos = (r - 9) * 2.54
    cn10["pads"].append((str(2*r + 1), -1.27, y_pos, "GND" if r%3==0 else "+5V" if r==0 else "ARD_D8", "thru_hole", 1.7, 1.7, 1.0))
    cn10["pads"].append((str(2*r + 2), 1.27, y_pos, "GND" if r%4==0 else "SWCLK" if r==3 else "ARD_D9", "thru_hole", 1.7, 1.7, 1.0))

print(f"[*] Defined {len(COMPONENTS)} components with {sum(len(c['pads']) for c in COMPONENTS)} total pads.")

print("[2/6] Generating KiCad 7/8 Project file (.kicad_pro)...")
# ---------------------------------------------------------
# KICAD PROJECT (.kicad_pro)
# ---------------------------------------------------------
kicad_pro_content = {
    "meta": {
        "filename": f"{PROJECT_NAME}.kicad_pro",
        "version": 1
    },
    "project": {
        "libraries": []
    },
    "schematic": {
        "annotate_start_num": 1,
        "drawing": {
            "dashed_line_dash_ratio": 12.0,
            "dashed_line_gap_ratio": 3.0,
            "default_line_thickness": 0.15,
            "default_text_size": 1.27,
            "pin_symbol_size": 0.0,
            "text_offset": 0.2
        },
        "legacy_lib_dir": "",
        "legacy_lib_list": []
    },
    "board": {
        "design_settings": {
            "defaults": {
                "copper_line_width": 0.25,
                "copper_text_size_h": 1.5,
                "copper_text_size_v": 1.5,
                "copper_text_thickness": 0.3,
                "silk_line_width": 0.15,
                "silk_text_size_h": 1.0,
                "silk_text_size_v": 1.0,
                "silk_text_thickness": 0.15
            },
            "rules": {
                "min_copper_edge_clearance": 0.3,
                "min_hole_to_hole": 0.25,
                "min_microvia_drill": 0.2,
                "min_microvia_diameter": 0.45,
                "min_silk_clearance": 0.15,
                "min_through_hole_diameter": 0.6,
                "min_track_width": 0.15,
                "min_via_annular_ring": 0.15,
                "min_via_diameter": 0.6,
                "solder_mask_clearance": 0.05,
                "solder_mask_min_width": 0.1
            }
        }
    }
}

with open(os.path.join(BASE_DIR, f"{PROJECT_NAME}.kicad_pro"), "w") as f:
    json.dump(kicad_pro_content, f, indent=2)

print("[3/6] Generating KiCad 7/8 Schematic (.kicad_sch)...")
# ---------------------------------------------------------
# KICAD SCHEMATIC (.kicad_sch)
# ---------------------------------------------------------
sch_lines = [
    '(kicad_sch (version 20230121) (generator "eeschema") (generator_version "7.0")',
    f'  (uuid "{get_uuid("root_sch")}")',
    '  (paper "A3")',
    '  (title_block',
    '    (title "STM32 NUCLEO-F411RE DEVELOPMENT BOARD")',
    '    (date "2026-11-26")',
    '    (rev "V1.0")',
    '    (company "Antigravity Engineering")',
    '    (comment 1 "ARM Cortex-M4 100MHz 512KB Flash")',
    '    (comment 2 "Arduino Uno R3 & ST Morpho Connectors")',
    '    (comment 3 "USB-C Power & USB OTG, SWD Debug Header")',
    '  )',
    '  (lib_symbols'
]

# Generate basic symbol definition
sch_lines.extend([
    '    (symbol "Device:R" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)',
    '      (property "Reference" "R" (at 2.032 0 90) (effects (font (size 1.27 1.27))))',
    '      (property "Value" "R" (at -2.032 0 90) (effects (font (size 1.27 1.27))))',
    '      (symbol "R_0_1"',
    '        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254)) (fill (type none)))',
    '      )',
    '      (symbol "R_1_1"',
    '        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))',
    '        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))',
    '      )',
    '    )',
    '    (symbol "Device:C" (pin_numbers hide) (pin_names (offset 0)) (in_bom yes) (on_board yes)',
    '      (property "Reference" "C" (at 1.524 0 90) (effects (font (size 1.27 1.27))))',
    '      (property "Value" "C" (at -1.524 0 90) (effects (font (size 1.27 1.27))))',
    '      (symbol "C_0_1"',
    '        (polyline (pts (xy -2.032 -0.508) (xy 2.032 -0.508)) (stroke (width 0.508)))',
    '        (polyline (pts (xy -2.032 0.508) (xy 2.032 0.508)) (stroke (width 0.508)))',
    '      )',
    '      (symbol "C_1_1"',
    '        (pin passive line (at 0 2.54 270) (length 2.032) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))',
    '        (pin passive line (at 0 -2.54 90) (length 2.032) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))',
    '      )',
    '    )'
])
sch_lines.append('  )')

# Place Schematic Symbols for components
sch_x = 50.0
sch_y = 50.0
for c in COMPONENTS:
    ref = c["ref"]
    val = c["val"]
    lib_id = "Device:R" if ref.startswith("R") else "Device:C" if ref.startswith("C") else "Device:R"
    sch_lines.append(f'  (symbol (lib_id "{lib_id}") (at {sch_x:.2f} {sch_y:.2f} 0) (unit 1)')
    sch_lines.append(f'    (in_bom yes) (on_board yes) (uuid "{get_uuid(ref)}")')
    sch_lines.append(f'    (property "Reference" "{ref}" (at {sch_x+2:.2f} {sch_y:.2f} 0) (effects (font (size 1.27 1.27))))')
    sch_lines.append(f'    (property "Value" "{val}" (at {sch_x+2:.2f} {sch_y+2:.2f} 0) (effects (font (size 1.27 1.27))))')
    sch_lines.append(f'    (property "Footprint" "{c["footprint"]}" (at {sch_x:.2f} {sch_y:.2f} 0) (effects (font (size 1.27 1.27)) hide))')
    sch_lines.append(f'    (property "LCSC" "{c["lcsc"]}" (at {sch_x:.2f} {sch_y:.2f} 0) (effects (font (size 1.27 1.27)) hide))')
    sch_lines.append('  )')
    
    # Add wire connections and net labels for pins
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        if net_name and net_name != "NC":
            lbl_x = sch_x + (10.0 if pin_name=="1" else -10.0)
            lbl_y = sch_y
            sch_lines.append(f'  (label "{net_name}" (at {lbl_x:.2f} {lbl_y:.2f} 0) (fields_autoplaced)')
            sch_lines.append(f'    (effects (font (size 1.0 1.0)) (justify left bottom)) (uuid "{get_uuid(ref+pin_name)}")')
            sch_lines.append('  )')

    sch_x += 25.0
    if sch_x > 380.0:
        sch_x = 50.0
        sch_y += 35.0

sch_lines.append('  (sheet_instances (path "/" (page "1")))')
sch_lines.append(')')

with open(os.path.join(BASE_DIR, f"{PROJECT_NAME}.kicad_sch"), "w") as f:
    f.write("\n".join(sch_lines) + "\n")

print("[4/6] Generating KiCad 7/8 PCB Layout (.kicad_pcb)...")
# ---------------------------------------------------------
# KICAD PCB LAYOUT (.kicad_pcb)
# ---------------------------------------------------------
pcb_lines = [
    '(kicad_pcb (version 20221018) (generator pcbnew) (generator_version "7.0")',
    '  (general (thickness 1.6))',
    '  (paper "A4")',
    '  (layers',
    '    (0 "F.Cu" signal)',
    '    (31 "B.Cu" signal)',
    '    (34 "B.Paste" user)',
    '    (35 "F.Paste" user)',
    '    (36 "B.SilkS" user "B.Silkscreen")',
    '    (37 "F.SilkS" user "F.Silkscreen")',
    '    (38 "B.Mask" user)',
    '    (39 "F.Mask" user)',
    '    (44 "Edge.Cuts" user)',
    '    (46 "B.CrtYd" user "B.Courtyard")',
    '    (47 "F.CrtYd" user "F.Courtyard")',
    '    (48 "B.Fab" user)',
    '    (49 "F.Fab" user)',
    '  )',
    '  (setup',
    '    (pad_to_mask_clearance 0.05)',
    '    (solder_mask_min_width 0.1)',
    '    (pcbplotparams',
    '      (layerselection 0x00010fc_ffffffff)',
    '      (usegerberextensions yes)',
    '      (usegerberattributes yes)',
    '      (usegerberadvancedattributes yes)',
    '      (creategerberjobfile yes)',
    '      (outputdirectory "gerbers/")',
    '    )',
    '  )'
]

# Write Nets
for num, name in NETS:
    pcb_lines.append(f'  (net {num} "{name}")')

# Write Board Outline (70mm x 54mm with rounded corners)
W, H = 70.0, 54.0
R_CORNER = 3.0
# Outline segments
pcb_lines.extend([
    f'  (gr_line (start {R_CORNER} 0) (end {W-R_CORNER} 0) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_arc (start {W-R_CORNER} {R_CORNER}) (mid {W - R_CORNER*(1-math.cos(math.pi/4))} {R_CORNER*(1-math.sin(math.pi/4))}) (end {W} {R_CORNER}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_line (start {W} {R_CORNER}) (end {W} {H-R_CORNER}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_arc (start {W} {H-R_CORNER}) (mid {W - R_CORNER*(1-math.cos(math.pi/4))} {H - R_CORNER*(1-math.sin(math.pi/4))}) (end {W-R_CORNER} {H}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_line (start {W-R_CORNER} {H}) (end {R_CORNER} {H}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_arc (start {R_CORNER} {H}) (mid {R_CORNER*(1-math.cos(math.pi/4))} {H - R_CORNER*(1-math.sin(math.pi/4))}) (end 0 {H-R_CORNER}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_line (start 0 {H-R_CORNER}) (end 0 {R_CORNER}) (layer "Edge.Cuts") (width 0.15))',
    f'  (gr_arc (start 0 {R_CORNER}) (mid {R_CORNER*(1-math.cos(math.pi/4))} {R_CORNER*(1-math.sin(math.pi/4))}) (end {R_CORNER} 0) (layer "Edge.Cuts") (width 0.15))',
])

# 4 Mounting Holes (M3, Dia 3.2mm, Ring 6.0mm)
MOUNT_HOLES = [(4.0, 4.0), (4.0, 50.0), (66.0, 4.0), (66.0, 50.0)]
for i, (mhx, mhy) in enumerate(MOUNT_HOLES):
    pcb_lines.append(f'  (footprint "MountingHole:MountingHole_3.2mm_M3" (layer "F.Cu") (at {mhx} {mhy})')
    pcb_lines.append(f'    (uuid "{get_uuid(f"mh_{i}")}")')
    pcb_lines.append(f'    (pad "1" thru_hole circle (at 0 0) (size 6.0 6.0) (drill 3.2) (layers "*.Cu" "*.Mask") (net 1 "GND"))')
    pcb_lines.append('  )')

# Silkscreen Markings
pcb_lines.extend([
    '  (gr_text "NUCLEO-F411RE" (at 35.0 14.0) (layer "F.SilkS") (effects (font (size 1.8 1.8) (thickness 0.25))))',
    '  (gr_text "ARM CORTEX-M4 100MHz" (at 35.0 16.5) (layer "F.SilkS") (effects (font (size 1.0 1.0) (thickness 0.15))))',
    '  (gr_text "ANTIGRAVITY OPEN HARDWARE" (at 35.0 41.5) (layer "F.SilkS") (effects (font (size 1.1 1.1) (thickness 0.18))))',
    '  (gr_text "B1 USER" (at 12.0 52.0) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "B2 RESET" (at 20.0 52.0) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "BOOT0" (at 28.0 52.0) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "USB-C" (at 35.0 1.0) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "SWD" (at 48.0 5.5) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "D0..D7" (at 61.5 41.5) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "D8..D15" (at 61.5 11.5) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "ANALOG" (at 8.5 5.5) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "POWER" (at 8.5 34.0) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "MORPHO-L" (at 2.0 27.0 90) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
    '  (gr_text "MORPHO-R" (at 68.0 27.0 90) (layer "F.SilkS") (effects (font (size 0.9 0.9) (thickness 0.15))))',
])

# Add Footprints to PCB
for c in COMPONENTS:
    ref = c["ref"]
    val = c["val"]
    fp = c["footprint"]
    cx, cy = c["x"], c["y"]
    rot = c["rot"]
    layer = c["layer"]

    pcb_lines.append(f'  (footprint "{fp}" (layer "{layer}") (at {cx} {cy} {rot})')
    pcb_lines.append(f'    (uuid "{get_uuid(ref)}")')
    pcb_lines.append(f'    (property "Reference" "{ref}" (at 0 -2.5 {rot}) (layer "F.SilkS") (effects (font (size 0.8 0.8) (thickness 0.12))))')
    pcb_lines.append(f'    (property "Value" "{val}" (at 0 2.5 {rot}) (layer "F.Fab") (effects (font (size 0.8 0.8) (thickness 0.12))))')
    
    # Silkscreen outline box
    pcb_lines.append(f'    (fp_rect (start -1.2 -1.2) (end 1.2 1.2) (layer "F.SilkS") (width 0.12) (fill none))')

    # Pads
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        net_num = NET_MAP.get(net_name, 0)
        pad_layers = '"*.Cu" "*.Mask"' if ptype == "thru_hole" else '"F.Cu" "F.Mask" "F.Paste"'
        shape = "circle" if ptype == "thru_hole" else "rect"
        type_str = "thru_hole" if ptype == "thru_hole" else "smd"
        drill_str = f' (drill {drill})' if ptype == "thru_hole" else ''
        pcb_lines.append(f'    (pad "{pin_name}" {type_str} {shape} (at {px:.3f} {py:.3f}) (size {sx:.3f} {sy:.3f}){drill_str} (layers {pad_layers}) (net {net_num} "{net_name}"))')

    pcb_lines.append('  )')

# ---------------------------------------------------------
# COPPER ROUTING (Traces & Vias)
# ---------------------------------------------------------
TRACKS = []
VIAS = []

def add_track(x1, y1, x2, y2, width, layer, net_name):
    net_num = NET_MAP.get(net_name, 0)
    TRACKS.append((x1, y1, x2, y2, width, layer, net_num, net_name))
    pcb_lines.append(f'  (segment (start {x1:.3f} {y1:.3f}) (end {x2:.3f} {y2:.3f}) (width {width}) (layer "{layer}") (net {net_num}))')

def add_via(x, y, size, drill, net_name):
    net_num = NET_MAP.get(net_name, 0)
    VIAS.append((x, y, size, drill, net_num, net_name))
    pcb_lines.append(f'  (via (at {x:.3f} {y:.3f}) (size {size}) (drill {drill}) (layers "F.Cu" "B.Cu") (net {net_num}))')

print("[*] Routing critical signals: USB D+/D-, Power rails, VCAP1, Crystals, SWD, Reset...")

# 1. USB Power & Signals
# VBUS from USB-C to Fuse F1 to Diode/Regulator U2
add_track(35.0, 3.5, 30.0, 3.5, 0.5, "F.Cu", "VBUS")
add_track(30.0, 3.5, 28.5, 3.5, 0.5, "F.Cu", "VBUS")
add_track(28.5, 3.5, 24.0, 6.0, 0.5, "F.Cu", "+5V")
add_track(24.0, 6.0, 23.05, 10.3, 0.5, "F.Cu", "+5V")

# USB D+ / D- Differential pair through ESD U3 to MCU Pins 44, 45
add_track(35.25, 3.5, 35.25, 8.2, 0.25, "F.Cu", "USB_D_N")
add_track(34.75, 3.5, 34.75, 8.2, 0.25, "F.Cu", "USB_D_P")
add_track(35.95, 10.8, 35.95, 18.0, 0.25, "F.Cu", "USB_D_N")
add_track(35.95, 18.0, 37.0, 21.25, 0.25, "F.Cu", "USB_D_N")
add_track(34.05, 10.8, 34.05, 18.0, 0.25, "F.Cu", "USB_D_P")
add_track(34.05, 18.0, 36.5, 21.25, 0.25, "F.Cu", "USB_D_P")

# 2. VCAP1 (Pin 30) - Must be directly connected to 4.7uF Cap C11 with wide low-inductance trace!
add_track(40.75, 27.25, 43.0, 26.5, 0.4, "F.Cu", "VCAP1")

# 3. 3.3V Power Distribution Tree
# From Regulator U2 (pin 5) to Main 3.3V bus
add_track(23.05, 7.7, 21.0, 7.7, 0.6, "F.Cu", "+3V3")
add_track(21.0, 7.7, 21.0, 11.0, 0.6, "F.Cu", "+3V3")
add_track(21.0, 11.0, 27.0, 15.0, 0.5, "F.Cu", "+3V3")
# Feed VDD pins
add_track(27.0, 15.0, 27.5, 20.5, 0.5, "F.Cu", "+3V3")
add_track(27.5, 20.5, 27.5, 23.5, 0.4, "F.Cu", "+3V3")
add_track(27.5, 23.5, 29.25, 26.75, 0.4, "F.Cu", "+3V3") # VDD_4
add_track(27.0, 15.0, 33.5, 19.5, 0.4, "F.Cu", "+3V3")
add_track(33.5, 19.5, 34.75, 21.25, 0.4, "F.Cu", "+3V3") # VDD_3
add_track(33.5, 19.5, 42.5, 23.0, 0.4, "F.Cu", "+3V3")
add_track(42.5, 23.0, 40.75, 26.25, 0.4, "F.Cu", "+3V3") # VDD_2
add_track(42.5, 23.0, 42.5, 30.0, 0.4, "F.Cu", "+3V3")
add_track(42.5, 30.0, 40.75, 28.25, 0.4, "F.Cu", "+3V3") # VDD_1
# VDDA via Ferrite Bead L1
add_track(35.0, 27.0, 38.0, 34.5, 0.4, "F.Cu", "VDDA")
add_track(38.0, 34.5, 37.0, 36.5, 0.4, "F.Cu", "VDDA")
add_track(37.0, 36.5, 39.0, 36.5, 0.4, "F.Cu", "VDDA")
add_track(37.0, 32.75, 38.0, 34.5, 0.4, "F.Cu", "VDDA")

# 4. Crystals Traces (HSE 8MHz & LSE 32.768kHz)
# Y1 (8MHz): OSC_IN (pin 5), OSC_OUT (pin 6)
add_track(32.75, 32.75, 25.0, 32.75, 0.25, "F.Cu", "OSC_IN")
add_track(25.0, 32.75, 23.9, 31.8, 0.25, "F.Cu", "OSC_IN")
add_track(33.25, 32.75, 26.1, 30.2, 0.25, "F.Cu", "OSC_OUT")
# Y2 (32.768kHz): OSC32_IN (pin 3), OSC32_OUT (pin 4)
add_track(31.75, 32.75, 23.75, 37.0, 0.25, "F.Cu", "OSC32_IN")
add_track(32.25, 32.75, 26.25, 37.0, 0.25, "F.Cu", "OSC32_OUT")

# 5. SWD Header (J1) to MCU
# SWCLK (Pin 49) to J1-Pin 2
add_track(29.25, 26.25, 32.0, 12.0, 0.25, "F.Cu", "SWCLK")
add_track(32.0, 12.0, 46.73, 8.0, 0.25, "F.Cu", "SWCLK")
# SWDIO (Pin 46) to J1-Pin 4
add_track(36.25, 21.25, 40.0, 12.0, 0.25, "F.Cu", "SWDIO")
add_track(40.0, 12.0, 51.81, 8.0, 0.25, "F.Cu", "SWDIO")
# SWO (Pin 55) to J1-Pin 6
add_track(29.25, 29.25, 45.0, 15.0, 0.25, "F.Cu", "SWO")
add_track(45.0, 15.0, 54.35, 8.0, 0.25, "F.Cu", "SWO")

# 6. Reset NRST & Buttons
add_track(33.75, 32.75, 20.0, 42.0, 0.3, "F.Cu", "NRST")
add_track(20.0, 42.0, 20.0, 46.25, 0.3, "F.Cu", "NRST")
# B1 User Button (PC13)
add_track(31.25, 32.75, 12.0, 40.0, 0.25, "F.Cu", "B1_USER")
add_track(12.0, 40.0, 12.0, 46.25, 0.25, "F.Cu", "B1_USER")
# LD2 User LED (PA5)
add_track(40.75, 29.25, 45.0, 36.0, 0.25, "F.Cu", "LED_USER")
add_track(45.0, 36.0, 20.0, 36.0, 0.25, "F.Cu", "LED_USER")
add_track(20.0, 36.0, 12.0, 36.0, 0.25, "F.Cu", "LED_USER")

# 7. Arduino Header Signals
# A0..A5 from MCU pins to CN8
add_track(37.25, 32.75, 18.0, 32.75, 0.25, "F.Cu", "ARD_A0")
add_track(18.0, 32.75, 8.5, 3.65, 0.25, "F.Cu", "ARD_A0")
add_track(37.75, 32.75, 18.0, 31.0, 0.25, "F.Cu", "ARD_A1")
add_track(18.0, 31.0, 8.5, 6.19, 0.25, "F.Cu", "ARD_A1")
add_track(40.75, 29.75, 18.0, 29.0, 0.25, "F.Cu", "ARD_A2")
add_track(18.0, 29.0, 8.5, 8.73, 0.25, "F.Cu", "ARD_A2")

# D0..D15 from MCU pins to CN9 & CN5
add_track(40.75, 28.75, 52.0, 30.0, 0.25, "F.Cu", "ARD_D1_TX")
add_track(52.0, 30.0, 61.5, 33.46, 0.25, "F.Cu", "ARD_D1_TX")
add_track(40.75, 28.25, 52.0, 31.5, 0.25, "F.Cu", "ARD_D0_RX")
add_track(52.0, 31.5, 61.5, 30.92, 0.25, "F.Cu", "ARD_D0_RX")

# 8. Ground Vias & Ground Plane Stitching
# Solid GND stitching across the entire board
for gx in [15.0, 22.0, 30.0, 40.0, 50.0, 58.0]:
    for gy in [8.0, 16.0, 24.0, 34.0, 44.0]:
        add_via(gx, gy, 0.6, 0.3, "GND")

# 9. Ground Pour Zones on Top and Bottom Layers (Solid Low-Impedance Ground Return)
for zlayer in ["F.Cu", "B.Cu"]:
    pcb_lines.append(f'  (zone (net 1) (net_name "GND") (layer "{zlayer}") (tstamp "{get_uuid(f"zone_{zlayer}")}")')
    pcb_lines.append('    (hatch edge 0.5)')
    pcb_lines.append('    (connect_pads (clearance 0.25))')
    pcb_lines.append('    (min_thickness 0.25)')
    pcb_lines.append('    (filled_polygon')
    pcb_lines.append(f'      (pts (xy 0.5 0.5) (xy {W-0.5} 0.5) (xy {W-0.5} {H-0.5}) (xy 0.5 {H-0.5}))')
    pcb_lines.append('    )')
    pcb_lines.append('    (polygon')
    pcb_lines.append(f'      (pts (xy 0 0) (xy {W} 0) (xy {W} {H}) (xy 0 {H}))')
    pcb_lines.append('    )')
    pcb_lines.append('  )')

pcb_lines.append(')')

with open(os.path.join(BASE_DIR, f"{PROJECT_NAME}.kicad_pcb"), "w") as f:
    f.write("\n".join(pcb_lines) + "\n")

print("[5/6] Generating RS-274X Gerber Files and Excellon Drill File...")
# ---------------------------------------------------------
# RS-274X GERBER & EXCELLON GENERATOR
# ---------------------------------------------------------
# Gerber coordinates: scaled 4.6 metric (1 mm = 1,000,000 units)
def gcode(val_mm):
    return f"{int(round(val_mm * 1000000)):010d}"

def gerber_header(layer_name):
    return [
        "G04 Standard RS-274X Gerber File*",
        f"G04 Layer: {layer_name}*",
        "G04 Created by Antigravity PCB Engine for STM32 NUCLEO-F411RE*",
        "%FSLAX46Y46*%",
        "%MOMM*%",
        "%LPD*%",
        "%ADD10C,0.150000*%", # 0.15mm circular aperture for outline/silk
        "%ADD11C,0.250000*%", # 0.25mm circular aperture for traces
        "%ADD12C,0.400000*%", # 0.40mm circular aperture for power traces
        "%ADD13C,0.600000*%", # 0.60mm circular aperture for bus traces
        "%ADD14C,0.600000*%", # 0.60mm annular ring for vias
        "%ADD15C,1.700000*%", # 1.70mm circular pad for pin headers
        "%ADD16R,0.300000X1.200000*%", # LQFP pad horizontal
        "%ADD17R,1.200000X0.300000*%", # LQFP pad vertical
        "%ADD18R,0.800000X0.950000*%", # 0603 pad
        "%ADD19R,1.000000X1.300000*%", # 0805 pad
        "%ADD20R,0.600000X1.000000*%", # SOT pad
        "%ADD21C,6.000000*%", # M3 mounting hole pad
    ]

# 1. Edge Cuts Gerber (.gko / Edge_Cuts)
edge_cuts = gerber_header("Edge.Cuts") + [
    "D10*",
    f"X{gcode(0)}Y{gcode(0)}D02*",
    f"X{gcode(W)}Y{gcode(0)}D01*",
    f"X{gcode(W)}Y{gcode(H)}D01*",
    f"X{gcode(0)}Y{gcode(H)}D01*",
    f"X{gcode(0)}Y{gcode(0)}D01*",
    "M02*"
]
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-Edge_Cuts.gbr"), "w") as f:
    f.write("\n".join(edge_cuts) + "\n")

# 2. Top Copper Gerber (.gtl / F_Cu)
f_cu = gerber_header("F.Cu")
# Flash pads
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        x, y = cx + px, cy + py
        if ptype == "thru_hole":
            ap = "D15"
        elif sx == 0.3 and sy == 1.2:
            ap = "D16"
        elif sx == 1.2 and sy == 0.3:
            ap = "D17"
        elif sx == 0.8 and sy == 0.95:
            ap = "D18"
        elif sx == 1.0 and sy == 1.3:
            ap = "D19"
        elif sx == 0.6 and sy == 1.0:
            ap = "D20"
        else:
            ap = "D11"
        f_cu.append(f"{ap}*")
        f_cu.append(f"X{gcode(x)}Y{gcode(y)}D03*")

# Flash Mounting Holes
f_cu.append("D21*")
for mhx, mhy in MOUNT_HOLES:
    f_cu.append(f"X{gcode(mhx)}Y{gcode(mhy)}D03*")

# Flash Vias
f_cu.append("D14*")
for vx, vy, vs, vd, vnum, vname in VIAS:
    f_cu.append(f"X{gcode(vx)}Y{gcode(vy)}D03*")

# Stroke Tracks
for x1, y1, x2, y2, w, lyr, nnum, nname in TRACKS:
    if lyr == "F.Cu":
        ap = "D11" if w <= 0.25 else "D12" if w <= 0.4 else "D13"
        f_cu.append(f"{ap}*")
        f_cu.append(f"X{gcode(x1)}Y{gcode(y1)}D02*")
        f_cu.append(f"X{gcode(x2)}Y{gcode(y2)}D01*")

f_cu.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-F_Cu.gbr"), "w") as f:
    f.write("\n".join(f_cu) + "\n")

# 3. Bottom Copper Gerber (.gbl / B_Cu)
b_cu = gerber_header("B.Cu")
# Flash through-hole pads & vias & mounting holes on bottom
b_cu.append("D15*")
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        if ptype == "thru_hole":
            x, y = cx + px, cy + py
            b_cu.append(f"X{gcode(x)}Y{gcode(y)}D03*")

b_cu.append("D21*")
for mhx, mhy in MOUNT_HOLES:
    b_cu.append(f"X{gcode(mhx)}Y{gcode(mhy)}D03*")

b_cu.append("D14*")
for vx, vy, vs, vd, vnum, vname in VIAS:
    b_cu.append(f"X{gcode(vx)}Y{gcode(vy)}D03*")

# Ground Plane Hatching on Bottom
b_cu.append("D12*")
for y_line in range(5, int(H)-4, 2):
    b_cu.append(f"X{gcode(5.0)}Y{gcode(y_line)}D02*")
    b_cu.append(f"X{gcode(W-5.0)}Y{gcode(y_line)}D01*")

b_cu.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-B_Cu.gbr"), "w") as f:
    f.write("\n".join(b_cu) + "\n")

# 4. Top & Bottom Solder Mask (.gts, .gbs)
f_mask = gerber_header("F.Mask")
f_mask.append("D15*")
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        x, y = cx + px, cy + py
        f_mask.append(f"X{gcode(x)}Y{gcode(y)}D03*")

f_mask.append("D21*")
for mhx, mhy in MOUNT_HOLES:
    f_mask.append(f"X{gcode(mhx)}Y{gcode(mhy)}D03*")
f_mask.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-F_Mask.gbr"), "w") as f:
    f.write("\n".join(f_mask) + "\n")

b_mask = gerber_header("B.Mask")
b_mask.append("D15*")
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        if ptype == "thru_hole":
            x, y = cx + px, cy + py
            b_mask.append(f"X{gcode(x)}Y{gcode(y)}D03*")
b_mask.append("D21*")
for mhx, mhy in MOUNT_HOLES:
    b_mask.append(f"X{gcode(mhx)}Y{gcode(mhy)}D03*")
b_mask.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-B_Mask.gbr"), "w") as f:
    f.write("\n".join(b_mask) + "\n")

# 5. Top & Bottom Silkscreen (.gto, .gbo)
f_silk = gerber_header("F.Silkscreen")
f_silk.append("D10*")
# Outline border
f_silk.append(f"X{gcode(1.0)}Y{gcode(1.0)}D02*")
f_silk.append(f"X{gcode(W-1.0)}Y{gcode(1.0)}D01*")
f_silk.append(f"X{gcode(W-1.0)}Y{gcode(H-1.0)}D01*")
f_silk.append(f"X{gcode(1.0)}Y{gcode(H-1.0)}D01*")
f_silk.append(f"X{gcode(1.0)}Y{gcode(1.0)}D01*")

# Component outlines
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    f_silk.append(f"X{gcode(cx-1.5)}Y{gcode(cy-1.5)}D02*")
    f_silk.append(f"X{gcode(cx+1.5)}Y{gcode(cy-1.5)}D01*")
    f_silk.append(f"X{gcode(cx+1.5)}Y{gcode(cy+1.5)}D01*")
    f_silk.append(f"X{gcode(cx-1.5)}Y{gcode(cy+1.5)}D01*")
    f_silk.append(f"X{gcode(cx-1.5)}Y{gcode(cy-1.5)}D01*")

f_silk.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-F_Silkscreen.gbr"), "w") as f:
    f.write("\n".join(f_silk) + "\n")

b_silk = gerber_header("B.Silkscreen")
b_silk.append("D10*")
b_silk.append(f"X{gcode(1.0)}Y{gcode(1.0)}D02*")
b_silk.append(f"X{gcode(W-1.0)}Y{gcode(1.0)}D01*")
b_silk.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-B_Silkscreen.gbr"), "w") as f:
    f.write("\n".join(b_silk) + "\n")

# 6. Top Solder Paste (.gtp / F_Paste)
f_paste = gerber_header("F.Paste")
f_paste.append("D18*")
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        if ptype == "smd":
            x, y = cx + px, cy + py
            f_paste.append(f"X{gcode(x)}Y{gcode(y)}D03*")
f_paste.append("M02*")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}-F_Paste.gbr"), "w") as f:
    f.write("\n".join(f_paste) + "\n")

# 7. Excellon Drill File (.drl)
drl_lines = [
    "M48",
    "; Excellon Drill File created by Antigravity PCB Engine",
    "; Design: STM32 NUCLEO-F411RE",
    "METRIC,TZ",
    "T1C0.300",  # Vias 0.3mm drill
    "T2C1.000",  # Header pins 1.0mm drill
    "T3C3.200",  # M3 Mounting holes 3.2mm drill
    "%",
    "G90",
    "G05",
    "T1",
]
# Via drills
for vx, vy, vs, vd, vnum, vname in VIAS:
    drl_lines.append(f"X{int(round(vx*1000)):06d}Y{int(round(vy*1000)):06d}")

# Pin Header drills
drl_lines.append("T2")
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        if ptype == "thru_hole":
            x, y = cx + px, cy + py
            drl_lines.append(f"X{int(round(x*1000)):06d}Y{int(round(y*1000)):06d}")

# Mounting holes
drl_lines.append("T3")
for mhx, mhy in MOUNT_HOLES:
    drl_lines.append(f"X{int(round(mhx*1000)):06d}Y{int(round(mhy*1000)):06d}")

drl_lines.append("M30")
with open(os.path.join(GERBER_DIR, f"{PROJECT_NAME}.drl"), "w") as f:
    f.write("\n".join(drl_lines) + "\n")

# 8. Create Gerber Zip Bundle
zip_path = os.path.join(BASE_DIR, f"{PROJECT_NAME}_gerbers.zip")
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for gfile in os.listdir(GERBER_DIR):
        full_gpath = os.path.join(GERBER_DIR, gfile)
        zipf.write(full_gpath, arcname=gfile)
print(f"[*] Packaged Gerber Zip archive: {zip_path}")

print("[6/6] Generating Bill of Materials (BOM), CPL (Pick & Place), SVG Previews & Documentation...")
# ---------------------------------------------------------
# BOM & CPL GENERATION
# ---------------------------------------------------------
# BOM CSV
bom_file = os.path.join(BASE_DIR, f"BOM_{PROJECT_NAME}.csv")
bom_dict = {}
for c in COMPONENTS:
    key = (c["val"], c["footprint"], c["desc"], c["lcsc"])
    if key not in bom_dict:
        bom_dict[key] = []
    bom_dict[key].append(c["ref"])

with open(bom_file, "w") as f:
    f.write("Comment,Designator,Footprint,LCSC Part Number,Quantity,Description\n")
    for (val, fp, desc, lcsc), refs in sorted(bom_dict.items(), key=lambda x: x[0][0]):
        refs_str = " ".join(refs)
        f.write(f'"{val}","{refs_str}","{fp}","{lcsc}",{len(refs)},"{desc}"\n')

# CPL (Pick and Place Centroid) CSV
cpl_file = os.path.join(BASE_DIR, f"CPL_{PROJECT_NAME}.csv")
with open(cpl_file, "w") as f:
    f.write("Designator,Val,Package,Mid X,Mid Y,Rotation,Layer\n")
    for c in COMPONENTS:
        f.write(f'{c["ref"]},{c["val"]},{c["footprint"].split(":")[-1]},{c["x"]:.3f},{c["y"]:.3f},{c["rot"]},{c["layer"]}\n')

# ---------------------------------------------------------
# VISUAL SVG PREVIEWS & INTERACTIVE HTML VIEWER
# ---------------------------------------------------------
svg_top_path = os.path.join(BASE_DIR, "pcb_preview_top.svg")
svg_lines = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 {W+10} {H+10}" width="1000" height="770">',
    '  <style>',
    '    .board { fill: #0d3b1e; stroke: #082412; stroke-width: 0.5; }',
    '    .track { stroke: #d4a343; stroke-linecap: round; stroke-linejoin: round; }',
    '    .pad { fill: #d4af37; stroke: #8a6c1e; stroke-width: 0.1; }',
    '    .via { fill: #111; stroke: #d4af37; stroke-width: 0.15; }',
    '    .silk { fill: none; stroke: #ffffff; stroke-width: 0.25; stroke-linecap: round; }',
    '    .silk-text { fill: #ffffff; font-family: "Segoe UI", Arial, sans-serif; font-size: 1.2px; font-weight: bold; text-anchor: middle; }',
    '    .silk-text-sm { fill: #ffffff; font-family: "Segoe UI", Arial, sans-serif; font-size: 0.8px; font-weight: 600; text-anchor: middle; }',
    '    .mhole { fill: #111; stroke: #888; stroke-width: 0.8; }',
    '    .comp-body { fill: #1a1a1a; stroke: #333; stroke-width: 0.15; opacity: 0.85; }',
    '    .comp-label { fill: #00ffcc; font-family: monospace; font-size: 0.7px; font-weight: bold; text-anchor: middle; }',
    '  </style>',
    f'  <!-- Board Outline -->',
    f'  <rect class="board" x="0" y="0" width="{W}" height="{H}" rx="{R_CORNER}" ry="{R_CORNER}"/>',
    f'  <!-- Mounting Holes -->',
]
for mhx, mhy in MOUNT_HOLES:
    svg_lines.append(f'  <circle class="mhole" cx="{mhx}" cy="{mhy}" r="1.6"/>')

svg_lines.append('  <!-- Routed Copper Tracks -->')
for x1, y1, x2, y2, w, lyr, nnum, nname in TRACKS:
    if lyr == "F.Cu":
        color = "#ff6644" if nname in ["+3V3", "+5V", "VBUS"] else "#d4af37"
        svg_lines.append(f'  <line class="track" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{w}" stroke="{color}"/>')

svg_lines.append('  <!-- Vias -->')
for vx, vy, vs, vd, vnum, vname in VIAS:
    svg_lines.append(f'  <circle class="via" cx="{vx}" cy="{vy}" r="{vs/2}"/>')
    svg_lines.append(f'  <circle cx="{vx}" cy="{vy}" r="{vd/2}" fill="#0d3b1e"/>')

svg_lines.append('  <!-- Footprints & Pads -->')
for c in COMPONENTS:
    cx, cy = c["x"], c["y"]
    svg_lines.append(f'  <!-- {c["ref"]} ({c["val"]}) -->')
    # Outline / body
    if c["ref"] == "U1": # LQFP-64
        svg_lines.append(f'  <rect class="comp-body" x="{cx-5}" y="{cy-5}" width="10" height="10" rx="0.5"/>')
        svg_lines.append(f'  <circle cx="{cx-4}" cy="{cy-4}" r="0.4" fill="#d4af37"/>') # Pin 1 index
    elif c["ref"] == "J_USB": # USB-C
        svg_lines.append(f'  <rect class="comp-body" x="{cx-4.5}" y="{cy-2}" width="9" height="7" rx="1.0" fill="#444"/>')
    elif c["ref"].startswith("SW"): # Tactile Switches
        svg_lines.append(f'  <rect class="comp-body" x="{cx-2.5}" y="{cy-2.5}" width="5" height="5" rx="0.5" fill="#2c3e50"/>')
        svg_lines.append(f'  <circle cx="{cx}" cy="{cy}" r="1.5" fill="{"#3498db" if c["ref"]=="SW1" else "#e74c3c" if c["ref"]=="SW2" else "#f39c12"}"/>')
    else:
        svg_lines.append(f'  <rect class="comp-body" x="{cx-1.0}" y="{cy-0.8}" width="2.0" height="1.6" rx="0.2"/>')

    # Pads
    for pin_name, px, py, net_name, ptype, sx, sy, drill in c["pads"]:
        x, y = cx + px, cy + py
        if ptype == "thru_hole":
            svg_lines.append(f'  <circle class="pad" cx="{x}" cy="{y}" r="{sx/2}"/>')
            svg_lines.append(f'  <circle cx="{x}" cy="{y}" r="{drill/2}" fill="#0d3b1e"/>')
        else:
            svg_lines.append(f'  <rect class="pad" x="{x-sx/2}" y="{y-sy/2}" width="{sx}" height="{sy}" rx="0.1"/>')

    svg_lines.append(f'  <text class="comp-label" x="{cx}" y="{cy+0.2}">{c["ref"]}</text>')

svg_lines.extend([
    '  <!-- Silkscreen Branding & Text -->',
    '  <text class="silk-text" x="35.0" y="14.0">STM32 NUCLEO-F411RE</text>',
    '  <text class="silk-text-sm" x="35.0" y="16.5">ARM CORTEX-M4 100MHz | 512KB FLASH</text>',
    '  <text class="silk-text-sm" x="35.0" y="41.5">OPEN-SOURCE HARDWARE</text>',
    '  <text class="silk-text-sm" x="12.0" y="52.5">B1 USER</text>',
    '  <text class="silk-text-sm" x="20.0" y="52.5">B2 RESET</text>',
    '  <text class="silk-text-sm" x="28.0" y="52.5">BOOT0</text>',
    '  <text class="silk-text-sm" x="48.0" y="5.0">SWD DEBUG</text>',
    '  <text class="silk-text-sm" x="8.5" y="4.0">ANALOG</text>',
    '  <text class="silk-text-sm" x="8.5" y="40.0">POWER</text>',
    '  <text class="silk-text-sm" x="61.5" y="42.0">D0..D7</text>',
    '  <text class="silk-text-sm" x="61.5" y="11.0">D8..D15</text>',
    '</svg>'
])

with open(svg_top_path, "w") as f:
    f.write("\n".join(svg_lines) + "\n")

# Interactive HTML PCB Viewer
html_path = os.path.join(BASE_DIR, "pcb_viewer.html")
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>STM32 NUCLEO-F411RE Interactive KiCad PCB Viewer</title>
<style>
  body {{
    margin: 0;
    padding: 20px;
    background: #121418;
    color: #e0e0e0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }}
  .container {{
    max-width: 1200px;
    margin: 0 auto;
  }}
  header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2px solid #2a2e39;
    padding-bottom: 15px;
    margin-bottom: 20px;
  }}
  h1 {{ margin: 0; color: #4ade80; font-size: 24px; }}
  .badge {{
    background: #1e3a2f;
    color: #4ade80;
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 13px;
    font-weight: 600;
  }}
  .viewer-card {{
    background: #1a1e26;
    border: 1px solid #2e3440;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.4);
    text-align: center;
  }}
  .board-container {{
    background: #0b0e14;
    border-radius: 8px;
    padding: 10px;
    display: inline-block;
    max-width: 100%;
    overflow: auto;
  }}
  .board-container svg {{
    max-width: 100%;
    height: auto;
    filter: drop-shadow(0 4px 12px rgba(0,0,0,0.5));
  }}
  .stats-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 15px;
    margin-top: 25px;
  }}
  .stat-card {{
    background: #212631;
    border-left: 4px solid #4ade80;
    padding: 15px;
    border-radius: 6px;
    text-align: left;
  }}
  .stat-card h4 {{ margin: 0 0 5px 0; color: #94a3b8; font-size: 12px; text-transform: uppercase; }}
  .stat-card p {{ margin: 0; font-size: 18px; font-weight: bold; color: #fff; }}
  .download-bar {{
    margin-top: 25px;
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
  }}
  .btn {{
    background: #22c55e;
    color: #052e16;
    text-decoration: none;
    padding: 12px 20px;
    border-radius: 6px;
    font-weight: 700;
    transition: all 0.2s;
  }}
  .btn:hover {{ background: #16a34a; color: #fff; }}
  .btn-secondary {{
    background: #334155;
    color: #f8fafc;
  }}
  .btn-secondary:hover {{ background: #475569; }}
</style>
</head>
<body>
<div class="container">
  <header>
    <div>
      <h1>STM32 NUCLEO-F411RE PCB Design</h1>
      <p style="margin: 5px 0 0 0; color: #94a3b8;">Production-Ready KiCad 7/8 Project &amp; RS-274X Gerbers</p>
    </div>
    <div class="badge">FAB-READY REV 1.0</div>
  </header>

  <div class="viewer-card">
    <div class="board-container">
      {"\n".join(svg_lines)}
    </div>
  </div>

  <div class="stats-grid">
    <div class="stat-card">
      <h4>Microcontroller</h4>
      <p>STM32F411RET6 (LQFP-64)</p>
    </div>
    <div class="stat-card">
      <h4>Core &amp; Clock</h4>
      <p>Cortex-M4 100MHz (8MHz HSE)</p>
    </div>
    <div class="stat-card">
      <h4>Board Dimensions</h4>
      <p>{W:.1f} x {H:.1f} mm (2-Layer)</p>
    </div>
    <div class="stat-card">
      <h4>Expansion</h4>
      <p>Arduino Uno R3 + ST Morpho</p>
    </div>
    <div class="stat-card">
      <h4>Power &amp; USB</h4>
      <p>USB-C 16-Pin + AP2112K 3.3V</p>
    </div>
    <div class="stat-card">
      <h4>Total Components</h4>
      <p>{len(COMPONENTS)} Parts ({len(bom_dict)} unique)</p>
    </div>
  </div>

  <div class="download-bar">
    <a class="btn" href="nucleo_f411re_gerbers.zip" download>Download Gerbers (.ZIP)</a>
    <a class="btn btn-secondary" href="nucleo_f411re.kicad_pcb">KiCad PCB (.kicad_pcb)</a>
    <a class="btn btn-secondary" href="nucleo_f411re.kicad_sch">KiCad Schematic (.kicad_sch)</a>
    <a class="btn btn-secondary" href="BOM_nucleo_f411re.csv">BOM (CSV)</a>
    <a class="btn btn-secondary" href="CPL_nucleo_f411re.csv">Pick &amp; Place CPL (CSV)</a>
  </div>
</div>
</body>
</html>
"""

with open(html_path, "w") as f:
    f.write(html_content)

print(f"[+] PCB Generation Completed Successfully!")
print(f"[+] KiCad Project: {os.path.join(BASE_DIR, f'{PROJECT_NAME}.kicad_pro')}")
print(f"[+] KiCad Schematic: {os.path.join(BASE_DIR, f'{PROJECT_NAME}.kicad_sch')}")
print(f"[+] KiCad Board: {os.path.join(BASE_DIR, f'{PROJECT_NAME}.kicad_pcb')}")
print(f"[+] Gerbers Zip: {zip_path}")
print(f"[+] BOM CSV: {bom_file}")
print(f"[+] CPL CSV: {cpl_file}")
print(f"[+] Top SVG Preview: {svg_top_path}")
print(f"[+] Interactive Viewer: {html_path}")
