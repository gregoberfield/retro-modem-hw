import pcbnew, math, sys, collections
path = sys.argv[1]
b = pcbnew.LoadBoard(path)
MM = pcbnew.FromMM
def corners():
    ts = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
    ends = collections.defaultdict(list)
    for t in ts:
        for p in (t.GetStart(), t.GetEnd()):
            ends[(t.GetLayer(), p.x, p.y)].append(t)
    # skip points that land on pads/vias (they're junctions, not bends)
    out = []
    for (L, x, y), lst in ends.items():
        if len(lst) != 2: continue
        a, c = lst
        oa = [p for p in (a.GetStart(), a.GetEnd()) if (p.x, p.y) != (x, y)]
        oc = [p for p in (c.GetStart(), c.GetEnd()) if (p.x, p.y) != (x, y)]
        if not oa or not oc: continue
        v1 = (oa[0].x - x, oa[0].y - y); v2 = (oc[0].x - x, oc[0].y - y)
        n1, n2 = math.hypot(*v1), math.hypot(*v2)
        if not n1 or not n2: continue
        ang = math.degrees(math.acos(max(-1, min(1, (v1[0]*v2[0]+v1[1]*v2[1])/(n1*n2)))))
        if ang < 134: out.append((a, c, x, y, v1, v2, n1, n2, ang))
    return out
fixed = 0
for _ in range(5):
    cs = corners()
    if not cs: break
    a, c, x, y, v1, v2, n1, n2, ang = cs[0]
    d = min(MM(0.8), 0.45 * n1, 0.45 * n2)
    if ang < 80: d = min(MM(1.2), 0.45 * n1, 0.45 * n2)
    pa = pcbnew.VECTOR2I(int(x + v1[0] / n1 * d), int(y + v1[1] / n1 * d))
    pc = pcbnew.VECTOR2I(int(x + v2[0] / n2 * d), int(y + v2[1] / n2 * d))
    for t, p in ((a, pa), (c, pc)):
        if (t.GetStart().x, t.GetStart().y) == (x, y): t.SetStart(p)
        else: t.SetEnd(p)
    n = pcbnew.PCB_TRACK(b); n.SetStart(pa); n.SetEnd(pc)
    n.SetWidth(min(a.GetWidth(), c.GetWidth())); n.SetLayer(a.GetLayer()); n.SetNet(a.GetNet())
    b.Add(n); fixed += 1
    if fixed < 100: _ = None
# loop until done (re-scan each fix because geometry changes)
while True:
    cs = corners()
    if not cs or fixed > 200: break
    a, c, x, y, v1, v2, n1, n2, ang = cs[0]
    d = min(MM(0.8 if ang >= 80 else 1.2), 0.45 * n1, 0.45 * n2)
    pa = pcbnew.VECTOR2I(int(x + v1[0] / n1 * d), int(y + v1[1] / n1 * d))
    pc = pcbnew.VECTOR2I(int(x + v2[0] / n2 * d), int(y + v2[1] / n2 * d))
    for t, p in ((a, pa), (c, pc)):
        if (t.GetStart().x, t.GetStart().y) == (x, y): t.SetStart(p)
        else: t.SetEnd(p)
    n = pcbnew.PCB_TRACK(b); n.SetStart(pa); n.SetEnd(pc)
    n.SetWidth(min(a.GetWidth(), c.GetWidth())); n.SetLayer(a.GetLayer()); n.SetNet(a.GetNet())
    b.Add(n); fixed += 1
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(path)
print("chamfered", fixed, "remaining", len(corners()))
