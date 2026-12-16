"""Add GND stitching vias on a 3 mm grid wherever a via fits clear of all copper/holes; refill."""
import sys, pcbnew
B=sys.argv[1]; b=pcbnew.LoadBoard(B); M=pcbnew.FromMM; g=b.FindNet("/GND")
E=b.GetBoardEdgesBoundingBox(); CL=M(0.35); R=M(0.3)
items=[]
for fp in b.GetFootprints():
    for p in fp.Pads(): items.append(p.GetEffectivePolygon(pcbnew.F_Cu) if p.IsOnLayer(pcbnew.F_Cu) else p.GetEffectivePolygon(pcbnew.B_Cu))
    if fp.GetReference().startswith("H"): items.append(None)
boxes=[]
for fp in b.GetFootprints():
    for p in fp.Pads():
        r=p.GetBoundingBox(); r.Inflate(CL+R); boxes.append(r)
    if fp.GetReference().startswith("H") or fp.GetReference()=="J8":
        r=fp.GetBoundingBox(False) if fp.GetReference().startswith("H") else None
        if r: boxes.append(r)
segs=[t for t in b.GetTracks()]
n=0
x=E.GetLeft()+M(2.5)
while x<E.GetRight()-M(2):
    y=E.GetTop()+M(2.5)
    while y<E.GetBottom()-M(2):
        P=pcbnew.VECTOR2I(int(x),int(y)); ok=True
        for r in boxes:
            if r.Contains(P): ok=False;break
        if ok:
            for t in segs:
                if t.HitTest(P, int(CL+R+t.GetWidth()/2)): ok=False;break
        if ok:
            v=pcbnew.PCB_VIA(b); v.SetPosition(P); v.SetWidth(M(0.6)); v.SetDrill(M(0.3)); v.SetNet(g); b.Add(v); n+=1
        y+=M(3)
    x+=M(3)
for t in b.GetTracks():
    if t.GetClass()=="PCB_TRACK" and t.GetWidth()<M(0.2): t.SetWidth(M(0.2))
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(B); print("vias",n)
