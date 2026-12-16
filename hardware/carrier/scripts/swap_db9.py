"""Swap J8 DB25 -> DE9 (DCE) in place, assign nets, strip routing (keep free GND stitching vias)."""
import pcbnew, collections
B='/work/retro-modem-hw/hardware/carrier/carrier.kicad_pcb'
b=pcbnew.LoadBoard(B)
old=b.FindFootprintByReference('J8')
p1=old.FindPadByNumber('1').GetPosition()
pins=[old.FindPadByNumber(str(i)).GetPosition() for i in (1,13)]
cx=(pins[0].x+pins[1].x)//2
new=pcbnew.FootprintLoad('/usr/share/kicad/footprints/Connector_Dsub.pretty',
  'DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm')
new.SetOrientation(old.GetOrientation()); new.SetPosition(pcbnew.VECTOR2I(0,0))
q1=new.FindPadByNumber('1').GetPosition(); q5=new.FindPadByNumber('5').GetPosition()
ncx=(q1.x+q5.x)//2
new.SetPosition(pcbnew.VECTOR2I(cx-ncx, p1.y-q1.y))
new.SetReference('J8'); new.SetValue('DE9_F_DCE')
new.SetPath(old.GetPath()); new.SetFPIDAsString('Connector_Dsub:DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset9.90mm_Housed_MountingHolesOffset11.32mm')
nm={'1':'/RS_DCD','2':'/RS_RXD','3':'/RS_TXD','4':'/RS_DTR','5':'/GND','6':'/RS_DCD','7':'/RS_RTS','8':'/RS_CTS','9':'/RS_RI','SH':'/GND'}
b.Remove(old); b.Add(new)
for p in new.Pads():
    n=nm.get(p.GetNumber())
    if n: p.SetNet(b.FindNet(n))
# strip routing; keep GND vias with no track endpoint on them
ends=collections.Counter()
for t in b.GetTracks():
    if t.GetClass()=='PCB_TRACK':
        for q in (t.GetStart(),t.GetEnd()): ends[(q.x,q.y)]+=1
rm=[t for t in b.GetTracks() if not (t.GetClass()=='PCB_VIA' and t.GetNetname()=='/GND' and ends[(t.GetPosition().x,t.GetPosition().y)]==0)]
for t in rm: b.Remove(t)
print('removed',len(rm),'kept vias',len(b.GetTracks()))
b.Save(B)
