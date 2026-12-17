# LED board BOM (draft, schematic not yet captured)

| Ref | Qty | Part | MPN (Mouser/DigiKey) | Pkg |
|---|---|---|---|---|
| U1 | 1 | MCP23017 I2C GPIO expander, addr 0x20 | MCP23017-E/SO (THT alt: MCP23017-E/SP) | SOIC-28 |
| C1 | 1 | U1 decoupling 100nF | CC0603KRX7R9BB104 | 0603 |
| C2 | 1 | Bulk 10uF on 3.3V | CL21A106KAYNNNE | 0805 |
| C3 | 1 | Rocker debounce 100nF (optional) | CC0603KRX7R9BB104 | 0603 |
| D1-D9 | 9 | 3mm red LED (HS AA CD OH RD SD TR MR WF) | WP710A10ID (Kingbright) or yours | THT |
| R1-R9 | 9 | LED series 1k (~1.3mA) | RC0603FR-071KL | 0603 |
| R10 | 1 | RESET pull-up 10k | RC0603FR-0710KL | 0603 |
| J1 | 1 | 2x5 shrouded header (ribbon to carrier J5) | 61201021621 | THT |
| J2 | 1 | Rocker switch connector | B2B-PH-K-S(LF)(SN) | THT |

No I2C pull-ups: the Pi has 1.8k on GPIO2/3. A0-A2 tied to GND.

## Cables (both boards)
- 2x5 IDC female-female ribbon, 2.54mm, ~150mm (carrier J5 to LED board J1)
- 2x20 IDC female-female ribbon, 2.54mm (carrier J3 to Pi header)
