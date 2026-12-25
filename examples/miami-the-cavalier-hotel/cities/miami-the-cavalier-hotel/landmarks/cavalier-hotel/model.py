"""Cavalier Hotel, 1320 Ocean Drive, Miami Beach. Ocean Drive lies toward -Y."""
from math import cos, pi, sin
from art import brass, glass, metal, warm, window

FRONT, SIDE, BACK = -19.35, -19.15, 19.4
# Slightly wider front rooms, then the long bedroom wing.
OUTLINE = [(-6.35, SIDE), (6.5, SIDE), (6.5, -4.7), (6.15, -4.7),
           (6.15, BACK), (-6.45, BACK), (-6.45, -4.7), (-6.35, -4.7)]
PLACE = dict(name="Cavalier South Beach Hotel", at=[-80.1301915, 25.7843692],
             group="attraction", angle=81.8, view=[0, -11, 5.6, 20.3, 62, -66],
             replace=[OUTLINE],
             lot=dict(ground=[-7.1, -21.9, 7.1, 20.1], surface="plaza"))

ROOF, PARAPET, CROWN = 11.95, 12.49, 13.1
STUCCO = "f7f3ea"
REVEAL = "d9d6d0"
LILAC = "dcdfe7"
AQUA = "cfe1dc"
FLUTE = "bfd3d8"
GOLD = "dda95a"
RUST = "a6483a"
TEAL = "4fa49a"
ROSE = "e2b9a8"
TRIM = "f7f5ef"
MEMBRANE = "dcdcd7"
EQUIPMENT = metal("a9adad")
NAVY = "29324f"
IRON = metal("292a2c")
PANE = glass("40515c")
LAMP = warm("c39a63")
ROOM = window("9c8a6c")


def sash(m, wall, s, z, w, h, light=None, out=.05, muntins=True):
    """A white frame, two sashes and vertical glazing bars."""
    if m.detail:
        wall.panel(s, z-.06, w+.13, h+.12, TRIM, out)
    if m.detail or light:
        wall.panel(s, z, w, h, light or PANE, out+.025)
    if m.detail:
        wall.panel(s, z+h*.49, w, .065, TRIM, out+.05)
        if muntins:
            for t in (-1/6, 1/6):
                wall.panel(s+t*w, z, .04, h, TRIM, out+.05)


def shell(m):
    m.prism(OUTLINE, -.3, PARAPET, STUCCO, cap=False)
    inner = [(-6.1, -18.9), (6.25, -18.9), (6.25, -4.95), (5.9, -4.95),
             (5.9, 19.15), (-6.2, 19.15), (-6.2, -4.95), (-6.1, -4.95)]
    m.cap(inner, ROOF, MEMBRANE)
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, REVEAL)
    m.cap(OUTLINE, PARAPET, TRIM, holes=[inner[::-1]])


def fan(m, wall, s, z, r, tint, out, n=6):
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), tint)


def ornament(m, wall, s, z, h, field, line, tall):
    """An original geometric relief, simplified from the painted panels."""
    wall.panel(s, z, .86, h, field, .02)
    if not m.detail:
        # Keep the same colour balance once the pattern is under a pixel.
        for t in (-.25, .25):
            wall.panel(s+t, z+.12, .2, h-.24, line, .045)
        return
    wall.panel(s, z, .13, h, FLUTE if tall else ROSE, .05)
    for side in (-1, 1):
        wall.panel(s+side*.385, z, .06, h, line, .05)
        if tall:
            for i in range(3):
                q = z+.2+i*(h-.4)/3
                dz = (h-.4)/3
                x0, x1 = s+side*.14, s+side*.31
                for lo, a, b in ((q, x0, x1), (q+dz/2, x1, x0)):
                    pts = [wall.pt(a-.045, lo, .055), wall.pt(a+.045, lo, .055),
                           wall.pt(b+.045, lo+dz/2, .055), wall.pt(b-.045, lo+dz/2, .055)]
                    m.quad(*pts, line)
        else:
            for t, top in ((.15, .55), (.225, .68), (.3, .8)):
                wall.panel(s+side*t, z+.27, .042, h*top-.27, line, .05)
            x, y = s+side*.22, z+h-.27
            m.quad(wall.pt(x, y-.16, .06), wall.pt(x+.16, y, .06),
                   wall.pt(x, y+.16, .06), wall.pt(x-.16, y, .06), line)
            m.quad(wall.pt(x, y-.06, .08), wall.pt(x+.06, y, .08),
                   wall.pt(x, y+.06, .08), wall.pt(x-.06, y, .08), LILAC)
    if not tall:
        fan(m, wall, s, z+.02, .27, RUST, .07)
        fan(m, wall, s, z+.02, .2, ROSE, .09)


def center(m):
    """The projecting middle bay. Openings sit behind real piers and a header."""
    # Return walls hold up the crown, matching the laser return depth.
    for side in (-1, 1):
        m.box(side*2.62, -19.16, -.3, 1.44, .38, 10.82, STUCCO, top=False)
        m.box(side*3.17, -18.21, ROOF, .34, 1.52, CROWN-ROOF, STUCCO, bottom=False)
        m.box(side*3.38, -19.21, .4, .08, .28, CROWN-.55, GOLD)
    m.box(0, -19.16, 10.52, 6.68, .38, CROWN-10.52, STUCCO)
    back = m.wall((-1.9, -19.18), (1.9, -19.18))
    face = m.wall((-3.35, FRONT), (3.35, FRONT))
    mid = back.length/2
    back.panel(mid, .4, 3.8, 10.12, REVEAL, 0)
    for i, x in enumerate((-1.3, 0, 1.3)):
        for f, z in enumerate((5.68, 8.86)):
            light = {(0, 1): LAMP, (2, 0): ROOM}.get((i, f))
            back.panel(mid+x, z, .84, 1.62, PANE, .015) if not m.detail and not light else None
            sash(m, back, mid+x, z, .84, 1.62, light, .02)
            back.box(mid+x, z-.12, .9, .14, .1, TRIM, .06)
        ornament(m, back, mid+x, 3.55, 2.0, RUST, GOLD, True)
        ornament(m, back, mid+x, 7.4, 1.33, RUST, TEAL, False)
    for x in (-.65, .65):
        m.box(x, -19.245, 3.4, .44, .19, 7.12, FLUTE)
        if m.detail:
            for i in range(5):
                face.panel(3.35+x-.17+i*.085, 3.42, .032, 7.08, "e4ecec", .005)
    # Blank name panel, recessed colour with a thin surround.
    if m.detail:
        face.panel(3.35, 11.38, 4.02, .74, REVEAL, .015)
    face.panel(3.35, 11.43, 3.9, .64, LILAC, .03)
    # Doors, sidelights and transom.
    back.panel(mid, .4, 3.8, 3.0, PANE, .03)
    for x, w in ((-.46, .72), (.46, .72)):
        back.panel(mid+x, .5, w, 2.05, warm("80705a"), .06)
    if m.detail:
        for x in (-1.86, -.92, 0, .92, 1.86):
            back.box(mid+x, .4, .09 if x else .16, .08, 2.95, TRIM, .08)
        for z in (.4, 2.58):
            back.box(mid, z, 3.7, .08, .1, TRIM, .08)
        for x in (-.12, .12):
            back.box(mid+x, 1.2, .035, .05, .7, brass("b98c49"), .15)
    for side in (-1, 1):
        if m.detail:
            face.box(3.35+side*2.62, 2.05, .24, .16, .46, IRON, .08)
            face.panel(3.35+side*2.62, 2.12, .15, .32, warm("d8ab6b"), .17)
        m.light(side*2.62, FRONT-.5, 2.2, 3.4, "ffc37d")


def flank(m, side):
    """A side bay with a painted centre panel and stepped window jambs."""
    a, b = (-6.35, -3.42) if side < 0 else (3.42, 6.5)
    wall = m.wall((a, SIDE), (b, SIDE))
    s = 4.72-3.42 if side > 0 else 6.35-4.72
    wall.panel(wall.length/2, .4, wall.length, 11.55, LILAC, .012)
    wall.panel(s, 3.45, 1.84, 7.05, AQUA, .03)
    for z, h in ((3.45, 2.1), (7.45, 1.28), (10.62, 1.4)):
        wall.panel(s, z, .34, h, RUST, .05)
        wall.panel(s, z, .23, h, TEAL, .065)
        if m.detail:
            for i in range(round(h/.24)):
                q = z+.03+i*.24
                m.tri(wall.pt(s-.1, q+.17, .08), wall.pt(s, q, .08), wall.pt(s, q+.1, .08), FLUTE)
                m.tri(wall.pt(s+.1, q+.17, .08), wall.pt(s, q+.1, .08), wall.pt(s, q, .08), FLUTE)
    for f, z in enumerate((5.68, 8.86)):
        for t in (-1, 1):
            wall.box(s+t*.75, z-.1, .32, .16, 1.84, STUCCO, .06)
            if m.detail:
                wall.box(s+t*.67, z-.08, .15, .1, 1.78, TRIM, .17)
        wall.box(s, z+1.68, 1.86, .22, .1, TRIM, .09)
        wall.box(s, z-.14, 1.24, .2, .1, TRIM, .08)
        light = ROOM if (side, f) == (1, 1) else None
        if not m.detail and not light:
            wall.panel(s, z, 1.12, 1.64, PANE, .04)
        sash(m, wall, s, z, 1.12, 1.64, light, .04)
    # Restaurant opening on the terrace.
    wall.panel(s, .55, 1.96, 2.8, REVEAL, .03)
    wall.panel(s, .62, 1.84, 2.7, PANE, .05)
    if m.detail:
        for t in (-.31, .31):
            wall.panel(s+t, .62, .05, 2.7, IRON, .07)
        wall.panel(s+(.31 if side > 0 else -.31)*2, .74, .48, 1.5, LAMP, .07)
    # Reeded gold coping.
    wall.box(wall.length/2, 12.2, wall.length, .1, .3, GOLD, .05)
    if m.detail:
        n = 17
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, 12.22, .05, .26, "f0d59f", .11)


def awnings(m):
    for x, w in ((-4.85, 2.75), (0, 4.4), (4.95, 2.75)):
        a, b = x-w/2, x+w/2
        hi, lo = (FRONT-.03, 3.42), (-20.72, 2.86)
        m.quad((a, lo[0], lo[1]), (b, lo[0], lo[1]), (b, *hi), (a, *hi), NAVY)
        m.quad((a, *hi), (b, *hi), (b, lo[0], lo[1]-.03), (a, lo[0], lo[1]-.03), "1f2740")
        m.quad((a, lo[0], 2.66), (b, lo[0], 2.66), (b, lo[0], 2.86), (a, lo[0], 2.86), NAVY)
        if m.detail:
            for c in (a, b):
                p, q, r = (c, *hi), (c, lo[0], 2.86), (c, hi[0], 2.86)
                m.tri(p, q, r, NAVY)
                m.tri(p, r, q, NAVY)
    m.box(.05, -20.78, 2.84, 12.6, .07, .07, TRIM)


def terrace(m):
    y0, y1 = -21.0, SIDE
    for a, b in ((-6.35, -1.25), (1.25, 6.5)):
        m.box((a+b)/2, (y0+y1)/2, 0, b-a, y1-y0, .4, "c9c0b0", bottom=False)
    m.box(0, (-20.42+y1)/2, 0, 2.5, y1+20.42, .4, "c9c0b0", bottom=False)
    m.box(0, -20.57, 0, 2.5, .3, .27, "d8d0c2", bottom=False)
    m.box(0, -20.87, 0, 2.5, .3, .13, "d8d0c2", bottom=False)
    for path in ([(-6.27, -19.3), (-6.27, -20.92), (-1.35, -20.92)],
                 [(1.35, -20.92), (6.42, -20.92), (6.42, -19.3)]):
        for p, q in zip(path, path[1:]):
            for z in ((.52, 1.35) if m.detail else (.9, 1.35)):
                m.wire((*p, z), (*q, z), .025, IRON)
            length = abs(q[0]-p[0])+abs(q[1]-p[1])
            n = round(length/(.22 if m.detail else 1.2))
            for i in range(n+1):
                x, y = (u+(v-u)*i/n for u, v in zip(p, q))
                m.wire((x, y, .4), (x, y, 1.35), .025 if i % 6 == 0 else .011, IRON)
    if m.detail:
        for x in (-5.2, -2.9, 2.9, 5.3):
            m.column(x, -20.15, .4, .035, .7, IRON, 5, cap=False)
            m.column(x, -20.15, 1.1, .36, .04, TRIM, 10)
            for t in (-.58, .58):
                m.box(x+t, -20.15, .82, .36, .38, .05, "8c6846")
                m.box(x+t*1.28, -20.15, .4, .05, .38, .92, "8c6846")


def side(m, wall, stations, seed):
    """Bedroom windows, mostly dark, with a few occupied rooms by floor."""
    for f, z in enumerate((2.05, 5.55, 8.86)):
        for i, (s, w) in enumerate(stations):
            h = 1.02 if w < .7 else 1.55
            q = z+1.55-h
            k = (i*7+f*5+seed) % 17
            light = LAMP if k == 0 else ROOM if k == 9 else None
            if not m.detail and not light:
                wall.panel(s, q, w, h, PANE, .04)
            sash(m, wall, s, q, w, h, light, .03, w > .9)
            if m.detail:
                wall.box(s, q-.13, w+.18, .14, .08, TRIM, .06)


def flanks(m):
    pair = [(1.7, .95), (4.0, .55), (6.0, .95), (7.9, .95), (10.2, .55), (12.2, .95),
            (14.1, .95), (16.4, .55), (18.4, .95), (20.3, .95), (22.6, .95)]
    side(m, m.wall((6.5, SIDE), (6.5, -4.7)), [(2.2, 1.0), (8.6, 1.0), (10.9, 1.0)], 2)
    side(m, m.wall((6.15, -4.7), (6.15, BACK)), pair, 4)
    side(m, m.wall((-6.35, -4.7), (-6.35, SIDE)), [(3.55, 1.0), (5.85, 1.0), (12.2, 1.0)], 6)
    side(m, m.wall((-6.45, BACK), (-6.45, -4.7)), [(24.1-s, w) for s, w in pair], 11)
    rear = m.wall((6.15, BACK), (-6.45, BACK))
    side(m, rear, [(1.8, .95), (4.1, .95), (8.7, .95), (10.9, .95)], 8)
    rear.panel(6.4, .05, 1.1, 2.15, "7f8b8c", .04)


def roof(m):
    # Two stair houses and low service rooms, all placed from laser returns.
    m.box(2.1, -11.85, ROOF, 2.95, 2.4, 3.35, STUCCO, top=TRIM, bottom=False)
    m.box(2.1, -13.3, ROOF, 2.4, .5, 1.75, REVEAL, bottom=False)
    m.box(-.3, 17.25, ROOF, 3.6, 4.1, 3.0, STUCCO, top=TRIM, bottom=False)
    m.box(3.75, 18.0, ROOF, 4.4, 2.3, 1.8, REVEAL, top=MEMBRANE, bottom=False)
    units = [(-2.2, 13.2, .95, 1.1, 1.45), (3.4, 14.7, 1.25, 2.0, 1.65), (-2.1, 10.45, .7, 1.6, 1.0),
             (1.35, 10.65, .95, .7, 1.0), (-3.6, 6.1, 3.0, .75, 1.3), (-3.0, 2.5, 4.2, .75, 1.15),
             (-2.1, -13.2, 1.15, 1.25, 1.45)]
    for x, y, w, d, h in units:
        m.box(x, y, ROOF+.12, w, d, h-.12, EQUIPMENT, bottom=False)
        if m.detail:
            r = min(w, d)*.36
            for i in range(max(1, int(w/1.0))):
                n = max(1, int(w/1.0))
                m.column(x+(i+.5-n/2)*w/n, y, ROOF+h, min(r, w/n*.4), .05, metal("55595b"), 10)
    if m.detail:
        door = m.wall((3.58, -10.65), (.62, -10.65))
        door.panel(1.45, ROOF+.05, .9, 2.05, "7f8b8c", .03)
        m.wire((-5.2, -16, ROOF+.12), (-5.2, 17.8, ROOF+.12), .05, EQUIPMENT)
        m.wire((4.9, -15, ROOF+.12), (4.9, 12.5, ROOF+.12), .05, EQUIPMENT)
    # Bare flagpole behind the crown.
    m.column(-.15, -18.7, ROOF, .07, 4.45, TRIM, 6, .045)
    m.column(-.15, -18.7, 16.4, .1, .12, brass("c79a4d"), 6)


def build(m):
    shell(m)
    center(m)
    flank(m, -1)
    flank(m, 1)
    awnings(m)
    terrace(m)
    flanks(m)
    roof(m)
    m.light(0, -20.3, 2.5, 4.6, "ffc98b")
