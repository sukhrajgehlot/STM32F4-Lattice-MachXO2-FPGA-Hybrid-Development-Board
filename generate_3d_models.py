#!/usr/bin/env python3
"""
Generates VRML 2.0 (.wrl) 3D Models for all STM32 Nucleo-F411RE Components
Designed for full fidelity in KiCad 3D Viewer (Alt+3).
Coordinates are in millimeters, used with KiCad footprint scale (0.3937 0.3937 0.3937).
"""

import os
import math

MODELS_DIR = r"C:\Users\srgeh\.gemini\antigravity\scratch\stm32_nucleo_f411re\3dmodels"
os.makedirs(MODELS_DIR, exist_ok=True)

def vrml_material(diffuse, specular=(0.3, 0.3, 0.3), shininess=0.3, transparency=0.0):
    dr, dg, db = diffuse
    sr, sg, sb = specular
    return f"""Appearance {{
        material Material {{
            diffuseColor {dr:.3f} {dg:.3f} {db:.3f}
            specularColor {sr:.3f} {sg:.3f} {sb:.3f}
            shininess {shininess:.2f}
            transparency {transparency:.2f}
        }}
    }}"""

# 1. LQFP-64 10x10mm
def gen_lqfp64():
    mat_body = vrml_material((0.15, 0.15, 0.15), (0.1, 0.1, 0.1), 0.2)
    mat_pin = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.95), 0.8) # Tin/silver
    mat_dot = vrml_material((0.85, 0.75, 0.2), (0.9, 0.8, 0.3), 0.5) # Gold pin-1 dot

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    # Body
    lines.append(f"""Transform {{
        translation 0 0 0.8
        children [
            Shape {{
                appearance {mat_body}
                geometry Box {{ size 10.0 10.0 1.4 }}
            }}
        ]
    }}""")
    # Pin 1 indicator dot
    lines.append(f"""Transform {{
        translation -3.8 3.8 1.51
        children [
            Shape {{
                appearance {mat_dot}
                geometry Cylinder {{ radius 0.45 height 0.05 }}
            }}
        ]
    }}""")
    # 64 Pins (16 per side, 0.5mm pitch)
    # Side 1: Bottom (Y = -5.75)
    for i in range(16):
        x = (i - 7.5) * 0.5
        # Bottom side
        lines.append(f"""Transform {{
            translation {x:.3f} -5.6 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 0.26 1.4 0.15 }}
                }}
            ]
        }}""")
        # Right side
        lines.append(f"""Transform {{
            translation 5.6 {x:.3f} 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 1.4 0.26 0.15 }}
                }}
            ]
        }}""")
        # Top side
        lines.append(f"""Transform {{
            translation {x:.3f} 5.6 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 0.26 1.4 0.15 }}
                }}
            ]
        }}""")
        # Left side
        lines.append(f"""Transform {{
            translation -5.6 {x:.3f} 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 1.4 0.26 0.15 }}
                }}
            ]
        }}""")

    lines.append("]}")
    with open(os.path.join(MODELS_DIR, "LQFP-64_10x10mm_P0.5mm.wrl"), "w") as f:
        f.write("\n".join(lines))

# 2. USB Type-C 16-Pin Receptacle
def gen_usbc():
    mat_metal = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.95), 0.9)
    mat_black = vrml_material((0.1, 0.1, 0.1), (0.2, 0.2, 0.2), 0.3)
    mat_gold = vrml_material((0.9, 0.75, 0.2), (0.95, 0.85, 0.3), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    # Outer Shield Shell
    lines.append(f"""Transform {{
        translation 0 0 1.6
        children [
            Shape {{
                appearance {mat_metal}
                geometry Box {{ size 9.0 7.3 3.2 }}
            }}
        ]
    }}""")
    # Inner Receptacle Cavity (Dark)
    lines.append(f"""Transform {{
        translation 0 -3.66 1.6
        children [
            Shape {{
                appearance {mat_black}
                geometry Box {{ size 8.4 0.2 2.6 }}
            }}
        ]
    }}""")
    # Internal Tongue
    lines.append(f"""Transform {{
        translation 0 -1.5 1.6
        children [
            Shape {{
                appearance {mat_black}
                geometry Box {{ size 6.6 4.0 0.7 }}
            }}
        ]
    }}""")
    # Gold Contacts on Tongue
    for i in range(8):
        x = (i - 3.5) * 0.7
        lines.append(f"""Transform {{
            translation {x:.2f} -1.5 2.0
            children [
                Shape {{
                    appearance {mat_gold}
                    geometry Box {{ size 0.35 3.0 0.1 }}
                }}
            ]
        }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, "USB_C_Receptacle_16P.wrl"), "w") as f:
        f.write("\n".join(lines))

# 3. 0603 Passive (Resistor / Capacitor)
def gen_0603(name, body_color):
    mat_body = vrml_material(body_color, (0.2, 0.2, 0.2), 0.3)
    mat_term = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.9), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    # Center Body
    lines.append(f"""Transform {{
        translation 0 0 0.45
        children [
            Shape {{
                appearance {mat_body}
                geometry Box {{ size 1.0 0.8 0.8 }}
            }}
        ]
    }}""")
    # Left Terminal
    lines.append(f"""Transform {{
        translation -0.65 0 0.45
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.35 0.82 0.82 }}
            }}
        ]
    }}""")
    # Right Terminal
    lines.append(f"""Transform {{
        translation 0.65 0 0.45
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.35 0.82 0.82 }}
            }}
        ]
    }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, f"{name}.wrl"), "w") as f:
        f.write("\n".join(lines))

# 4. 0805 Passive
def gen_0805(name, body_color):
    mat_body = vrml_material(body_color, (0.2, 0.2, 0.2), 0.3)
    mat_term = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.9), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    lines.append(f"""Transform {{
        translation 0 0 0.6
        children [
            Shape {{
                appearance {mat_body}
                geometry Box {{ size 1.2 1.25 1.0 }}
            }}
        ]
    }}""")
    lines.append(f"""Transform {{
        translation -0.8 0 0.6
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.45 1.28 1.02 }}
            }}
        ]
    }}""")
    lines.append(f"""Transform {{
        translation 0.8 0 0.6
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.45 1.28 1.02 }}
            }}
        ]
    }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, f"{name}.wrl"), "w") as f:
        f.write("\n".join(lines))

# 5. SOT-23-5 & SOT-23-6
def gen_sot23(name, pin_count):
    mat_body = vrml_material((0.15, 0.15, 0.15), (0.1, 0.1, 0.1), 0.2)
    mat_pin = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.9), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    lines.append(f"""Transform {{
        translation 0 0 0.6
        children [
            Shape {{
                appearance {mat_body}
                geometry Box {{ size 2.9 1.6 1.1 }}
            }}
        ]
    }}""")
    # Pins
    # Bottom 3 pins
    for i in [-0.95, 0.0, 0.95]:
        lines.append(f"""Transform {{
            translation {i} -1.1 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 0.4 0.8 0.15 }}
                }}
            ]
        }}""")
    # Top 2 or 3 pins
    top_pins = [-0.95, 0.95] if pin_count == 5 else [-0.95, 0.0, 0.95]
    for i in top_pins:
        lines.append(f"""Transform {{
            translation {i} 1.1 0.2
            children [
                Shape {{
                    appearance {mat_pin}
                    geometry Box {{ size 0.4 0.8 0.15 }}
                }}
            ]
        }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, f"{name}.wrl"), "w") as f:
        f.write("\n".join(lines))

# 6. Crystals (3225 and 3215)
def gen_crystal3225():
    mat_ceramic = vrml_material((0.3, 0.3, 0.3), (0.2, 0.2, 0.2), 0.2)
    mat_lid = vrml_material((0.8, 0.8, 0.85), (0.9, 0.9, 0.95), 0.85)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    lines.append(f"""Transform {{
        translation 0 0 0.3
        children [
            Shape {{
                appearance {mat_ceramic}
                geometry Box {{ size 3.2 2.5 0.5 }}
            }}
        ]
    }}""")
    lines.append(f"""Transform {{
        translation 0 0 0.65
        children [
            Shape {{
                appearance {mat_lid}
                geometry Box {{ size 3.0 2.3 0.25 }}
            }}
        ]
    }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, "Crystal_SMD_3225-4Pin.wrl"), "w") as f:
        f.write("\n".join(lines))

def gen_crystal3215():
    mat_lid = vrml_material((0.75, 0.75, 0.8), (0.85, 0.85, 0.9), 0.8)
    lines = ["#VRML V2.0 utf8", "Group { children ["]
    lines.append(f"""Transform {{
        translation 0 0 0.45
        children [
            Shape {{
                appearance {mat_lid}
                geometry Box {{ size 3.2 1.5 0.9 }}
            }}
        ]
    }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, "Crystal_SMD_3215-2Pin.wrl"), "w") as f:
        f.write("\n".join(lines))

# 7. Tactile Switches
def gen_tact_switch(name, btn_color):
    mat_base = vrml_material((0.15, 0.15, 0.15), (0.1, 0.1, 0.1), 0.2)
    mat_plate = vrml_material((0.8, 0.8, 0.85), (0.9, 0.9, 0.9), 0.8)
    mat_btn = vrml_material(btn_color, (0.4, 0.4, 0.4), 0.5)
    mat_pin = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.9), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    # Base
    lines.append(f"""Transform {{
        translation 0 0 1.2
        children [
            Shape {{
                appearance {mat_base}
                geometry Box {{ size 6.0 6.0 2.4 }}
            }}
        ]
    }}""")
    # Metal top plate
    lines.append(f"""Transform {{
        translation 0 0 2.45
        children [
            Shape {{
                appearance {mat_plate}
                geometry Box {{ size 5.8 5.8 0.1 }}
            }}
        ]
    }}""")
    # Plunger Button
    lines.append(f"""Transform {{
        translation 0 0 3.0
        rotation 1 0 0 1.5708
        children [
            Shape {{
                appearance {mat_btn}
                geometry Cylinder {{ radius 1.5 height 1.2 }}
            }}
        ]
    }}""")
    # 4 SMD terminal wings
    for px in [-3.5, 3.5]:
        for py in [-2.25, 2.25]:
            lines.append(f"""Transform {{
                translation {px} {py} 0.2
                children [
                    Shape {{
                        appearance {mat_pin}
                        geometry Box {{ size 1.2 0.8 0.2 }}
                    }}
                ]
            }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, f"{name}.wrl"), "w") as f:
        f.write("\n".join(lines))

# 8. LED 0603 Green
def gen_led0603():
    mat_dome = vrml_material((0.1, 0.85, 0.2), (0.3, 0.9, 0.4), 0.7, transparency=0.2)
    mat_term = vrml_material((0.85, 0.85, 0.88), (0.9, 0.9, 0.9), 0.8)

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    lines.append(f"""Transform {{
        translation 0 0 0.5
        children [
            Shape {{
                appearance {mat_dome}
                geometry Box {{ size 1.0 0.8 0.8 }}
            }}
        ]
    }}""")
    lines.append(f"""Transform {{
        translation -0.65 0 0.5
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.35 0.82 0.82 }}
            }}
        ]
    }}""")
    lines.append(f"""Transform {{
        translation 0.65 0 0.5
        children [
            Shape {{
                appearance {mat_term}
                geometry Box {{ size 0.35 0.82 0.82 }}
            }}
        ]
    }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, "LED_0603_1608Metric_Green.wrl"), "w") as f:
        f.write("\n".join(lines))

# 9. Pin Headers (1x06, 1x08, 1x10, 2x19)
def gen_pin_header(name, pins_x, pins_y):
    mat_plastic = vrml_material((0.12, 0.12, 0.12), (0.1, 0.1, 0.1), 0.2)
    mat_gold = vrml_material((0.9, 0.75, 0.15), (0.95, 0.85, 0.3), 0.9)

    bx = pins_x * 2.54
    by = pins_y * 2.54

    lines = ["#VRML V2.0 utf8", "Group { children ["]
    # Black plastic base
    lines.append(f"""Transform {{
        translation 0 0 1.25
        children [
            Shape {{
                appearance {mat_plastic}
                geometry Box {{ size {bx:.2f} {by:.2f} 2.5 }}
            }}
        ]
    }}""")
    # Gold square pins
    for ix in range(pins_x):
        px = (ix - (pins_x - 1) / 2.0) * 2.54
        for iy in range(pins_y):
            py = (iy - (pins_y - 1) / 2.0) * 2.54
            lines.append(f"""Transform {{
                translation {px:.3f} {py:.3f} 3.0
                children [
                    Shape {{
                        appearance {mat_gold}
                        geometry Box {{ size 0.64 0.64 8.0 }}
                    }}
                ]
            }}""")
    lines.append("]}")
    with open(os.path.join(MODELS_DIR, f"{name}.wrl"), "w") as f:
        f.write("\n".join(lines))

print("[*] Generating 3D Models in", MODELS_DIR)
gen_lqfp64()
gen_usbc()
gen_0603("R_0603_1608Metric", (0.12, 0.12, 0.12)) # Black resistor
gen_0603("C_0603_1608Metric", (0.76, 0.65, 0.50)) # Beige ceramic capacitor
gen_0805("C_0805_2012Metric", (0.76, 0.65, 0.50)) # Beige capacitor
gen_sot23("SOT-23-5", 5)
gen_sot23("SOT-23-6", 6)
gen_crystal3225()
gen_crystal3215()
gen_tact_switch("SW_SPST_PTS645_Blue", (0.15, 0.45, 0.85)) # Blue B1 USER
gen_tact_switch("SW_SPST_PTS645_Black", (0.15, 0.15, 0.15)) # Black B2 RESET
gen_tact_switch("SW_SPST_PTS645_Orange", (0.9, 0.5, 0.1)) # Orange BOOT0
gen_led0603()
gen_pin_header("PinHeader_1x06_P2.54mm_Vertical", 1, 6)
gen_pin_header("PinHeader_1x08_P2.54mm_Vertical", 1, 8)
gen_pin_header("PinHeader_1x10_P2.54mm_Vertical", 1, 10)
gen_pin_header("PinHeader_2x19_P2.54mm_Vertical", 2, 19)

print("[+] Successfully generated all 17 VRML 3D models!")
