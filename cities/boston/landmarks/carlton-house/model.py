"""The Carlton House, 2 Commonwealth Avenue. Limestone corners, brick fields,
dark metal oriels and a set-back penthouse, joined to 15 Arlington by a link
over the public alley. Plan and heights come from Boston's survey and USGS
lidar. Local X runs along Commonwealth Avenue, Y toward it.
"""
from zlib import crc32
from art import ashlar, brick, glass, window, metal

PLACE = dict(name="The Carlton House", at=[-71.07175754, 42.35311368], angle=20.1,
             group="tower", view=[0, 0, 27, 18.35, 60, -142], detail=55,
             replace=[[(-21.9, -20.0), (21.9, -20.0), (21.9, 15.6), (-21.9, 15.6)]],
             # One survey mesh holds this tower and the row to its west. Clip only the tower.
             buildingCut=[[(-22.34, -15.95), (22.9, -15.95), (22.9, 16.6), (-22.34, 16.6)]])

STONE = ashlar("d9d1c3")
TRIM = "e3dccf"
BRICK = brick("a56b5a")
IRON = metal("57524f")
FRAME = "46423f"
HOOD = "4b4745"
DARK = glass("5a7280")
TERRACE = "b3aea5"
GRAVEL = "8d8a85"
LAMPS = ("ffd49a", "f6c283", "ffe2b8")

BASE = 13.0       # limestone podium below the brick
FLOOR = 2.85
ROWS = 12
BRICK_TOP = BASE + ROWS*FLOOR
BELT = BASE + 10*FLOOR
PARAPET = 49.1


def at(points):
    """Survey plan metres to the centre of the building."""
    return [(x-1.1, y-18) for x, y in points]


def inset(ring, d):
    """Offset an axis-aligned counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        nx = ny = 0
        for (px, py), (qx, qy) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(qx-px) > abs(qy-py):
                ny = d if qx > px else -d
            else:
                nx = -d if qy > py else d
        out.append((x+nx, y+ny))
    return out


def rim(m, ring, floor, top, width, tint, deck):
    """Parapet coping, its inner face and the roof behind it."""
    inner = inset(ring, width)
    m.cap(ring, top, tint, [inner])
    m.sides(inner[::-1], floor, inner[::-1], top, tint)
    m.cap(inner, floor, deck)


def pane(key):
    """The same rooms are occupied at both levels of detail."""
    n = crc32(key.encode())
    return window(LAMPS[n//7 % 3]) if n % 100 < 15 else DARK


def sash(m, w, s, z, key, width=1.12, high=1.62):
    if m.detail:
        w.panel(s, z-.09, width+.2, high+.18, FRAME, .05)
        w.panel(s, z+high*.5, width, .07, FRAME, .12)
        w.panel(s, z-.24, width+.3, .14, TRIM, .08)
    w.panel(s, z, width, high, pane(key), .09)


def pair(m, w, s, z, key):
    for i in (-1, 1):
        sash(m, w, s+i*.98, z, key+str(i))


def picture(m, w, s, z, key, out=.05, width=2.65):
    """A wide window with narrow side lights and a low transom."""
    if out < .1 and m.detail:
        w.panel(s, z-.12, width+.24, 2.08, FRAME, out)
    w.panel(s, z, width, 1.84, pane(key), out+.05)
    if m.detail:
        for i in (-1, 1):
            w.panel(s+i*width*.31, z, .08, 1.84, FRAME, out+.09)
        w.panel(s, z+.42, width, .075, FRAME, out+.09)


def oriel(m, w, s):
    w.box(s, BASE+.02, 3.12, .62, BELT-BASE+.1, IRON, .29)


def salon(m, w, s, key):
    """Second-floor bay with a sloping metal hood and a stone sill."""
    front, z0, z1 = .56, 5.4, 8.15

    def p(x, z, o):
        return w.pt(s+x, z, o)

    m.quad(p(-1.2, z0, front), p(1.2, z0, front), p(1.2, z1, front), p(-1.2, z1, front), pane(key))
    for a, b in (((-1.6, .02), (-1.2, front)), ((1.2, front), (1.6, .02))):
        m.quad(p(a[0], z0, a[1]), p(b[0], z0, b[1]), p(b[0], z1, b[1]), p(a[0], z1, a[1]), DARK)
    m.quad(p(-1.25, z1, front+.06), p(1.25, z1, front+.06), p(1.05, 9.05, .03), p(-1.05, 9.05, .03), HOOD)
    m.tri(p(-1.7, z1, .03), p(-1.25, z1, front+.06), p(-1.05, 9.05, .03), HOOD)
    m.tri(p(1.25, z1, front+.06), p(1.7, z1, .03), p(1.05, 9.05, .03), HOOD)
    w.box(s, 4.85, 3.3, .7, .55, TRIM, .33)
    if m.detail:
        for x in (-1.15, 1.15):
            w.panel(s+x, z0, .1, z1-z0, FRAME, front+.04)


def facade(m, w, name, plan, corners, start=0, low=True, louvres=()):
    """plan: B for an oriel, P for a pair, - for a blank bay."""
    step = w.length/len(plan)
    for i, kind in enumerate(plan):
        s = (i+.5)*step
        w.panel(s, BASE, step, BRICK_TOP-BASE, STONE if i in corners else BRICK, 0)
        if kind == "B":
            oriel(m, w, s)
        if kind == "-":
            continue
        for row in range(start, ROWS):
            z = BASE+row*FLOOR
            key = f"{name}/{i}/{row}"
            if row == ROWS-1 and i in louvres:
                w.panel(s, z+.45, step*.84, 1.75, "39383a", .07)
            elif kind == "B":
                picture(m, w, s, z+.55, key, .6 if row < 10 else .05)
            else:
                pair(m, w, s, z+.68, key)
        if low:
            pair(m, w, s, 10.05, f"{name}/{i}/low")
            salon(m, w, s, f"{name}/{i}/salon")
    w.panel(w.length/2, BRICK_TOP, w.length, PARAPET-BRICK_TOP, STONE, 0)


def street(m, w, name, n, doors):
    for i in range(n):
        s = (i+.5)*w.length/n
        if i in doors:
            w.panel(s, .02, 3.5, 3.45, "302c2b", .05)
            continue
        if m.detail:
            w.panel(s, .75, 2.1, 2.55, FRAME, .05)
            w.panel(s, .87, .08, 2.31, FRAME, .14)
        w.panel(s, .87, 1.86, 2.31, pane(f"{name}/street/{i}"), .1)


def penthouse(m):
    ring = at([(-15.3, 9.9), (-5.6, 9.9), (-5.6, 18), (3.3, 18), (3.3, 6.6),
               (17.5, 6.6), (17.5, 29.4), (-15.3, 29.4)])
    m.sides(ring, 47.7, ring, 53.6, BRICK)
    m.sides(ring, 53.6, ring, 55.3, STONE)
    rim(m, ring, 54.8, 55.3, .7, TRIM, GRAVEL)
    walls = m.walls(ring)
    for j, plan in ((5, "BBBB"), (6, "BPBBBPB"), (7, "BBPB")):
        w = walls[j]
        for i, kind in enumerate(plan):
            s = (i+.5)*w.length/len(plan)
            key = f"pent/{j}/{i}"
            if j == 5:       # garden bays facing the park
                w.box(s, 47.75, 3.3, .8, 2.85, IRON, .4)
                picture(m, w, s, 48.35, key, .82, 2.8)
                picture(m, w, s, 51.35, key+"up")
            else:
                (picture if kind == "B" else pair)(m, w, s, 50.9, key)
    # Sloping pale screen around the mechanical floor.
    foot = at([(-12.8, 10.4), (-6.1, 10.4), (-6.1, 18.5), (3.8, 18.5), (3.8, 9),
               (14.9, 9), (14.9, 27), (-12.8, 27)])
    lip = inset(foot, .95)
    m.sides(foot, 54.8, foot, 56.6, TRIM)
    m.sides(foot, 56.6, lip, 58.7, TRIM)
    rim(m, lip, 58.05, 58.7, .45, TRIM, GRAVEL)


def equipment(m):
    def unit(x, y, w, d, top, tint):
        (a, b), = at([(x, y)])
        m.box(a, b, 58, w, d, top-58, tint, bottom=False)
    unit(-7.1, 23.3, 5.4, 2.6, 60.2, "a9adab")
    unit(-5.0, 20.75, 3.8, 2.0, 61.2, "8f9694")
    unit(-9.4, 14.2, 2.2, 4.2, 60.4, "9a8f86")
    for x, y in at([(-8.5, 23.3), (-5.7, 23.3)]):
        m.column(x, y, 60.2, 1.05, .32, "5d6467", 12 if m.detail else 6)
    unit(11.0, 22.3, 2.6, 2.6, 59.6, "aeb0ac")
    unit(6.3, 22.9, 3.4, 1.5, 59.3, "8b9191")
    if m.detail:
        for x, y, w, d, h in ((1.8, 22.4, 2.2, 1.3, 59.2), (10.9, 17.6, 2.1, 2.1, 59.3),
                              (7.6, 18.1, 2.8, .7, 59), (7.4, 13.1, 1.6, 2.7, 59.2),
                              (11.3, 12.6, 1.5, 1.5, 59.2)):
            unit(x, y, w, d, h, "9da2a0")
        for x, y in at([(-1.2, 24.4), (3.9, 21.2), (9.1, 15.4), (12.3, 14.8)]):
            m.column(x, y, 58, .28, 1.35, "c3c6c4", 8)


def annex(m):
    """Low roofs at the rear and the hotel link above Public Alley 437."""
    def block(x0, y0, x1, y1, z, top, tint, roof, under=False):
        ring = at([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
        m.prism(ring, z, top, tint, cap=roof, bottom=under)
    block(-21.1, 2.25, 2.8, 9.4, -.6, 9.6, BRICK, GRAVEL)
    block(-9.3, 4.6, 1.2, 9.35, 9.6, 12, "a29d95", GRAVEL)
    a, b, c, d = at([(-5.1, 9.4), (2.8, 9.4), (2.8, 17.5), (-5.1, 17.5)])
    m.quad((*a, 9.6), (*b, 9.6), (*b, 24), (*a, 24), BRICK)
    m.cap([a, b, c, d], 24, GRAVEL)
    # The alley stays open below the connector.
    block(-17.2, -2.2, 9.6, 2.25, 4.9, 9.6, "aaa49a", GRAVEL, True)
    for x, w in ((-14.2, 3.2), (-6.3, 9.5)):
        (e, f), = at([(x, -.3)])
        m.box(e, f, 9.6, w, 1.7, 2.1, "9ba09e", bottom=False)
    ring = at([(9.6, -2.2), (17.3, -2.2), (17.3, 2.2), (9.6, 2.2)])
    m.prism(ring, 4.9, BASE, STONE, cap=False, bottom=True)
    m.sides(ring, BASE, ring, 24.4, BRICK)
    rim(m, ring, 24, 24.4, .3, TRIM, GRAVEL)
    w = m.wall(ring[1], ring[2])
    w.panel(w.length/2, 5.9, w.length-.3, 2.3, "35373a", .05)
    for row in range(4):
        pair(m, w, w.length/2, BASE+row*FLOOR+.62, f"link/{row}")


def build(m):
    body = at([(-21.1, 9.4), (-5.1, 9.4), (-5.1, 17.5), (2.8, 17.5), (2.8, 2.25),
               (23.3, 2.25), (23.3, 33.9), (-21.1, 33.9)])
    m.sides(body, -.6, body, BASE, STONE)
    rim(m, body, 47.7, PARAPET, .5, TRIM, TERRACE)
    # Party walls and the light court start above the adjoining roofs.
    sides = (("southwest", "PPP", (), 0), ("court-west", "PP", (), 4),
             ("court-north", "PP", (), 4), ("court-east", "P-P", (), 4),
             ("south", "PPPP", (3,), 4), ("east", "BPBBBPB", (0, 6), 0),
             ("north", "PBBPPPBBP", (0, 8), 0), ("west", "PP-PP", (0,), 5))
    walls = m.walls(body)
    for w, (name, plan, corners, first) in zip(walls, sides):
        facade(m, w, name, plan, corners, first, name in ("east", "north"),
               (2, 3, 4) if name == "east" else ())
    east, north = walls[5], walls[6]
    street(m, east, "east", 7, (1, 5))
    street(m, north, "north", 9, (4,))
    for w in (east, north):
        w.box(w.length/2, BELT+.13, w.length+.1, .16, .26, TRIM, .05)
        w.box(w.length/2, BRICK_TOP, w.length+.16, .22, .24, TRIM, .05)
        if m.detail:
            w.box(w.length/2, BASE-.2, w.length+.1, .16, .2, TRIM, .05)
            w.box(w.length/2, PARAPET-.36, w.length+.2, .24, .3, TRIM, .02)
    # Hotel marquee on Arlington Street and the canopy on Commonwealth Avenue.
    east.box(east.length*5.5/7, 3.55, 5.2, 2.2, .75, HOOD, 1.1)
    north.box(north.length/2, 3.1, 4.2, 2.6, .55, "28344f", 1.3)
    if m.detail:
        for x in (-1.9, 1.9):
            north.box(north.length/2+x, 0, .09, .09, 3.1, HOOD, 2.5)
        m.light(*east.xy(east.length*5.5/7, 1.2), 3.4, 5, "ffd49a")
        m.light(*north.xy(north.length/2, 1.4), 3, 5, "ffd49a")
        # Planters on the wraparound terrace.
        for x, y, w, d in ((-12, 32.6, 5, .8), (1, 32.6, 6, .8), (14, 32.6, 5, .8),
                           (22, 24, .8, 5), (22, 13, .8, 5)):
            (a, b), = at([(x, y)])
            m.box(a, b, 47.7, w, d, .55, "8b8173", top="66784f", bottom=False)
    penthouse(m)
    equipment(m)
    annex(m)
