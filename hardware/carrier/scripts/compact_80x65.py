"""Compact carrier to 80x65 mm (x120-200, y100-165): move parts, M3 holes on a 62x41 rectangle,
strip routing/vias, reshape outline + GND zones. Reroute afterwards (Freerouting)."""
import sys, pcbnew
B=sys.argv[1]; b=pcbnew.LoadBoard(B); M=pcbnew.FromMM
X0,Y0,X1,Y1=120,100,200,165
moves={ # ref: (x,y) absolute
 "H1":(124,112),"H2":(186,112),"H3":(124,153),"H4":(186,153),
 "R3":(131,112),"Q1":(135,112),"R5":(135,117),
 "U3":(129,137),"C3":(123,130),"C4":(127,130),"C5":(131,130),"C6":(135,130),"C7":(136.5,137),"C12":(153,137),"J2":(165,161.65),"J1":(178,162.05),"R1":(176,155),"R2":(180,155),
 "C15":(165,136),"F1":(176,149),
}
dy_rear={"J8":-5}
for fp in b.GetFootprints():
    r=fp.GetReference(); p=fp.GetPosition()
    if r in moves: fp.SetPosition(pcbnew.VECTOR2I(M(moves[r][0]),M(moves[r][1])))
    if r in dy_rear: fp.SetPosition(pcbnew.VECTOR2I(p.x,p.y+M(dy_rear[r])))
for t in list(b.GetTracks()): b.Delete(t)
for d in list(b.GetDrawings()):
    if d.GetLayerName()=="Edge.Cuts": b.Delete(d)
pts=[(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]
for i in range(4):
    s=pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(M(0.1))
    s.SetStart(pcbnew.VECTOR2I(M(pts[i][0]),M(pts[i][1]))); s.SetEnd(pcbnew.VECTOR2I(M(pts[(i+1)%4][0]),M(pts[(i+1)%4][1]))); b.Add(s)
for z in b.Zones():
    o=z.Outline()
    for i in range(o.FullPointCount()):
        v=o.CVertex(i); o.SetVertex(i,pcbnew.VECTOR2I(M(X0) if pcbnew.ToMM(v.x)<150 else M(X1), M(Y0) if pcbnew.ToMM(v.y)<130 else M(Y1)))
b.Save(B)
# overlap report
fps=list(b.GetFootprints())
def bb(f):
    c=f.GetCourtyard(pcbnew.F_CrtYd); r=c.BBox() if c.OutlineCount() else f.GetBoundingBox(False)
    return [pcbnew.ToMM(v) for v in (r.GetLeft(),r.GetTop(),r.GetRight(),r.GetBottom())]
for i,a in enumerate(fps):
    A=bb(a)
    if A[0]<X0 or A[1]<Y0 or (A[2]>X1) : print("OUT",a.GetReference(),A)
    for c in fps[i+1:]:
        C=bb(c)
        if A[0]<C[2] and C[0]<A[2] and A[1]<C[3] and C[1]<A[3]: print("OVL",a.GetReference(),c.GetReference(),A,C)
print("saved")
