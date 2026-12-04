# STM32 NUCLEO-F411RE KiCad Hardware Design

Complete 2-layer KiCad PCB design, fabrication outputs, 3D VRML models, and Python build scripts for an **STM32F411RET6** development board compatible with Arduino Uno R3 and ST Morpho headers.

## Key Specifications

- **MCU:** STM32F411RET6 (Arm Cortex-M4 @ 100 MHz, 512 KB Flash, 128 KB SRAM, LQFP-64)
- **Board Dimensions:** 70.0 mm × 54.0 mm (3.0 mm corner radius)
- **PCB Stackup:** 2-layer FR-4 (TG150), 1.6 mm thickness, 1 oz copper
- **Power:** USB Type-C (5.1 kΩ CC1/CC2 pull-downs, 500 mA polyfuse, USBLC6-2SC6 ESD protection) + AP2112K-3.3 / AMS1117-3.3 3.3V LDO + filtered `VDDA` analog rail
- **Clocks:** 8.000 MHz HSE crystal and 32.768 kHz LSE RTC crystal
- **Debug & Expansion:** 6-pin SWD header, Arduino Uno R3 headers (`CN5`, `CN6`, `CN8`, `CN9`), and dual-row 2×19 ST Morpho headers

## Repository Structure

| File / Folder | Description |
|:---|:---|
| `nucleo_f411re.kicad_pro` | KiCad project configuration |
| `nucleo_f411re.kicad_sch` | Full schematic |
| `nucleo_f411re.kicad_pcb` | 2-layer PCB layout and routing |
| `HARDWARE_DESIGN_SPEC.md` | Full hardware design specification, pinout table, and manufacturing guide |
| `gerbers/` | RS-274X Gerber layers and Excellon drill file (`.drl`) |
| `nucleo_f411re_gerbers.zip` | Packaged Gerber & drill archive ready for PCB fabrication |
| `BOM_nucleo_f411re.csv` | Bill of Materials with LCSC part numbers |
| `CPL_nucleo_f411re.csv` | Pick-and-place centroid coordinates for SMT assembly |
| `3dmodels/` | VRML (`.wrl`) 3D component models |
| `pcb_preview_top.svg` | Top-view vector render of the PCB |
| `pcb_viewer.html` | Interactive web-based PCB preview |
| `build_full_project.py`, `build_production_pcb.py`, `generate_3d_models.py`, `generator.py`, `test_init.py` | Python scripts used to generate the project files and 3D models |

See [HARDWARE_DESIGN_SPEC.md](HARDWARE_DESIGN_SPEC.md) for detailed pinout tables, power architecture, stackup parameters, and fabrication instructions.
