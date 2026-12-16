"""Tidy silkscreen/fab text, clip DB25 silk at board edge, fix starved GND thermals."""
import pcbnew
B='carrier.kicad_pcb'
b=pcbnew.LoadBoard(B)
E=b.GetBoardEdgesBoundingBox(); M=pcbnew.FromMM(0.6)
L,T,R,Bt=E.GetLeft()+M,E.GetTop()+M,E.GetRight()-M,E.GetBottom()-M
def clamp(t):
    r=t.GetBoundingBox(); dx=dy=0
    if r.GetLeft()<L: dx=L-r.GetLeft()
    if r.GetRight()>R: dx=R-r.GetRight()
    if r.GetTop()<T: dy=T-r.GetTop()
    if r.GetBottom()>Bt: dy=Bt-r.GetBottom()
    if dx or dy: t.Move(pcbnew.VECTOR2I(int(dx),int(dy)))
for fp in b.GetFootprints():
    c=fp.GetBoundingBox(False,False).GetCenter()
    v=fp.Value()
    v.SetPosition(c); v.SetTextAngleDegrees(0)
    v.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.6),pcbnew.FromMM(0.6))); v.SetTextThickness(pcbnew.FromMM(0.1))
    clamp(v); clamp(fp.Reference())
    if fp.GetReference()=='J8':
        for g in fp.GraphicalItems():
            if 'Silk' in g.GetLayerName() and g.GetClass()=='PCB_SHAPE':
                for get,set_ in ((g.GetStart,g.SetStart),(g.GetEnd,g.SetEnd)):
                    p=get()
                    if p.y>Bt: set_(pcbnew.VECTOR2I(p.x,int(Bt)))
# starved thermals -> solid zone connection on these GND pads
for ref,pads in {'U2':['11'],'Q1':['2'],'J3':['9','20']}.items():
    fp=b.FindFootprintByReference(ref)
    for p in fp.Pads():
        if p.GetNumber() in pads: p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(B); print('ok')
