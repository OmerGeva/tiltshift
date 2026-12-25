"""4 West 21st Street: a precast loft grid with a second grid of sliding glass bays.

Local +X runs east along 21st Street and +Y faces the street.
"""
from art import glass, leaf, lit, metal, warm, window

PLACE = dict(name="4 West 21st Street", at=[-73.991422, 40.74041], angle=-28.97,
             group="building", view=[0, 8, 33, 18.7, 52, 244], detail=80,
             anchor=[0, 0, 62], replace=[[0, 0, 12, 12]])

HALF, FRONT, REAR = 15.54, 14.0, -6.6
STONE, SHADE, JOINT = "d8cbb7", "c6b8a3", "8d8375"
STEEL, FRAME, GREY = "a4a9a8", "67666a", "7d8183"
PALE, DARK = "cfcfc8", "4c4f52"
PANE, BACK = glass("93a9a8"), glass("71878a")
END = .6
PITCH = (2*HALF-2*END)/7
BASE, FLOOR = 9.2, 3.12
IN, OUT = -.75, -.1
# East to west, from the third floor up. F is flush, R recessed, H half and half.
GRID = ["RFFRRFFRRFF", "HRRHHRRHHRR", "FRRFFRRFFRR", "RHHRRHHRRHH",
        "RFFRRFFRRFF", "HRRHHRRHHRR", "FRRFFRRFFRR"]


def occupied(floor, bay, side=0):
    return (floor*31 + bay*17 + floor*bay*5 + floor*floor*3 + side*11) % 23 < 5


def room(floor, bay):
    return (warm if (floor+bay) % 3 else window)(("a89372", "9d8f79", "b39a74")[(floor*2+bay) % 3])


def face(w, a, b, lo, hi, paint, out):
    w.panel((a+b)/2, lo, b-a, hi-lo, paint, out)


def ledge(w, a, b, z, paint, up):
    p = [w.pt(a, z, OUT), w.pt(b, z, OUT), w.pt(b, z, IN), w.pt(a, z, IN)]
    w.model.quad(*(p if up else p[::-1]), paint)


def flank(w, s, lo, hi, paint):
    """The exposed east cheek of a half-width projecting bay."""
    w.model.quad(w.pt(s, lo, IN), w.pt(s, lo, OUT), w.pt(s, hi, OUT), w.pt(s, hi, IN), paint)


def sash(w, a, b, lo, hi, out, bars):
    for t in bars:
        w.panel(a+(b-a)*t, lo, .1, hi-lo, FRAME, out)
    w.panel((a+b)/2, lo+.62, b-a, .09, FRAME, out)
    for z in (lo, hi-.09):
        w.panel((a+b)/2, z, b-a, .09, FRAME, out)


def street(m, w):
    for bay, pattern in enumerate(GRID):
        a = END+bay*PITCH+(.55 if bay in (0, 2, 5) else .47)
        b = END+(bay+1)*PITCH-(.55 if bay in (1, 4, 6) else .47)
        c = (a+b)/2
        face(w, a, b, BASE, 42.9, PANE, IN+.02)
        for k, kind in enumerate(pattern):
            z = BASE+k*FLOOR
            lo, hi = z+(.02 if k == 0 else .35), min(z+2.72, 42.9)
            left = {"F": a, "H": c, "R": b}[kind]
            if left < b:
                face(w, left, b, lo, hi, PANE, OUT)
                if kind == "H":
                    flank(w, c, lo, hi, BACK)
            if occupied(k, bay):
                # One room, never the full bay.
                s0, s1 = (c+.08, b-.12) if (k+bay) % 2 or kind == "H" else (a+.12, c-.08)
                face(w, s0, s1, lo+.12, hi-.12, room(k, bay), (IN+.05 if kind == "R" else OUT+.03))
            if m.detail:
                if kind == "H":
                    sash(w, a, c, lo, hi, IN+.08, (.02, .5))
                    sash(w, c, b, lo, hi, OUT+.06, (.03, .5, .97))
                else:
                    sash(w, a, b, lo, hi, (OUT if kind == "F" else IN)+.07, (.02, .26, .74, .98))
            if k == 0 or k == 8:
                continue
            lo, hi = z-.42, z+.36
            if k in (2, 4, 6):
                # The primary, stone grid closes every second floor.
                w.box(c, lo, b-a, .68, hi-lo, STONE, -.41)
                if m.detail:
                    face(w, a, b, hi-.13, hi, SHADE, -.04)
                continue
            pair = pattern[k-1]+kind
            left = a if "F" in pair else c if "H" in pair else b
            if left > a:
                face(w, a, left, lo, hi, GREY, IN+.1)
            if left < b:
                face(w, left, b, lo, hi, STEEL, OUT+.04)
                ledge(w, left, b, lo, GREY, False)
                ledge(w, left, b, hi, STEEL, True)
                if left > a:
                    flank(w, c, lo, hi, STEEL)
    for i in range(8):
        s, wide = END+i*PITCH, i in (0, 2, 5, 7)
        width = 1.2 if i in (0, 7) else 1.1 if wide else .94
        low = 0 if wide else 7.7
        w.box(s, low, width, .75, 42.95-low, STONE, -.375, top=False)
        if not wide:
            w.box(s, 0, .85, .45, 7.7, GREY, -.525, top=False)
        if m.detail:
            for k in (2, 4, 6):
                w.panel(s, BASE+k*FLOOR+.36, width, .08, JOINT, .07)
            for side in (-1, 1):
                w.panel(s+side*(width/2-.17), BASE, .1, 33.6, SHADE, .045)
            if wide:
                w.box(s, 0, width+.04, .8, .75, "77797a", -.36)
    n = 2*HALF
    w.box(HALF, 7.7, n, 1.0, 1.15, STONE, -.35)
    w.box(HALF, 8.85, n, 1.2, .35, SHADE, -.25)
    w.box(HALF, 33.72, n, 1.0, .5, STONE, -.3)
    w.box(HALF, 34.22, n, 1.15, .27, SHADE, -.225)
    w.box(HALF, 42.9, n, 1.15, .85, STONE, -.3)
    w.box(HALF, 43.75, n, 1.3, .55, SHADE, -.2)


def ground(m, w):
    # Retail to the east, lobby in the middle, vehicle door to the west.
    for bay in range(7):
        a, b = END+bay*PITCH+.5, END+(bay+1)*PITCH-.5
        c = (a+b)/2
        face(w, a, b, 4.95, 7.65, BACK, IN+.03)
        if bay in (1, 4):
            face(w, c+.05, b-.15, 5.1, 7.4, room(1, bay), IN+.06)
        w.box(c, 4.15, b-a, .3, .8, STEEL, IN+.15)
        if bay == 5:
            face(w, a, b, 0, 3.1, metal("5a5d5f"), IN+.03)
        else:
            face(w, a, b, .5 if bay != 3 else 0, 3.1, glass("5b6d70"), IN+.03)
        if bay in (0, 1, 3, 4):
            inset = .95 if bay == 3 else .35
            face(w, a+inset, b-inset, .55, 2.85, lit("c98f52") if bay == 3 else warm("a98a62"), IN+.06)
        if m.detail:
            sash(w, a, b, 4.95, 7.65, IN+.09, (.02, .26, .74, .98))
            if bay == 5:
                for i in range(6):
                    face(w, a, b, .45+i*.45, .5+i*.45, DARK, IN+.06)
            else:
                for t in (.02, .28, .5, .72, .98):
                    w.panel(a+(b-a)*t, 0, .09, 3.1, FRAME, IN+.1)
                face(w, a, b, 2.45, 2.54, FRAME, IN+.1)
                if bay != 3:
                    face(w, a, b, 0, .5, GREY, IN+.08)
    for a, b in ((0, 2), (2, 5), (5, 7)):
        lo, hi = END+a*PITCH+.55, END+b*PITCH-.55
        w.box((lo+hi)/2, 3.1, hi-lo, .7, 1.05, STEEL, -.38)
    door = END+3.5*PITCH
    if m.detail:
        m.column(*w.xy(door, -.35), 0, .85, 2.5, glass("8f8a78"), 12, cap=STEEL)
        for s in (END+2*PITCH, END+5*PITCH):
            m.light(*w.xy(s, .6), 2.6, 3.2, "ffc98a")
    m.light(*w.xy(door, 1.3), 2.6, 5, "ffc07a")


def punched(m, w, z, floors, height, side):
    """Plain rear windows. The rear bay count is an estimate."""
    for f in range(floors):
        for bay in range(7):
            s = w.length*(bay+.5)/7
            on = occupied(f+side*3, bay, side)
            w.panel(s, z+f*height+.55, 2.5, height-1.05, BACK, .03)
            if on:
                w.panel(s+(.6 if bay % 2 else -.6), z+f*height+.7, 1.1, height-1.35, room(f, bay), .06)
            if m.detail:
                w.panel(s, z+f*height+.55, .09, height-1.05, FRAME, .09)
                w.panel(s, z+f*height+.43, 2.7, .12, SHADE, .07)


def parapet(m, x0, y0, x1, y1, z, h, paint, sides="NSEW", t=.28):
    cx, cy, dx, dy = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    for side in sides:
        if side in "NS":
            m.box(cx, y1-t/2 if side == "N" else y0+t/2, z, dx, t, h, paint, bottom=False)
        else:
            m.box(x1-t/2 if side == "E" else x0+t/2, cy, z, t, dy-2*t, h, paint, bottom=False)


def slab(m, x0, y0, x1, y1, z, top, paint, cap):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, paint, cap)


def penthouse(m):
    roof, deck = "b9ad98", "9d9486"
    # Fourteenth to sixteenth floors, then the shallower seventeenth.
    slab(m, -HALF, -3.2, HALF, 8.6, 43.5, 52.9, PALE, deck)
    slab(m, -HALF, -3.2, HALF, 6.2, 52.9, 56.6, PALE, roof)
    slab(m, -6.5, 6.2, 7, 8.1, 52.9, 56.6, PALE, roof)
    front = m.wall((HALF, 8.6), (-HALF, 8.6))
    for f in range(3):
        z = 43.5+f*3.13
        for bay in range(7):
            s = END+(bay+.5)*PITCH
            w = 3.55
            front.panel(s, z+.35, w, 2.3, PANE, .03)
            if occupied(f+12, bay):
                front.panel(s+(.8 if bay % 2 else -.8), z+.5, 1.5, 2, room(f, bay), .06)
            if m.detail:
                for d in (-1.75, -.6, .6, 1.75):
                    front.panel(s+d, z+.35, .09, 2.3, FRAME, .09)
        if m.detail:
            front.box(HALF, z+2.85, 2*HALF, .16, .2, STEEL, .08)
    for a, b, y, n in ((HALF, 7, 6.2, 2), (7, -6.5, 8.1, 4), (-6.5, -HALF, 6.2, 2)):
        w = m.wall((a, y), (b, y))
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, 53.25, w.length/n-.5, 2.6, PANE, .03)
            if (i+n) % 3 == 0:
                w.panel(s-.5, 53.4, 1.2, 2.3, room(i, n), .06)
            if m.detail:
                w.panel(s, 53.25, .09, 2.6, FRAME, .08)
    punched(m, m.wall((-HALF, -3.2), (HALF, -3.2)), 43.5, 4, 3.275, 2)
    # Terrace edges and the high south parapet seen in the survey returns.
    parapet(m, -HALF, 6.2, HALF, 8.6, 52.9, .35, STEEL, "EW")
    m.box(-11, 8.45, 52.9, 9, .28, .45, STEEL, bottom=False)
    m.box(11.25, 8.45, 52.9, 8.5, .28, .45, STEEL, bottom=False)
    m.box(0, -2.85, 56.6, 2*HALF, .7, 1.2, STONE, bottom=False)
    parapet(m, -HALF, -2.5, HALF, 6.2, 56.6, .3, STEEL, "EW")
    for x in (-11, 11.25):
        m.box(x, 6.06, 56.6, 8.6, .28, .3, STEEL, bottom=False)


def equipment(m):
    z, white = 56.6, "dfe0da"
    m.box(.4, 3.7, z, 9, 5.9, 4.3, "aeb3b0", top="b8beb9", bottom=False)
    # Louvred lean-to on the street side of the machine room.
    m.prism([(-4.1, 6.65), (4.9, 6.65), (4.9, 7.5), (-4.1, 7.5)], z, 58.8, GREY,
            roof=[(-4.1, 6.65), (4.9, 6.65), (4.9, 7.0), (-4.1, 7.0)])
    m.box(1.4, 3.3, 60.9, 1.9, 1.7, .9, "c8c5bb", bottom=False)
    m.box(-2.2, -1, z, 3.5, 2.9, 1.8, "aaa395", bottom=False)
    # Induced-draft cooling tower.
    m.box(3.5, -.95, z, 3.1, 3, 3.7, metal("a5abad"), bottom=False)
    m.column(3.5, -.95, 60.3, 1.4, .8, metal("bfc4c5"), 16 if m.detail else 10, cap="34383b")
    m.box(-6.1, 3.5, z, 2.2, 3.6, 1.1, "c9c2b4", top="55534f", bottom=False)
    ducts = [[(-8.0, 4.1), (-10.4, 4.1), (-10.7, 2.6), (-9.8, 1.2), (-8, 1.1)],
             [(7.1, 5.3), (9.3, 5.3), (9.9, 4.3)],
             [(9.8, 3), (11.8, 3), (12.6, 1.9)],
             [(7.3, .2), (7.4, 1.5), (9.8, 1.6)],
             [(9.3, 0), (11.5, 0), (11.8, .9)]]
    for path in ducts:
        if m.detail:
            m.rail([(x, y, z+.72) for x, y in path], .3, white, 6)
            for x, y in (path[0], path[-1]):
                m.column(x, y, z, .34, 1.1, white, 8)
        else:
            for a, b in zip(path, path[1:]):
                m.beam((*a, z+.72), (*b, z+.72), .3, white, 4)
    m.box(-8.8, 2.6, z, 1.5, 1.6, .85, GREY, bottom=False)
    m.box(8.2, 3.4, z, 1.7, 1.7, .95, GREY, bottom=False)
    m.box(10.6, 1.5, z, 1.6, 1.2, .9, GREY, bottom=False)
    if m.detail:
        m.box(3.5, -.95, 61.105, 2.3, .16, .06, "a7adae", bottom=False)
        m.box(3.5, -.95, 61.105, .16, 2.3, .06, "a7adae", bottom=False)
        for x in (-3.2, -1.2):
            m.column(x, -1, 58.4, .5, .12, DARK, 10)
        for x in (-3, 4):
            m.column(x, 5.2, 60.9, .14, .45, white, 6)


def terraces(m):
    # Street terrace behind the cornice, planted south terrace, garden above the garage.
    parapet(m, -HALF, REAR, HALF, -3.2, 43.5, .9, STONE, "SEW")
    m.box(0, -4.9, 43.5, .3, 2.8, 1.5, STONE, bottom=False)
    m.box(-6.2, -5.85, 43.5, 10.5, .8, 1.5, leaf("667b4a"), bottom=False)
    m.box(9, -5.95, 43.5, 6, .6, .95, leaf("788557"), bottom=False)
    for x in (-4.2, 4.6):
        m.box(x, 10.8, 43.5, .25, 4.2, 1.6, PALE, bottom=False)
    parapet(m, -HALF, -FRONT, HALF, REAR, 4.6, 1.1, SHADE, "SEW")
    for x, y, w, d in ((-10.8, -11.2, 4.5, 2.4), (0, -12.7, 8, 1.1), (9.7, -11.2, 4.6, 2.4)):
        m.box(x, y, 4.6, w, d, .9, "8a7f70", top=leaf("6e8350"), bottom=False)
    for x, y, h in ((-11.4, -11.2, 2.6), (9, -11.4, 3), (11, -10.9, 2.5)):
        m.tree(x, y, 5.4, h)
    if m.detail:
        for x in (-12, -9, 9.5, 12):
            m.box(x, 10.2, 43.5, 1.5, .75, .7, "8b765d", bottom=False)
        m.column(3.2, -4.9, 43.5, .06, 2.2, DARK, 5)
        m.column(3.2, -4.9, 45.7, 1.1, .4, "e3d79b", 10, upper=.05)


def build(m):
    slab(m, -HALF, REAR, HALF, FRONT+IN, 0, 43.5, STONE, "9d9486")
    slab(m, -HALF, -FRONT, HALF, REAR, 0, 4.6, SHADE, "a39a89")
    w = m.wall((HALF, FRONT), (-HALF, FRONT))
    ground(m, w)
    street(m, w)
    punched(m, m.wall((-HALF, REAR), (HALF, REAR)), 6.1, 12, 3.12, 1)
    penthouse(m)
    equipment(m)
    terraces(m)
