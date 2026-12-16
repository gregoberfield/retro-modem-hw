"""Union-find GND fill islands through vias/THT pads; for any island group not tied to the main
fill, add one via where it overlaps main-group copper on the opposite layer. Refill."""
import sys, pcbnew
B=sys.argv[1]; b=pcbnew.LoadBoard(B); M=pcbnew.FromMM; net=b.FindNet("/GND"); g=net.GetNetCode()
def fills():
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); F={}
    for z in b.Zones():
        for L in (pcbnew.F_Cu,pcbnew.B_Cu):
            if z.IsOnLayer(L): F[L]=z.GetFilledPolysList(L)
    return F
added=0
for it in range(6):
    F=fills(); Ls=(pcbnew.F_Cu,pcbnew.B_Cu)
    pts=[t.GetPosition() for t in b.GetTracks() if t.GetClass()=="PCB_VIA" and t.GetNetCode()==g]+[p.GetPosition() for fp in b.GetFootprints() for p in fp.Pads() if p.GetNetCode()==g and p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH]
    nodes=[(L,i) for L in Ls for i in range(F[L].OutlineCount())]
    par={n:n for n in nodes}
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    def hit(p,r=0): return [(L,i) for L in Ls for i in range(F[L].OutlineCount()) if F[L].Outline(i).PointInside(p,r)]
    for p in pts:
        h=hit(p,M(0.6))
        for x in h: par[f(x)]=f(h[0])
    big=max(nodes,key=lambda n:F[n[0]].Outline(n[1]).Area()); root=f(big)
    lone=[n for n in nodes if f(n)!=root]
    if not lone: break
    for L,i in lone:
        if f((L,i))==root: continue
        o=F[L].Outline(i); O=pcbnew.B_Cu if L==pcbnew.F_Cu else pcbnew.F_Cu
        bb=o.BBox(); y=bb.GetTop(); done=False
        while y<bb.GetBottom() and not done:
            x=bb.GetLeft()
            while x<bb.GetRight():
                P=pcbnew.VECTOR2I(int(x),int(y))
                ok=all(F[L].Contains(pcbnew.VECTOR2I(int(x+dx),int(y+dy))) and F[O].Contains(pcbnew.VECTOR2I(int(x+dx),int(y+dy))) for dx in (-M(.5),0,M(.5)) for dy in (-M(.5),0,M(.5)))
                if ok and any(f(n)==root for n in hit(P) if n[0]==O):
                    v=pcbnew.PCB_VIA(b); v.SetPosition(P); v.SetWidth(M(0.6)); v.SetDrill(M(0.3)); v.SetNet(net); b.Add(v); added+=1
                    par[f((L,i))]=root; done=True; break
                x+=M(0.2)
            y+=M(0.2)
        if not done: print("no spot for",L,i,[round(pcbnew.ToMM(v),1) for v in (bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom())])
fills(); b.Save(B); print("added",added)
