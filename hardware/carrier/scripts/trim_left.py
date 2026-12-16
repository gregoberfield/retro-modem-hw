"""Move the left board edge to X_NEW (mm), drop stitching vias/GND stubs outside, resize GND zones, refill."""
import sys, pcbnew
X_NEW = float(sys.argv[1]) if len(sys.argv) > 1 else 110.0
M = 1.0  # keep-in margin for vias/tracks from edge
b = pcbnew.LoadBoard("carrier.kicad_pcb")
mm = pcbnew.FromMM
for d in list(b.GetDrawings()):
    if d.GetLayerName() != "Edge.Cuts": continue
    s, e = d.GetStart(), d.GetEnd()
    if pcbnew.ToMM(s.x) < X_NEW: s.x = mm(X_NEW)
    if pcbnew.ToMM(e.x) < X_NEW: e.x = mm(X_NEW)
    d.SetStart(s); d.SetEnd(e)
    if d.GetStart() == d.GetEnd(): pass
doomed = [t for t in b.GetTracks() if pcbnew.ToMM(t.GetBoundingBox().GetLeft()) < X_NEW + M]
for t in doomed:
    assert "GND" in t.GetNetname(), t.GetNetname()
removed = len(doomed)
for t in doomed:
    b.Delete(t)
for z in b.Zones():
    o = z.Outline()
    for i in range(o.FullPointCount()):
        v = o.CVertex(i)
        if pcbnew.ToMM(v.x) < X_NEW: o.SetVertex(i, pcbnew.VECTOR2I(mm(X_NEW), v.y))
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save("carrier.kicad_pcb")
print("removed", removed, "items; new width", 200 - X_NEW)
