"""226-230 Powell Street. Local metres: +X runs back from Powell, +Y uphill."""
from art import ashlar, brick, glass, metal, window

# Meet the department store at its west wall. The city record also
# covers a small piece of the other building's roof.
NW, SW, SE, NE = (-13.18, 5.31), (-13, -5.35), (12.87, -5.35), (12.90, 5.47)
RING = [SW, SE, NE, NW]
PLACE = dict(name="226 Powell Street", at=[-122.40788007, 37.78688634], angle=9.1147,
             group="building", order=98, detail=52,
             view=[-8, 0, 6.5, 20.45, 47, 36],
             replace=[RING])

DEEP = -1.6                       # Powell climbs along the front
ROOF_W, ROOF_E = 12.0, 11.4       # drains to the back
SIDE, FRONT = 12.7, 13.3          # parapet tops
BAYS = (2.02, 5.33, 8.64)         # centres, from the uphill corner
WIDE = 2.72
LIT = {(0, 1): (1,), (1, 2): (0,)}  # storey, bay: glowing panes


def build(m):
    white = brick("e4e0d6")
    stone = ashlar("d9d5ca")
    trim = "eeebe2"
    shade = "c9c5ba"
    pane = glass("3a4a55")
    frame = metal("4b4f50")
    iron = metal("5b5f60")
    roof = "e9e8e3"

    # Shell. The front has its own wall so the parapet can step up.
    m.sides(RING, DEEP, RING, SIDE, white)
    t = .32
    inner = [(SW[0]+.5, SW[1]+t), (SE[0]-t, SE[1]+t), (NE[0]-t, NE[1]-t), (NW[0]+.5, NW[1]-t)]
    level = [ROOF_W, ROOF_E, ROOF_E, ROOF_W]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*RING[i], SIDE), (*RING[j], SIDE), (*inner[j], SIDE), (*inner[i], SIDE), trim)
        m.quad((*inner[j], level[j]), (*inner[i], level[i]), (*inner[i], SIDE), (*inner[j], SIDE), roof)
    m.quad(*[(*p, z) for p, z in zip(inner, level)], roof)

    f = m.wall(NW, SW)
    n = f.length
    mid = n/2
    # Raised front parapet, then the deep bracketed cornice under it.
    f.box(mid, SIDE-.5, n, .5, FRONT-SIDE+.5, trim, -.25)
    f.box(mid, 11.72, n+.1, 1.05, .42, trim, .52)
    f.box(mid, 11.46, n, .62, .26, shade, .31)
    f.box(mid, 10.72, n, .16, .22, trim, .08)

    # Storeys two and three: broad openings between plain piers.
    for floor, (z, h) in enumerate(((5.45, 2.4), (8.55, 1.98))):
        for bay, s in enumerate(BAYS):
            f.panel(s, z, WIDE, h, pane, .03)
            for k in LIT.get((floor, bay), ()):
                f.panel(s+(k-.5)*WIDE/2, z+.08, WIDE/2-.16, h*.68-.1, window("59646a"), .05)
        f.box(mid, z-.24, n, .24, .22, trim, .12)

    # Street floor in renewed stone, with a separate door to the upper floors.
    f.panel(mid, DEEP, n, 4.62-DEEP, stone, .05)
    f.box(mid, 4.62, n, .36, .3, trim, .18)
    f.panel(1.25, -.2, 1.35, 3.3, pane, .09)
    f.panel(6.35, .35, 7.5, 3.45, pane, .09)
    for s in (3.85, 8.85):
        f.panel(s, .62, 1.75, 2.25, window("646a68"), .11)

    # Roof hatch and small vents found in the laser returns.
    m.box(-4.9, .1, 11.75, 1.7, 1.5, 1.4, shade, top=trim, bottom=False)

    if not m.detail:
        return

    # Cornice blocks, frieze joints and parapet caps.
    for i in range(16):
        f.box(.38+i*(n-.76)/15, 11.43, .24, .82, .28, trim, .43)
    f.box(mid, FRONT, n+.06, .62, .1, trim, -.25)
    for s in (.32, n-.32):
        f.box(s, SIDE, .62, .62, FRONT-SIDE+.26, trim, -.22)
    for s in BAYS:
        f.panel(s, 12.45, WIDE, .5, shade, .025)

    for z, h in ((5.45, 2.4), (8.55, 1.98)):
        for s in BAYS:
            # Transom rail, meeting stile and a projecting surround.
            f.box(s, z+h*.68, WIDE, .12, .1, frame, .08)
            f.box(s, z, .12, .12, h, frame, .08)
            for e in (-1, 1):
                f.box(s+e*WIDE/4, z, .055, .1, h, frame, .07)
                f.box(s+e*(WIDE/2+.06), z, .14, .2, h, trim, .1)
            f.box(s, z+h, WIDE+.4, .26, .17, trim, .13)

    # Storefront mullions, base and door.
    f.box(6.35, -.25, 7.5, .16, .58, "77736b", .12)
    f.box(6.35, 3, 7.5, .14, .12, frame, .15)
    for i in range(7):
        f.box(2.6+i*1.25, .35, .09, .14, 3.45, frame, .15)
    f.box(1.25, 2.35, 1.35, .12, .1, frame, .14)
    f.box(1.25, -.2, .07, .12, 2.55, frame, .14)
    for s in (.3, 2.2, n-.28):
        f.box(s, DEEP, .42, .2, 4.62-DEEP, stone, .12)

    # Fire escape over the middle and downhill bays.
    a, b = 4.55, 8.6
    for z in (5.12, 8.22):
        f.box((a+b)/2, z, b-a, .82, .07, iron, .62)
        for y in (.5, .95):
            m.beam(f.pt(a, z+y, 1.02), f.pt(b, z+y, 1.02), .025, iron, 4)
            for s in (a, b):
                m.beam(f.pt(s, z+y, .24), f.pt(s, z+y, 1.02), .025, iron, 4)
        for i in range(8):
            s = a+i*(b-a)/7
            m.beam(f.pt(s, z, 1.02), f.pt(s, z+.95, 1.02), .02, iron, 4)
    for e in (-.22, .22):
        m.beam(f.pt(8.1+e, 5.2, .75), f.pt(6.7+e, 8.22, .75), .03, iron, 4)
        m.beam(f.pt(5.7+e, 8.25, 1.12), f.pt(5.7+e, 13.9, 1.12), .03, iron, 4)
    for i in range(1, 11):
        z = 8.3+i*.5
        m.beam(f.pt(5.48, z, 1.12), f.pt(5.92, z, 1.12), .018, iron, 4)

    for x, y, h in ((1.6, 2.4, .5), (2.7, .3, .45), (5.4, .9, .5), (6.1, 2.5, .6)):
        m.column(x, y, 11.45, .16, h+.15, metal("a7a9a7"), 8)
