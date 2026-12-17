# Hand-assembly BOM (Mouser / DigiKey / Arrow)

File: `hardware/carrier/fab/carrier-bom-distributor.csv`

The JLC BOM uses LCSC numbers and several China-only parts (BH254V headers, PZ254V, D-DMR009PF DB9, BSMD1812 fuse, ERS1AM electrolytic, UniOhm resistors) that western distributors don't carry. This file swaps those for equivalents that Mouser/DigiKey/Arrow stock, matched by manufacturer part number.

## Uploading
- **DigiKey:** myLists > BOM Manager > Upload. Map `Manufacturer Part Number` and a quantity column.
- **Mouser:** BOM Tool (mouser.com/bom). Map `Manufacturer Part Number` and quantity.
- **Arrow:** BOM Tool. Same mapping.
- **Octopart BOM tool** prices the same file across all three at once.

`Qty Per Board` is exact. `Qty To Order` adds spares for one board (passives bought in 10/50 to hit price breaks). Map whichever you want.

## Check before ordering
1. **J8 (DE9):** the footprint is KiCad `DSUB-9_Socket_Horizontal_..._EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm`. Confirm the chosen connector's datasheet matches pin-row-to-edge 9.90mm and board-lock hole offset 11.32mm. If not, pick the part that does or tell Wintermute to change the footprint.
2. **J1 (USB-C):** footprint is GCT USB4125 6P top-mount. Buy the USB4125 variant in stock; the GF-A mechanicals are identical across plating suffixes.
3. **J6:** any 1x8 2.54mm male header works (or break one off a 1x40 strip).
4. **J3/J5:** any 2x20 / 2x5 shrouded box header, 2.54mm, vertical, keyed.
5. Distributors substitute or go out of stock; the tools will flag unmatched lines.

## Assembly order (hot air + iron)
1. U2 (TQFN, needs hot air; paste or tinned pads + flux; check the center pad).
2. U3, U4, Q1, then 0603/0805/1206 passives and F1.
3. J1 USB-C (hot air or fine iron; the shell tabs are THT).
4. Through-hole last: J2-J8, C15 (watch polarity).
5. Before plugging in a Pi: check 5V-to-GND isn't shorted, then power with USB-C alone and measure 5V on J3 pin 2.
