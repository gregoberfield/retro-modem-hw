# Board partitioning & interconnects

## Carrier board
- Pi Zero 2W on M2.5 standoffs via 2x20 female header (Pi mounted components-up, sits above carrier)
- Power: USB-C input (5.1k CC pull-downs, power-only) -> rear latching switch header -> 2A polyfuse -> 5V rail -> header pins 2/4 + amp + hub
- RS-232: MAX3238 (SSOP-28) + female DB25 right-angle on rear edge
- Audio: MAX98357A (on-board, QFN, or module footprint) -> 2-pin JST-XH speaker
- J_DISP: 8-pin header -> ribbon to TFT (GND VCC SCL SDA RES DC CS BLK)
- J_LED: 2x5 IDC -> ribbon to front LED board (3V3, GND, SDA, SCL, INTA, ROCKER, spare x2)
- J_USB: 4-pin header for micro-USB OTG pigtail -> hub; hub 5V from carrier rail
- Mini-HDMI: off-board panel-mount extension cable

## Front LED board
- MCP23017 (SOIC-28), 9x 3mm red LEDs + 1k, rocker connector, 10-pin IDC
- LED spacing to match Hayes-style front bezel (TBD with enclosure)

## Fab
- JLCPCB/PCBWay 2-layer, 1.6mm, min 0.2mm track/space, LCSC part numbers in BOM for assembly option

## Decisions
- Assembly: JLCPCB PCBA for SMD (MAX98357A TQFN, ST3232 x2, passives). No THT MAX98357A exists; Adafruit 3006 module is the hand-solder fallback.
- Pi interface: 2x20 2.54mm header, Pi components-up on M2.5 standoffs.
