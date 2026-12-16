"""For each GND fill island with no via, drop a stitching via where both layers are filled; refill."""
import sys, pcbnew
B=sys.argv[1]; b=pcbnew.LoadBoard(B); M=pcbnew.FromMM; g=b.FindNet("/GND")
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
fills={}
for z in b.Zones():
    for L in (pcbnew.F_Cu,pcbnew.B_Cu):
        if z.IsOnLayer(L): fills[L]=z.GetFilledPolysList(L)
vias=[t.GetPosition() for t in b.GetTracks() if t.GetClass()=="PCB_VIA" and t.GetNetname()=="/GND"]
other={pcbnew.F_Cu:pcbnew.B_Cu,pcbnew.B_Cu:pcbnew.F_Cu}
added=0
for L,f in fills.items():
    for i in range(f.OutlineCount()):
        o=f.Outline(i)
        if any(o.PointInside(v) for v in vias): continue
        bb=o.BBox(); done=False
        y=bb.GetTop()
        while y<bb.GetBottom() and not done:
            x=bb.GetLeft()
            while x<bb.GetRight():
                P=pcbnew.VECTOR2I(int(x),int(y))
                if o.PointInside(P,M(0.45)) and f.Contains(P) and fills[other[L]].Contains(P):
                    # require margin on other layer too
                    ok=all(fills[other[L]].Contains(pcbnew.VECTOR2I(int(x+dx),int(y+dy))) for dx in (-M(.45),M(.45)) for dy in (-M(.45),M(.45)))
                    ok=ok and all(f.Contains(pcbnew.VECTOR2I(int(x+dx),int(y+dy))) for dx in (-M(.45),M(.45)) for dy in (-M(.45),M(.45)))
                    if ok:
                        v=pcbnew.PCB_VIA(b); v.SetPosition(P); v.SetWidth(M(0.6)); v.SetDrill(M(0.3)); v.SetNet(g); b.Add(v)
                        vias.append(P); added+=1; done=True; break
                x+=M(0.25)
            y+=M(0.25)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(B); print("added",added)
