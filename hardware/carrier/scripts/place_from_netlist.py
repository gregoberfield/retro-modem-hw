import pcbnew, re, sys
NET = "/tmp/carrier.net"
OUT = "/work/retro-modem-hw/hardware/carrier/carrier.kicad_pcb"
FPROOT = "/usr/share/kicad/footprints"

def parse(s):
    tok = re.findall(r'\(|\)|"(?:\\.|[^"\\])*"|[^\s()]+', s)
    st = [[]]
    for t in tok:
        if t == '(':
            st.append([])
        elif t == ')':
            x = st.pop(); st[-1].append(x)
        else:
            st[-1].append(t[1:-1] if t.startswith('"') else t)
    return st[0][0]
root = parse(open(NET).read())
def find(n, key): return [c for c in n if isinstance(c, list) and c and c[0] == key]
comps = find(find(root, 'components')[0], 'comp')
nets = find(find(root, 'nets')[0], 'net')
print("comps", len(comps), "nets", len(nets))

board = pcbnew.CreateEmptyBoard()
board.SetCopperLayerCount(2)
def mm(v): return pcbnew.FromMM(v)

# Board 100 x 70 mm, origin (100,100). Top edge (y=100) = front panel side, bottom edge (y=170) = rear panel.
OX, OY, W, H = 100.0, 100.0, 100.0, 70.0
# targets are COURTYARD-BOX CENTRES (cx, cy, rot); 'edge' entries snap box to an edge
P = {
 'J3': (7.5, 33.0, 0),          # 2x20 IDC to Pi ribbon, left edge
 'J8': (44.0, None, 0),          # DB25, snapped to rear edge (overhangs)
 'J2': (77.0, None, 0),          # rear power switch JST
 'J1': (89.5, None, 0),          # USB-C, snapped to rear edge
 'F1': (82.0, 50.0, 0),
 'C15': (70.0, 48.0, 0), 'C1': (82.0, 44.5, 0), 'C2': (88.0, 44.5, 0),
 'R1': (93.0, 46.0, 90), 'R2': (96.0, 46.0, 90),
 'J7': (95.5, 36.0, 90),         # hub pigtail power
 'U3': (26.0, 37.0, 90), 'U4': (46.0, 37.0, 90),
 'U2': (80.0, 20.0, 0), 'R4': (80.0, 26.0, 0), 'C13': (74.0, 20.0, 90), 'C14': (74.0, 24.5, 90),
 'J4': (95.5, 20.0, 90),
 'J6': (33.0, 3.5, 90),          # TFT 1x8 front edge
 'J5': (58.0, 6.0, 90),          # LED board IDC front edge
 'Q1': (22.0, 12.0, 0), 'R5': (22.0, 17.0, 0), 'R3': (17.5, 12.0, 90),
 # RS-232 charge-pump caps (C3-C12) around the ST3232s
 'C3': (20.0, 30.0, 0), 'C4': (24.0, 30.0, 0), 'C5': (28.0, 30.0, 0), 'C6': (32.0, 30.0, 0), 'C7': (32.0, 37.0, 90),
 'C8': (40.0, 30.0, 0), 'C9': (44.0, 30.0, 0), 'C10': (48.0, 30.0, 0), 'C11': (52.0, 30.0, 0), 'C12': (52.0, 37.0, 90),
}
mods = {}; auto = []
for c in comps:
    ref = find(c, 'ref')[0][1]
    fp = find(c, 'footprint')
    if not fp or not fp[0][1]: continue
    lib, name = fp[0][1].split(':')
    m = pcbnew.FootprintLoad(f"{FPROOT}/{lib}.pretty", name)
    if m is None:
        print("MISSING", lib, name); sys.exit(1)
    m.SetReference(ref); m.SetValue(find(c, 'value')[0][1])
    board.Add(m); mods[ref] = m
    x, y, r = P[ref]
    m.SetOrientationDegrees(r)
    m.SetPosition(pcbnew.VECTOR2I(0,0))
    bb = m.GetCourtyard(pcbnew.F_CrtYd).BBox()
    if bb.GetWidth()==0: bb = m.GetBoundingBox(False)
    cxo = pcbnew.ToMM(bb.GetCenter().x); cyo = pcbnew.ToMM(bb.GetCenter().y)
    if y is None:   # snap: pads side on board, body to rear edge. Bottom of box = edge + overhang
        hh = pcbnew.ToMM(bb.GetHeight())
        ov = {'J8': 8.0, 'J1': 1.0, 'J2': 0.0}[ref]
        y = H + ov - hh/2
    m.SetPosition(pcbnew.VECTOR2I(mm(OX+x-cxo), mm(OY+y-cyo)))

for n in nets:
    name = find(n, 'name')[0][1]
    ni = pcbnew.NETINFO_ITEM(board, name); board.Add(ni)
    for nd in find(n, 'node'):
        ref = find(nd, 'ref')[0][1]; pin = find(nd, 'pin')[0][1]
        if ref in mods:
            for pad in mods[ref].Pads():
                if pad.GetNumber() == pin: pad.SetNet(ni)

def line(x1,y1,x2,y2):
    s = pcbnew.PCB_SHAPE(board); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pcbnew.VECTOR2I(mm(x1),mm(y1))); s.SetEnd(pcbnew.VECTOR2I(mm(x2),mm(y2)))
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1)); board.Add(s)
for a in [(OX,OY,OX+W,OY),(OX+W,OY,OX+W,OY+H),(OX+W,OY+H,OX,OY+H),(OX,OY+H,OX,OY)]: line(*a)
for i,(x,y) in enumerate([(OX+16,OY+4),(OX+W-4,OY+4),(OX+16,OY+H-22),(OX+W-4,OY+H-12)]):
    h = pcbnew.FootprintLoad(f"{FPROOT}/MountingHole.pretty", "MountingHole_3.2mm_M3")
    h.SetReference(f"H{i+1}"); h.SetPosition(pcbnew.VECTOR2I(mm(x),mm(y))); board.Add(h)
gnd = board.FindNet("GND")
for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
    z = pcbnew.ZONE(board); z.SetLayer(layer); z.SetNet(gnd)
    o = z.Outline(); o.NewOutline()
    for (x,y) in [(OX,OY),(OX+W,OY),(OX+W,OY+H),(OX,OY+H)]: o.Append(mm(x),mm(y))
    z.SetLocalClearance(mm(0.3)); board.Add(z)
pcbnew.SaveBoard(OUT, board)
print("placed", len(mods), "auto:", auto)
for r,m in sorted(mods.items()):
    bb = m.GetCourtyard(pcbnew.F_CrtYd).BBox() if hasattr(m,'GetCourtyard') else m.GetBoundingBox()
    print(r, round(pcbnew.ToMM(bb.GetX()),1), round(pcbnew.ToMM(bb.GetY()),1), round(pcbnew.ToMM(bb.GetWidth()),1), round(pcbnew.ToMM(bb.GetHeight()),1))
