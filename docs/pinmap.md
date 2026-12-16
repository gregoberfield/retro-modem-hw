# Pi Zero 2W header pin map (locked; matches hardware/carrier schematic)

Carrier header = J3 (2x20). Net names are the schematic labels.

| Function | Pin | GPIO | Net | Notes |
|---|---|---|---|---|
| TFT MOSI / SCLK / CS | 19 / 23 / 24 | 10 / 11 / 8 | SPI_MOSI / SPI_SCLK / SPI_CE0 | SPI0 CE0 |
| TFT DC / RST | 22 / 13 | 25 / 27 | TFT_DC / TFT_RST | |
| TFT backlight PWM | 33 | 13 | TFT_BL_PWM | PWM1 -> R5 100R -> Q1 2N7002 gate (R3 100k pull-down = backlight off at boot) |
| I2S BCLK / LRCLK / DIN | 12 / 35 / 40 | 18 / 19 / 21 | I2S_* | MAX98357A (U2) |
| I2C SDA / SCL | 3 / 5 | 2 / 3 | I2C_SDA / I2C_SCL | to LED board, MCP23017 @0x20 |
| MCP23017 INTA | 7 | 4 | MCP_INT | to LED board |
| UART TX / RX | 8 / 10 | 14 / 15 | UART_TX / UART_RX | PL011, dtoverlay=disable-bt |
| UART RTS0 (Pi out) -> DE9 CTS | 11 | 17 | CTS_OUT | hardware flow control |
| UART CTS0 (Pi in) <- DE9 RTS | 36 | 16 | RTS_IN | hardware flow control |
| DTR in | 15 | 22 | DTR_IN | |
| DCD out (also drives DSR) | 16 | 23 | DCD_OUT | |
| RI out | 18 | 24 | RI_OUT | |
| Front rocker sense | 37 | 26 | ROCKER | via LED-board cable; to GND, internal pull-up |
| LED-board spare 1 / 2 | 31 / 32 | 6 / 12 | LB_SPARE1 / LB_SPARE2 | routed to LED-board cable (future buttons) |
| Spare (no-connect) | 21, 26, 27, 28, 29, 38 | 9, 7, ID_SD, ID_SC, 5, 20 | - | 27/28 are HAT EEPROM pins, leave free |

Note: earlier draft listed RTS in on pin 11 and CTS out on pin 36. That was backwards
for the PL011 (GPIO16 = CTS0 input, GPIO17 = RTS0 output); the schematic is correct.

## RS-232 transceivers (2x ST3232, U3/U4)
| Chip | T1 | T2 | R1 | R2 |
|---|---|---|---|---|
| U3 | UART_TX -> DE9 2 (RD) | CTS_OUT -> DE9 8 (CTS) | DE9 3 (TD) -> UART_RX | DE9 7 (RTS) -> RTS_IN |
| U4 | DCD_OUT -> DE9 1+6 (DCD/DSR) | RI_OUT -> DE9 9 (RI) | DE9 4 (DTR) -> DTR_IN | unused (input to GND, output NC) |

## LED board cable (J5, 2x5 IDC)
1 +3V3, 2 GND, 3 SDA, 4 GND, 5 SCL, 6 GND, 7 MCP_INT, 8 ROCKER, 9 LB_SPARE1, 10 LB_SPARE2.

## MCP23017 (LED board)
GPA0 HS, GPA1 AA, GPA2 CD, GPA3 OH, GPA4 RD, GPA5 SD, GPA6 TR, GPA7 MR, GPB0 WF, GPB1-6 spare (buttons), GPB7 unused.
Each: pin -> 1k -> LED -> GND.

## DE9 female (DCE, J8)
Switched from DB25 to DE9 for availability and plug-in compatibility with USB-serial adapters (which are DE9 male).

1 DCD out, 2 RD out, 3 TD in, 4 DTR in, 5 GND, 6 DSR out (=DCD), 7 RTS in, 8 CTS out, 9 RI out. Shell to GND.

A PC with a DE9 male port, or a USB-serial adapter, connects with a straight-through DE9 M/F cable. Vintage DB25 machines need a standard 9-to-25 modem adapter.
