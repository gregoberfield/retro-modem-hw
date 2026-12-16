# retro-modem-hw

Hardware for a Hayes Smartmodem-style retro WiFi modem / BBS host.

- SBC: Raspberry Pi Zero 2W (dev target), header kept Orange Pi Zero 3W-compatible where practical
- Carrier board: the Pi mounts on it; carries power, RS-232 (DB25), LED-board connector, display connector, audio amp, USB hub pigtail
- Front LED board: 9 red LEDs (HS AA CD OH RD SD TR MR WF) + rocker, on a cable
- Display: ST7789V 2.0" 240x320 SPI TFT, on standoffs beside the carrier, ribbon cable
- Tools: KiCad 10 (files are plain text, reviewed in Windows KiCad)
- Fab: JLCPCB or PCBWay (2-layer, 1.6mm, HASL)

See `docs/` for the design spec. KiCad projects live in `hardware/`.

## Layout
```
docs/        design spec, pin map, BOM
hardware/
  carrier/   carrier board KiCad project
  ledboard/  front LED board KiCad project
  lib/       shared project symbols/footprints
```
