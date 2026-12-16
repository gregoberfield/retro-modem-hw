# Board partitioning & interconnects

## Carrier board
- Pi Zero 2W components-up on the case floor, 40-pin ribbon to carrier J3
- Power: USB-C input (5.1k CC pull-downs, power-only) -> rear latching switch header -> 2A polyfuse -> 5V rail -> header pins 2/4 + amp + hub
- RS-232: 2x ST3232 + female DE9 right-angle on rear edge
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
- Pi interface: 2x20 2.54mm shrouded header J3 + 40-pin ribbon; Pi on case-floor standoffs.
- **Board size: 80 x 65 mm** (compacted from 80 x 65; RS-232 section and DB9 moved left, rear edge pulled in 5 mm). Four M3 mounting holes on a **62 x 41 mm rectangle**, measured from the board top-left corner: (4,12), (66,12), (4,53), (66,53). The Pi header (J3) occupies the right strip, so the right-hand holes sit 14 mm in from the right edge.

## Mechanical decisions (rev A placement)

- **Pi Zero 2W mounts to the case floor** on its own M2.5 standoffs, not on the carrier. The carrier has only its four M3 holes.
- **Pi sits to the right of the carrier** (viewed from the rear). The 2x20 ribbon header J3 is on the carrier right edge, so the 40-pin ribbon is short and straight.
- **Rear panel, left to right (viewed from behind):** DE9 (on the carrier) | carrier rear switch header J2 + USB-C power J1 | Pi-side cluster: mini-HDMI to HDMI panel extension, USB hub panel ports.
  HDMI and USB use panel-mount extension cables, so the Pi position only needs to keep those cables short.
- **Rear wall is 3 mm thick.** The DE9 shell overhangs the carrier edge by about 8 mm (same housed footprint family as before). The metal flange sits behind the wall and the shell passes through a D-cutout. Place the carrier so that its rear edge is about 5 mm inside the walls
## Mechanical decisions (rev A placement)

- **Pi Zero 2W mounts to the case floor** on its own M2.5 standoffs, not on the carrier. The carrier has only its four M3 mounting holes. It connects to the Pi with a 40-pin ribbon.
- **The Pi sits to the right of the carrier** (viewed from the rear). The 2x20 ribbon header J3 is on the carrier's right edge, so the ribbon is short and straight.
- **Rear panel, left to right (viewed from behind):** DE9 (carrier) | rear switch header J2 + USB-C power J1 (carrier) | HDMI + USB-A (Pi side, panel-mount extension cables).
- **J4 (speaker) and J7 (hub power)** moved to the front edge to make room for J3.
