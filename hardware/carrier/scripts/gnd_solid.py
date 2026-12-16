"""Solid (non-thermal) GND zone connections for all SMD GND pads + listed THT pads; refill."""
import pcbnew, sys
B=sys.argv[1]; b=pcbnew.LoadBoard(B)
tht={'J5','J7'}
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.GetNetname()!='/GND': continue
        if p.GetAttribute()==pcbnew.PAD_ATTRIB_SMD or fp.GetReference() in tht:
            p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(B); print('ok')
