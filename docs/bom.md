# BOM (refs match hardware/carrier schematic; LCSC numbers filled at PCB/fab stage)

## Carrier
| Ref | Qty | Part | Value | Pkg | Assembly |
|---|---|---|---|---|---|
| J1 | 1 | USB-C power-only receptacle | - | SMD | JLC |
| R1, R2 | 2 | Resistor (CC pull-downs) | 5.1k | 0603 | JLC |
| J2 | 1 | Rear power switch | JST-PH 2p | THT 2.0 | hand |
| F1 | 1 | Polyfuse | 2A hold | 1812 | JLC |
| C15 | 1 | Bulk electrolytic | 470uF 10V | radial 8mm | hand |
| C1, C2 | 2 | 5V decoupling | 22uF / 100nF | 1206/0603 | JLC |
| J3 | 1 | 2x20 shrouded header (ribbon to Pi) | - | THT 2.54 | hand |
| U3, U4 | 2 | ST3232 RS-232 transceiver | - | SOIC-16 | JLC |
| C3-C12 | 10 | ST3232 charge-pump + VCC decoupling | 100nF | 0603 | JLC |
| J8 | 1 | DE9 female right-angle (housed, 4-40 jackscrew) | - | THT | hand |
| U2 | 1 | MAX98357A I2S amp | - | TQFN-16 3x3 | JLC (no THT version; Adafruit 3006 is the hand-build fallback) |
| R4 | 1 | Amp SD_MODE pull-up (enables, L+R/2) | 1M | 0603 | JLC |
| C13, C14 | 2 | Amp supply decoupling | 10uF / 100nF | 0805/0603 | JLC |
| J4 | 1 | Speaker | JST-PH 2p | THT 2.0 | hand |
| J6 | 1 | TFT 1x8 header | - | THT 2.54 | hand |
| Q1 | 1 | Backlight low-side switch | 2N7002 | SOT-23 | JLC |
| R5 | 1 | Q1 gate series | 100R | 0603 | JLC |
| R3 | 1 | Q1 gate pull-down | 100k | 0603 | JLC |
| J5 | 1 | LED board cable | 2x5 IDC | THT | hand |
| J7 | 1 | USB-hub 5V pigtail | JST-PH 2p | THT 2.0 | hand |

## LED board (not yet captured)
| Ref | Part | Pkg |
|---|---|---|
| U1 | MCP23017 | SOIC-28 |
| D1-D9 | 3mm red LED | THT |
| R1-R9 | 1k | 0603 |
| R10 | 10k RESET pull-up | 0603 |
| J1 | 2x5 IDC | THT |
| J2 | rocker 1x2 | THT |

## Carrier rev A — JLCPCB sourcing (catalog snapshot 2026-12-16)

Fab package: `hardware/carrier/fab/` (gerbers zip, `carrier-bom-jlc.csv`, `carrier-cpl.csv`, `carrier.step`).
Basic parts: all R/C and Q1. Extended (setup fee ~$3 each): U2 C910544, U3/U4 C165465, F1 C960026,
J1 C5246813 (low stock ~870 — alt TYPE-C-31-M-12 C165948 needs footprint swap), J8 C141882.
Through-hole connectors (J2–J8, C15) can be JLC THT-assembled or hand-soldered.
Before ordering: check CPL rotations in JLC's preview (U2/U3/U4/Q1/J1 most likely to need offsets).
