"""Tie MAX98357A GND pins 3/11 to the exposed pad and stitch the EP to B.Cu GND."""
import pcbnew, sys
B=sys.argv[1]; b=pcbnew.LoadBoard(B); M=pcbnew.FromMM
u=b.FindFootprintByReference('U2'); g=b.FindNet('/GND'); ep=u.FindPadByNumber('17').GetPosition()
def trk(a,c):
    t=pcbnew.PCB_TRACK(b); t.SetStart(a); t.SetEnd(c); t.SetWidth(M(0.25)); t.SetLayer(pcbnew.F_Cu); t.SetNet(g); b.Add(t)
for n in ('3','11'):
    p=u.FindPadByNumber(n).GetPosition()
    trk(p, pcbnew.VECTOR2I(ep.x+(M(-0.4) if p.x<ep.x else M(0.4)), p.y))
for dx,dy in ((-0.3,-0.3),(-0.3,0.3)):
    v=pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I(ep.x+M(dx),ep.y+M(dy))); v.SetWidth(M(0.5)); v.SetDrill(M(0.3)); v.SetNet(g); b.Add(v)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(B); print('ok')
