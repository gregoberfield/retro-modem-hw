# Pi Zero 2W header pin map (locked)

| Function | Pin | GPIO | Notes |
|---|---|---|---|
| TFT MOSI / SCLK / CS | 19 / 23 / 24 | 10 / 11 / 8 | SPI0 CE0 |
| TFT DC / RST | 22 / 13 | 25 / 27 | |
| TFT backlight PWM | 33 | 13 | via 2N7002 low-side |
| I2S BCLK / LRCLK / DIN | 12 / 35 / 40 | 18 / 19 / 21 | MAX98357A |
| I2C SDA / SCL | 3 / 5 | 2 / 3 | MCP23017 @0x20 (on LED board) |
| MCP23017 INTA | 7 | 4 | |
| UART TX / RX | 8 / 10 | 14 / 15 | PL011, dtoverlay=disable-bt |
| UART RTS(in from DTE) / CTS(out) | 11 / 36 | 17 / 16 | |
| DTR in | 15 | 22 | |
| DCD out (also DSR) | 16 | 23 | |
| RI out | 18 | 24 | |
| Front rocker sense | 37 | 26 | to GND, internal pull-up |
| Spare | 26, 29, 31, 32, 38, 21 | 7, 5, 6, 12, 20, 9 | |

## MCP23017 (LED board)
GPA0 HS, GPA1 AA, GPA2 CD, GPA3 OH, GPA4 RD, GPA5 SD, GPA6 TR, GPA7 MR, GPB0 WF, GPB1-6 spare (buttons), GPB7 unused.
Each: pin -> 1k -> LED -> GND.

## DB25 female (DCE)
2 TD in, 3 RD out, 4 RTS in, 5 CTS out, 6 DSR out (=DCD), 7 GND, 8 DCD out, 20 DTR in, 22 RI out.
