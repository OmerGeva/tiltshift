"""A slim store on the Fulton Mall: sign wall, white ledge and glass shopfront."""
from art import brick, glass, lit, metal, warm, washed

# The street front runs along +Y. Survey sides lean 6 degrees off square.
PLACE = dict(name="440 Fulton Street", at=[-73.9855735, 40.6904748], angle=-27.76,
             group="landmark", view=[0, 8, 8, 19.35, 45, 212], anchor=[-1.5, 13, 18],
             replace=[[0, 0, 4, 4]], detail=58)

REAR, FRONT = -14.95, 14.97
PLAN = [(-2.17, REAR), (5.48, REAR), (2.19, FRONT), (-5.47, FRONT)]
ROOF, TOP = 16.72, 17.37
LEDGE, SIGN = 7.15, 8.05

WHITE = washed("f1efe8")
TRIM = "d9dad5"
STUCCO = "b4bcc2"
FRAME = metal("4a5157")
PANE = glass("4d6673")
DARK = "39424a"
STEEL = metal("a9b3b8")


def side(y, t):
    """Point on the roof at depth y, t running from west wall 0 to east wall 1."""
    k = (y-REAR)/(FRONT-REAR)
    west, east = -2.17+(-5.47+2.17)*k, 5.48+(2.19-5.48)*k
    return west+(east-west)*t, y


def block(m, y0, y1, t0, t1, z, h, tint, cap=None):
    m.prism([side(y0, t0), side(y0, t1), side(y1, t1), side(y1, t0)], z, z+h, tint, cap)


def shopfront(m, w):
    n = w.length
    # Ground floor glazing, one recessed door bay, then a blank white sign band.
    w.panel(n/2, .1, n-.5, 3.3, DARK, .03)
    step = (n-.8)/4
    for i in range(4):
        s = .4+step*(i+.5)
        door = i == 2
        w.panel(s, .2 if door else .55, step-.16, 2.95 if door else 2.6,
                warm("e9d3b4") if i in (0, 2) else PANE, .07)
        if m.detail:
            w.box(s-step/2, .1, .09, .14, 3.3, FRAME, .1)
            if door:
                w.panel(s, .25, .06, 2.4, FRAME, .1)
                w.box(s, 2.6, step-.16, .06, .08, FRAME, .1)
            else:
                w.box(s, .1, step-.1, .2, .42, "6b7074", .09)
    w.box(n/2, 3.42, n-.06, .34, .88, WHITE, .16)
    # Second floor: three wide panes in the shadow of the ledge.
    w.panel(n/2, 4.42, n-.5, 2.62, DARK, .03)
    step = (n-.8)/3
    for i in range(3):
        s = .4+step*(i+.5)
        w.panel(s, 4.55, step-.18, 2.3, warm("d9c7a6") if i == 1 else PANE, .07)
        if m.detail:
            w.box(s, 6.02, step-.18, .06, .07, FRAME, .1)
            w.panel(s, 4.55, .06, 1.47, FRAME, .1)
    for s in (.13, n-.13):
        w.box(s, 0, .26, .3, LEDGE, WHITE, .1)


def signwall(m, w):
    n = w.length
    # Projecting white ledge with a dark soffit.
    w.box(n/2, LEDGE, n-.04, 1.0, .72, WHITE, .5, TRIM)
    w.box(n/2, LEDGE-.07, n-.3, .86, .07, DARK, .47)
    # Blank printed panel. Vertical vinyl joins only, no advertising artwork.
    w.box(n/2, SIGN-.06, n-.02, .26, TOP-SIGN+.28, WHITE, .13)
    lo, hi, inner = SIGN+.16, TOP-.02, n-.42
    tones = ["6b9cbf", "74a4c5", "6fa0c2", "7aa9c8"]
    strip = inner/8
    for i in range(8):
        w.panel(.21+strip*(i+.5), lo, strip, hi-lo, washed(tones[i % 4]), .29)
    # Gooseneck lamps lean out above the sign.
    for i in range(4):
        s = n*(i+.5)/4
        w.box(s, TOP+.42, .62, .3, .13, FRAME, 1.18)
        if m.detail:
            m.beam(w.pt(s, TOP+.16, .1), w.pt(s, TOP+.5, 1.1), .035, FRAME, 4)
            w.panel(s, TOP+.4, .5, .05, lit("fff0cf"), 1.0)


def rooftop(m):
    # Low bulkhead across the middle, carrying two pieces of plant.
    block(m, .9, 5.1, .12, .9, ROOF, 1.75, "b7a9a0", "cbc5bb")
    tower = [(.43, 2.11), (2.69, 2.33), (2.52, 4.04), (.26, 3.83)]
    m.prism(tower, ROOF+1.95, ROOF+3.75, STEEL, "87939a")
    block(m, 2.1, 3.9, .19, .47, ROOF+1.95, 1.25, STEEL, "a1abb0")
    if m.detail:
        m.column(1.475, 3.08, ROOF+3.75, .62, .22, "6d7a82", 12, cap="414c54")
        for t in (.2, .45, .6, .84):
            block(m, 2.2, 3.8, t, t+.03, ROOF+1.75, .2, FRAME)
        for z in (.35, .7, 1.05):
            block(m, 2.06, 3.94, .185, .475, ROOF+1.95+z, .06, "7e8a91")
        x, y = side(.87, .7)
        m.box(x, y, ROOF+.05, .9, .06, 1.6, "6c6a66")
        # Rear roof: hatch, duct run and vents.
        block(m, -6.4, -4.9, .55, .78, ROOF, .7, STEEL, "c3cacb")
        block(m, -4.9, .9, .62, .7, ROOF+.18, .42, STEEL)
        for y, t in [(-9, .3), (-11.6, .7), (9.2, .28)]:
            m.column(*side(y, t), ROOF, .16, .75, STEEL, 8, cap="5c666b")
        block(m, 8.4, 9.6, .62, .8, ROOF, .5, "c8cbc8", "a8b6bb")


def build(m):
    # Party walls, roof deck and a parapet with real thickness.
    m.prism(PLAN, 0, TOP, STUCCO, cap=False)
    inner = [side(REAR+.3, .04), side(REAR+.3, .96), side(FRONT-.3, .96), side(FRONT-.3, .04)]
    m.cap(inner, ROOF, "cfcbc1")
    for i in range(4):
        j = (i+1) % 4
        a, b, c, d = PLAN[i], PLAN[j], inner[j], inner[i]
        m.quad((*a, TOP), (*b, TOP), (*c, TOP), (*d, TOP), TRIM)
        m.quad((*c, ROOF), (*d, ROOF), (*d, TOP), (*c, TOP), "a9aba8")

    rear, east, front, _ = m.walls(PLAN)
    shopfront(m, front)
    signwall(m, front)
    rooftop(m)

    # Plain brick back with paired openings on the upper floors.
    rear.panel(rear.length/2, 0, rear.length, TOP-.4, brick("9c6f5b"), .03)
    for k, z in enumerate((4.9, 9.0, 13.0)):
        for i in range(3):
            s = rear.length*(i+.5)/3
            rear.panel(s, z, 1.15, 1.9, warm("e0c391") if (k, i) == (1, 2) else PANE, .06)
            if m.detail:
                rear.box(s, z-.16, 1.4, .16, .16, TRIM, .08)
                rear.panel(s, z+.93, 1.15, .07, FRAME, .09)

    # The east wall stands clear above the two-storey shop next door.
    if m.detail:
        east.panel(east.length*.5, 13.55, east.length-.2, .1, "a3aab0", .025)
        for s in (east.length-2.2, east.length-9.4):
            east.box(s, 10.2, .11, .11, TOP-10.2, "7d8589", .07)
        rail = [side(y, .98) for y in (-13.8, -7.6, -1.4, 4.8, 11.0)]
        for p in rail:
            m.beam((*p, TOP), (*p, TOP+.62), .03, FRAME, 4)
        m.beam((*rail[0], TOP+.62), (*rail[-1], TOP+.62), .03, FRAME, 4)
