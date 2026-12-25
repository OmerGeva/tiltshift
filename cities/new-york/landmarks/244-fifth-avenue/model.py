"""244 Fifth Avenue, Robert Maynicke's narrow limestone loft building of 1900.

Local -y faces Fifth Avenue and +x runs uptown along the frontage.
"""
from math import cos, pi, sin
from art import ashlar, brick, curtain, glass, metal, window

# Municipal survey: frontage, depth, and two roof tiers.
W, D = 9.32, 25.8
H, F, B = W / 2, -D / 2, D / 2
ROOF, REAR = 45.4, 41.3
STEP, STRIP, STRIP_X = F + 16.2, F + 20.7, -.43  # north step, south strip

PLACE = dict(name="244 Fifth Avenue", at=[-73.9877223, 40.7446362], angle=60.9,
             group="building", view=[0, 0, 27, 19.4, 50, -118], detail=62,
             anchor=[0, 0, 53], replace=[[0, 0, 5, 14]])

STONE = ashlar("c6bea9")
TRIM = "cfc7b2"
BASE = ashlar("b9ae95")
SHADE = "9c927d"
PARGE = "bdb7a8"
BROWN = brick("80604f")
IRON = metal("292b2d")
SASH = "34383a"
DARK = glass("4a585e")
LIT = window("59625f")
SHOP = curtain("52626a")
ROOFING = "85827b"
STEEL = metal("5c5e5f")
TANK = "8c6c50"

FLOOR4, PITCH = 14.3, 3.7
RECESS = .3
# Photo-estimated sloped studio lights: x at the head, y range, sill and head.
LIGHTS = ((1.35, F + 6.1, F + 9.5, 42.6, ROOF), (1.35, F + 16.6, F + 20.3, 38.6, REAR))


def pane(floor, bay, face):
    """A few occupied rooms, identical at both detail levels."""
    return LIT if (floor * 7 + bay * 5 + face * 3 + floor * bay) % 11 < 3 else DARK


def story(m, w, z, top, holes, stone, arched=False):
    """Limestone sheet around recessed panes. holes = centre, width, sill, head, paint."""
    if not m.detail:
        w.panel(w.length / 2, z, w.length, top - z, stone, 0)
        for s, width, a, b, paint in holes:
            if arched:
                w.arch(s, a, width, b - a, paint, .05, 6)
            else:
                w.panel(s, a, width, b - a, paint, .05)
        return
    a, b = holes[0][2:4]
    w.panel(w.length / 2, z, w.length, a - z, stone, 0)
    w.panel(w.length / 2, b, w.length, top - b, stone, 0)
    left = 0
    for s, width, _, _, paint in [*holes, (w.length, 0, a, b, None)]:
        w.panel((left + s - width / 2) / 2, a, s - width / 2 - left, b - a, stone, 0)
        left = s + width / 2
        if paint is None:
            continue
        l, r = s - width / 2, s + width / 2
        spring = b - width / 2 if arched else b
        if arched:
            w.arch(s, a, width, b - a, paint, -RECESS, 10)
            path = [(s + width / 2 * cos(pi * i / 10), spring + width / 2 * sin(pi * i / 10))
                    for i in range(11)]
            for (x1, z1), (x2, z2) in zip(path, path[1:]):
                m.quad(w.pt(x2, z2), w.pt(x1, z1), w.pt(x1, b), w.pt(x2, b), stone)
                m.quad(w.pt(x1, z1), w.pt(x2, z2), w.pt(x2, z2, -RECESS),
                       w.pt(x1, z1, -RECESS), SHADE)
        else:
            w.panel(s, a, width, b - a, paint, -RECESS)
            m.quad(w.pt(l, b, -RECESS), w.pt(r, b, -RECESS), w.pt(r, b), w.pt(l, b), SHADE)
        m.quad(w.pt(l, a), w.pt(r, a), w.pt(r, a, -RECESS), w.pt(l, a, -RECESS), TRIM)
        m.quad(w.pt(l, a), w.pt(l, a, -RECESS), w.pt(l, spring, -RECESS), w.pt(l, spring), SHADE)
        m.quad(w.pt(r, a, -RECESS), w.pt(r, a), w.pt(r, spring), w.pt(r, spring, -RECESS), SHADE)


def sash(m, w, s, width, a, b, posts=1):
    """Double-hung frame inside the recess."""
    out = .06 - RECESS
    w.panel(s, a + (b - a) * .5, width, .08, SASH, out)
    for i in range(posts + 1):
        w.panel(s - width / 2 + .04 + i * (width - .08) / posts, a, .08, b - a, SASH, out)


def keystone(m, w, s, z, h=.62):
    q = [w.pt(s - .15, z, .1), w.pt(s + .15, z, .1), w.pt(s + .24, z + h, .1), w.pt(s - .24, z + h, .1)]
    m.quad(*q, TRIM)
    m.quad(w.pt(s - .15, z), q[0], q[3], w.pt(s - .24, z + h), SHADE)
    m.quad(q[1], w.pt(s + .15, z), w.pt(s + .24, z + h), q[2], SHADE)


def base(m, w):
    mid = w.length / 2
    # Altered shopfront: office entrance at the south, a wide shop, blank sign band.
    story(m, w, 0, 4.75, [(2.0, 1.75, .12, 4.0, DARK), (5.67, 5.05, .12, 4.0, SHOP)], BASE)
    w.box(5.67, 3.22, 5.05, .16, .72, metal("4f6664"), .02)
    w.box(mid, 4.72, 7.35, .16, .72, "a5937d", .04)
    three = [(2.06, 1.45), (mid, 3.5), (w.length - 2.06, 1.45)]
    story(m, w, 4.75, 9.55, [(s, v, 5.5, 8.75, pane(2, i, 0)) for i, (s, v) in enumerate(three)], BASE)
    story(m, w, 9.55, FLOOR4 - .1, [(s, v, 10.45, 13.35, pane(3, i, 0)) for i, (s, v) in enumerate(three)], BASE)
    w.box(mid, 9.05, w.length, .3, .5, BASE, .1)
    w.box(mid, 9.55, w.length + .2, .95, .3, TRIM, .3)
    w.box(mid, 9.85, w.length + .1, .6, .2, SHADE, .2)
    w.box(mid, 13.75, w.length + .1, .5, .42, TRIM, .12)
    if not m.detail:
        return
    for end in (.55, w.length - .55):  # Banded piers and festooned brackets.
        for i in range(12):
            w.box(end, .25 + i * .7, .98, .22, .56, BASE, .03)
        for i in range(5):
            w.box(end, 10.2 + i * .68, .98, .2, .54, BASE, .03)
        w.box(end, 8.42, .92, .72, .6, TRIM, .2)
        w.box(end, 7.72, .6, .5, .7, TRIM, .14)
        w.box(end, 7.2, .32, .36, .52, SHADE, .1)
    for i in range(23):  # Dentil course below the crown.
        w.box(.3 + i * (w.length - .6) / 22, 9.4, .17, .6, .15, TRIM, .3)
    for s, width in three:
        sash(m, w, s, width, 5.5, 8.75, 1)
        sash(m, w, s, width, 10.45, 13.35, 1)
        for e in (-1, 1):  # Moulded architraves on the third story.
            w.box(s + e * (width / 2 + .12), 10.4, .2, .22, 3.08, TRIM, .04)
        w.box(s, 13.35, width + .44, .24, .18, TRIM, .05)
        w.box(s, 10.27, width + .44, .34, .18, TRIM, .08)
    for i in range(1, 4):
        w.panel(3.145 + i * 5.05 / 4, .12, .09, 3.1, SASH, .06 - RECESS)
    w.panel(2.0, 2.75, 1.75, .1, SASH, .06 - RECESS)
    # Cartouche reduced to a plain boss between two low swags.
    x, y = w.xy(mid, .34)
    m.ellipsoid(x, y, 13.78, .34, .16, .46, TRIM, 8, 5)
    for e in (-1, 1):
        w.box(mid + e * .72, 13.86, .84, .14, .2, SHADE, .4)
        w.box(mid + e * 1.24, 13.9, .2, .12, .12, SHADE, .4)


def shaft(m, w):
    mid = w.length / 2
    bays = [1.42, 3.58, w.length - 3.58, w.length - 1.42]
    for floor in range(4, 12):
        z = FLOOR4 + (floor - 4) * PITCH
        top = z + PITCH
        a, b = z + .55, z + 2.85
        if floor == 4:
            holes = [(bays[0], 1.3), (mid, 3.9), (bays[3], 1.3)]
        else:
            holes = [(s, 1.3) for s in bays]
        start = z - .1 if floor == 4 else z
        story(m, w, start, top, [(s, v, a, b, pane(floor, i, 0)) for i, (s, v) in enumerate(holes)],
              STONE, floor == 11)
        if floor > 4:
            w.box(mid, z + .33, w.length + .06, .34, .2, TRIM, .06)
        if not m.detail:
            continue
        for s, width in holes:
            sash(m, w, s, width, a, b, 3 if width > 2 else 1)
            if floor < 11 and width < 2:
                keystone(m, w, s, b)
            elif floor == 11:
                r = width / 2 + .09
                path = [w.pt(s + r * cos(pi * i / 8), b - .65 + r * sin(pi * i / 8), .02)
                        for i in range(9)]
                m.rail(path, .1, TRIM, 4)
                keystone(m, w, s, b, .42)


def crown(m, w):
    mid = w.length / 2
    w.box(mid, 43.8, w.length + .1, .5, .28, TRIM, .1)
    w.box(mid, 44.08, w.length, .3, 1.25, IRON, .02)
    w.box(mid, 45.33, w.length + .2, 1.3, .3, IRON, .4)
    w.box(mid, 45.63, w.length + .3, 1.5, .3, IRON, .47, top="77746f")
    if m.detail:
        for i in range(9):
            s = .3 + i * (w.length - .6) / 8
            w.box(s, 44.72, .27, .75, .61, IRON, .5)
            w.box(s, 44.15, .24, .36, .57, IRON, .28)


def shell(m):
    """Party walls and the roof tiers, with the two studio lights cut out."""
    full = [(-H, F), (H, F), (H, B), (-H, B)]
    (q, a, b, low, _), (q2, c, d, low2, _) = LIGHTS
    rear = [(-H, F), (H, F), (H, c), (q2, c), (q2, d), (H, d), (H, B), (-H, B)]
    upper = [(-H, F), (H, F), (H, STEP), (STRIP_X, STEP), (STRIP_X, STRIP), (-H, STRIP)]
    top = [(-H, F), (H, F), (H, a), (q, a), (q, b), (H, b)] + upper[2:]
    for ring, z, zz in ((full, 0, low2), (rear, low2, REAR), (upper, REAR, low), (top, low, ROOF)):
        for i, (p, r) in enumerate(zip(ring, ring[1:] + ring[:1])):
            if i == 0:
                continue  # The limestone front is drawn separately.
            paint = BROWN if p[0] == r[0] == -H else PARGE
            if p[1] == r[1] == B:
                paint = brick("8b6c5a")
            m.quad((*p, z), (*r, z), (*r, zz), (*p, zz), paint)
    m.cap([(H, STEP), (H, c), (q2, c), (q2, d), (H, d), (H, B), (-H, B), (-H, STRIP),
           (STRIP_X, STRIP), (STRIP_X, STEP)], REAR, "a09a8c")
    m.cap(top, ROOF, ROOFING)
    for n, (x, y1, y2, z, head) in enumerate(LIGHTS):
        parts = 4
        for i in range(parts):
            u, v = (y1 + (y2 - y1) * (i + k) / parts for k in (0, 1))
            paint = window("6f8184") if i == n + 1 else glass("6b8189")
            m.quad((H, u, z), (H, v, z), (x, v, head), (x, u, head), paint)
        if m.detail:
            for i in range(parts + 1):
                y = y1 + (y2 - y1) * i / parts
                m.beam((H, y, z), (x, y, head), .05, STEEL, 4)
            m.beam((H, y1, z), (H, y2, z), .07, STEEL, 4)
            m.beam((x, y1, head), (x, y2, head), .07, STEEL, 4)
    # Low masonry parapets, left open where the studio lights meet the wall.
    t, h = .28, .55
    # Close the slot left by number 242's separately surveyed outline.
    for y1, y2, top in ((F + .12, 9.15, 18.8), (9.15, B - .1, 8.0)):
        m.box(-H - .34, (y1 + y2) / 2, 0, .68, y2 - y1, top, BASE, top="aaa390", bottom=False)
    def curb(x1, y1, x2, y2, z, paint):
        m.box((x1 + x2) / 2, (y1 + y2) / 2, z, x2 - x1, y2 - y1, h, paint, top="aaa390", bottom=False)
    curb(-H, F + .3, -H + t, STRIP, ROOF, BROWN)
    curb(H - t, F + .3, H, a, ROOF, PARGE)
    curb(H - t, b, H, STEP, ROOF, PARGE)
    curb(-H, STRIP, -H + t, B, REAR, BROWN)
    curb(-H + t, B - t, H, B, REAR, BROWN)
    curb(H - t, d, H, B - t, REAR, PARGE)


def lot_windows(m):
    def bay(w, s, z, width, height, paint, stone):
        w.panel(s, z, width, height, paint, .05)
        if m.detail:
            w.box(s, z - .14, width + .24, .2, .14, stone, .05)
            w.panel(s, z + height * .48, width, .08, SASH, .08)
            for e in (-1, 1):
                w.panel(s + e * (width / 2 - .035), z, .07, height, SASH, .08)
    # North wall above the six-story neighbor. s runs west from Fifth Avenue.
    north = m.wall((H, F), (H, B))
    for floor in range(7, 12):
        z = FLOOR4 + (floor - 4) * PITCH + .8
        for i, s in enumerate((4.3, 7.8, 12.6, 18.4)):
            if (i == 0 and floor not in (7, 9)) or (i == 1 and floor == 11) or (i == 3 and floor > 9):
                continue
            bay(north, s, z, 1.2, 1.95, pane(floor, i, 1), TRIM)
    for i in range(3):
        bay(north, 2.4 + i * 1.15, 42.7, .72, .72, DARK, PARGE)
    # South wall: openings only toward the rear, clear of number 242.
    south = m.wall((-H, B), (-H, F))
    for floor in range(6, 12):
        z = FLOOR4 + (floor - 4) * PITCH + .75
        for i, s in enumerate((2.6, 6.6)):
            if floor == 11 and i == 0:
                continue
            bay(south, s, z, 1.2, 2.0, pane(floor, i, 2), SHADE)
            if m.detail and (floor + i) % 3:
                for e in (-1, 1):  # Iron shutters folded back.
                    south.panel(s + e * .93, z, .56, 2.0, metal("4b4f4b"), .06)
    rear = m.wall((H, B), (-H, B))
    for floor in range(3, 11):
        z = (FLOOR4 + (floor - 4) * PITCH if floor > 3 else 9.9) + .75
        for i, s in enumerate((1.7, 4.66, 7.6)):
            bay(rear, s, z, 1.35, 2.05, pane(floor, i, 3), SHADE)


def rooftop(m):
    # Wood tank on steel legs, close to the north wall behind the first studio light.
    x, y, r, z = 2.55, F + 12.3, 1.72, 48.3
    m.box(x, y, z - .28, 3.1, 3.1, .28, STEEL)
    m.column(x, y, z, r, 3.7, TANK, 20 if m.detail else 10, cap=False)
    m.column(x, y, z + 3.7, r + .14, 1.0, "a98560", 20 if m.detail else 10, upper=0)
    for u in (-1.25, 1.25):
        for v in (-1.25, 1.25):
            m.box(x + u, y + v, ROOF, .2, .2, 2.62, STEEL, top=False, bottom=False)
    # Elevator and stair bulkhead, then the surveyed cooling tower.
    m.box(-1.75, F + 8.6, ROOF, 3.2, 3.3, 2.7, "96705b", top="77746e", bottom=False)
    m.box(-1.08, F + 3.08, ROOF + .45, 2.44, 1.25, 1.75, metal("a9aca6"))
    # Air handler on the south strip and its curb.
    m.box(-2.35, F + 17.4, ROOF, 2.7, 2.9, .4, "aaa79d", bottom=False)
    m.box(-2.35, F + 17.4, ROOF + .4, 1.9, 2.0, 1.25, metal("9da09b"), bottom=False)
    if not m.detail:
        return
    for k in (.95, 1.9, 2.8, 3.55):
        m.lathe(x, y, [(r + .035, z + k - .04), (r + .035, z + k + .04)], IRON, 20)
    for u in (-1.25, 1.25):
        m.beam((x + u, y - 1.25, ROOF + .1), (x + u, y + 1.25, z - .3), .05, STEEL, 4)
        m.beam((x - 1.25, y + u, z - .3), (x + 1.25, y + u, ROOF + .1), .05, STEEL, 4)
    m.beam((x - .3, y - r - .12, ROOF), (x - .3, y - r - .12, z + 3.7), .05, IRON, 4)
    m.box(-1.75, F + 6.9, ROOF, .95, .08, 2.05, "4a5050", bottom=False)
    m.box(-1.08, F + 3.08, ROOF, 2.2, 1.0, .45, STEEL, top=False, bottom=False)
    m.column(-1.08, F + 3.08, ROOF + 2.2, .5, .16, IRON, 12)
    m.column(-2.35, F + 17.4, ROOF + 1.65, .65, .14, IRON, 12)
    # Long low ducts parallel to the avenue, as seen from above.
    for y, h, tint in ((F + 1.35, .5, "a3a39c"), (F + 4.55, .42, "8f9291"), (F + 5.3, .42, "8f9291")):
        m.box(.3, y, ROOF + .15, 7.0, .5, h, metal(tint))
    m.box(-2.3, F + 12.6, ROOF, 1.5, 2.2, .9, metal("989b97"), bottom=False)
    m.box(-.2, F + 14.6, ROOF, .8, .8, .7, metal("a2a5a0"), bottom=False)
    # Small condensers on the lower terrace.
    for i in range(3):
        m.box(.2 + i * 1.25, B - 1.25, REAR + .1, .85, .7, .8, metal("a2a5a0"), bottom=False)
    m.box(2.7, B - 3.3, REAR, .7, 1.2, .9, "8f4a3d", bottom=False)


def build(m):
    front = m.wall((-H, F), (H, F))
    base(m, front)
    shaft(m, front)
    crown(m, front)
    shell(m)
    lot_windows(m)
    rooftop(m)
