"""1825 Jefferson Place, half of an 1882 brick pair near Dupont Circle.

The street front has a shallow bay and a deep round-arched entry. Behind the
slate half mansard, the roof steps from a paved terrace to a taller rear block.
"""
from math import cos, pi, sin
from art import brick, glass, lit, metal, shingle, standing_seam, warm
from details import archway, sash, shrub

PLACE = dict(
    name="1825 Jefferson Place",
    at=[-77.0427125, 38.9066663],
    angle=0,
    group="landmark",
    order=150,
    detail=52,
    replace=[[0, 0, 3, 3]],
    view=[0, -4, 6.6, 19.85, 56, -20],
)

YELLOW = brick("e3bd68")
CREAM = "f0dba2"
WOOD = "f3ead2"
RED = "ad5d57"
PARTY = brick("b08a70")
SLATE = shingle("7b827c")
IRON = metal("34393a")
COPPER = metal("8fb59d")
MEMBRANE = "aaa49a"

WEST, FRONT, REAR = -3.04, -12.95, 13.38
EAVE, CREST, BACK = 8.8, 12.35, -10.15      # half mansard, front to back
TERRACE, WELL, WING = 11.9, 12.2, 14.2      # three roof levels
STEP, YARD = 5.1, -1.05                     # breaks between those levels
ENTRY, RADIUS, FLOOR, SPRING = 1.55, .83, 1.32, 3.62


def east(y):
    """The surveyed party line drifts slightly along its length."""
    return 3.15+(2.87-3.15)*(y-FRONT)/(REAR-FRONT)


def pane(on=False):
    return warm("665b4b") if on else glass("4c5a62")


def strip(y0, y1):
    return [(WEST, y0), (east(y0), y0), (east(y1), y1), (WEST, y1)]


def opening(m, w):
    """Front wall with a real round-headed recess at the entry."""
    s, end, n = ENTRY-WEST, w.length, 12 if m.detail else 6
    lo, hi = s-RADIUS, s+RADIUS

    def face(a, z, b, top):
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, top), w.pt(a, top), YELLOW)
    face(0, -1, lo, EAVE)
    face(hi, -1, end, EAVE)
    face(lo, -1, hi, FLOOR)
    curve = [(s-RADIUS*cos(pi*i/n), SPRING+RADIUS*sin(pi*i/n)) for i in range(n+1)]
    for (a, z), (b, t) in zip(curve, curve[1:]):
        m.quad(w.pt(a, z), w.pt(b, t), w.pt(b, EAVE), w.pt(a, EAVE), YELLOW)
        m.quad(w.pt(a, z), w.pt(a, z, -.95), w.pt(b, t, -.95), w.pt(b, t), CREAM)
    m.quad(w.pt(lo, FLOOR), w.pt(lo, FLOOR, -.95), w.pt(lo, SPRING, -.95), w.pt(lo, SPRING), YELLOW)
    m.quad(w.pt(hi, FLOOR, -.95), w.pt(hi, FLOOR), w.pt(hi, SPRING), w.pt(hi, SPRING, -.95), YELLOW)
    m.quad(w.pt(lo, FLOOR), w.pt(hi, FLOOR), w.pt(hi, FLOOR, -.95), w.pt(lo, FLOOR, -.95), "a89d8c")
    w.arch(s, FLOOR, 2*RADIUS, SPRING+RADIUS-FLOOR, WOOD, -.95, n)
    w.panel(s, FLOOR, 1.02, 2.2, RED, -.91)
    w.panel(s, FLOOR+2.32, 1.08, .43, pane(True), -.91)
    if m.detail:
        w.panel(s, FLOOR+1.08, .78, .96, glass("414c51"), -.88)
        for k in (-1, 0, 1):
            w.panel(s+k*.195, FLOOR+1.08, .035, .96, RED, -.86)
        for k in (1, 2, 3):
            w.panel(s, FLOOR+1.08+k*.24, .78, .035, RED, -.86)
        for k in (-1, 0, 1):
            for z in (.18, .62):
                w.panel(s+k*.27, FLOOR+z, .2, .34, "974b48", -.88)
        # The entry's painted voussoirs sit between two thin mouldings.
        archway(w, s, SPRING, RADIUS, .09, .1, CREAM, CREAM, .09, 14)
        archway(w, s, SPRING, RADIUS+.09, .26, .06, RED, RED, .06, 14)
        archway(w, s, SPRING, RADIUS+.35, .09, .1, CREAM, CREAM, .1, 14)
    else:
        archway(w, s, SPRING, RADIUS+.05, .32, .06, RED, RED, .06, 8)
    # Raised stoop. The solid treads meet the recess floor.
    n = 7 if m.detail else 3
    for k in range(n):
        w.box(s, -.6, 1.7, 1.96/n, FLOOR*(1-k/n)+.6, "a99f91", 1.96*(k+.5)/n)
    if m.detail:
        for side in (-.8, .8):
            top, foot = w.pt(s+side, FLOOR+.92, .08), w.pt(s+side, 1.06, 1.88)
            m.beam(top, foot, .035, IRON, 4)
            m.beam(w.pt(s+side, FLOOR+.2, .08), w.pt(s+side, .34, 1.88), .024, IRON, 4)
            for k in range(6):
                t = k/5
                d, z = .08+1.8*t, FLOOR+.92+(1.06-FLOOR-.92)*t
                m.beam(w.pt(s+side, z-.9, d), w.pt(s+side, z, d), .022, IRON, 4)
        # Blank plaques, the wall lantern and the lamp hanging in the arch.
        w.box(lo-.47, 2.42, .55, .05, .3, IRON, .03)
        w.box(lo-.47, 2.24, .55, .05, .12, IRON, .03)
        w.box(lo-.32, 3.12, .16, .16, .3, lit("ffd69a"), .2)
        w.box(lo-.32, 3.42, .22, .22, .07, IRON, .2)
        w.box(s, 3.74, .17, .17, .28, lit("ffd69a"), -.4)
        m.beam(w.pt(s, 4.02, -.4), w.pt(s, 4.4, -.4), .018, IRON, 4)
    m.light(*w.pt(s, 3.6, .35), 4.2, "ffc27c")


def bay(m):
    """Two-storey canted projection and its pale green metal hood."""
    plan = [(-2.52, FRONT), (-2.08, -13.36), (-.16, -13.36), (.2, FRONT)]
    top = 8.02
    inner = [(-2.46, FRONT), (-2.02, -13.12), (-.22, -13.12), (.14, FRONT)]
    for i in range(3):
        w = m.wall(plan[i], plan[i+1])
        m.quad(w.pt(0, -1), w.pt(w.length, -1), w.pt(w.length, top), w.pt(0, top), YELLOW)
        m.quad((*plan[i], top+.16), (*plan[i+1], top+.16),
               (*inner[i+1], top+.46), (*inner[i], top+.46), COPPER)
        w.box(w.length/2, top-.12, w.length+.06, .16, .28, CREAM, .06)
        wide = 1.42 if i == 1 else .34
        for k, (z, h) in enumerate(((1.98, 2.36), (5.42, 2.1))):
            on = (k, i) == (1, 1)
            if i == 1:
                sash(w, w.length/2, z, wide, h, pane(on), WOOD, .04, False)
            else:
                w.panel(w.length/2, z, wide, h, pane(), .035)
            if m.detail:
                w.box(w.length/2, z+h+.13, min(w.length, wide+.4), .14, .2, CREAM, .05)
        w.box(w.length/2, 4.76, w.length, .12, .17, CREAM, .04)
        if i == 1:
            w.panel(w.length/2, .35, 1.2, .72, pane(), .035)
    m.cap(inner, top+.46, COPPER)


def mansard(m):
    """Continuous slate slope. The east dormer is shared with number 1823."""
    a, b = FRONT, BACK
    lift = (CREST-EAVE)/(b-a)

    def z(y):
        return EAVE+(y-a)*lift
    m.quad((WEST, a, EAVE), (east(a), a, EAVE), (east(b), b, CREST), (WEST, b, CREST), SLATE)
    m.tri((east(a), a, EAVE), (east(b), b, EAVE), (east(b), b, CREST), PARTY)
    m.tri((WEST, b, EAVE), (WEST, a, EAVE), (WEST, b, CREST), PARTY)
    front, head = -12.38, 11.72
    back = a+(head+.1-EAVE)/lift
    for lo, hi, shared in ((-2.0, .12, False), (2.0, east(front)-.02, True)):
        sill = z(front)
        w = m.wall((lo, front), (hi, front))
        m.quad(w.pt(0, sill), w.pt(w.length, sill), w.pt(w.length, head), w.pt(0, head), WOOD)
        m.tri((lo, back, head), (lo, front, sill), (lo, front, head), SLATE)
        m.tri((hi, front, sill), (hi, back, head), (hi, front, head), PARTY if shared else SLATE)
        eave = 0 if shared else .1
        m.box((lo-.1+hi+eave)/2, (front-.14+back)/2, head, hi-lo+.1+eave, back-front+.14, .15,
              "858a84")
        if shared:
            w.panel(w.length-.4, sill+.12, .72, head-sill-.3, pane(), .04)
            if m.detail:
                w.panel(w.length-.4, sill+1.0, .72, .06, WOOD, .06)
        else:
            sash(w, w.length/2, sill+.1, 1.24, head-sill-.28, pane(), WOOD, .04, False)


def front(m):
    w = m.wall((WEST, FRONT), (east(FRONT), FRONT))
    opening(m, w)
    bay(m)
    s = ENTRY-WEST
    sash(w, s, 5.42, 1.08, 2.1, pane(), WOOD, .04, False)
    w.box(w.length/2, 8.5, w.length, .34, .3, CREAM, .17, top="b9b09a")
    if m.detail:
        w.box(s, 7.65, 1.5, .16, .2, CREAM, .07)
        for a, b in ((.04, .5), (3.27, s-RADIUS-.44), (s+RADIUS+.44, w.length)):
            if b-a > .1:
                w.box((a+b)/2, SPRING-.07, b-a, .1, .15, CREAM, .05)
        for a, b in ((.04, .5), (3.27, w.length)):
            w.box((a+b)/2, 4.92, b-a, .1, .15, CREAM, .05)
        for k in range(17):
            w.box(.2+k*(w.length-.4)/16, 8.32, .13, .22, .18, CREAM, .11)


def rear(m):
    w = m.wall((east(REAR), REAR), (WEST, REAR))
    for j, z in enumerate((1.35, 4.75, 8.05, 11.3)):
        for i, s in enumerate((1.55, 4.35)):
            sash(w, s, z, 1.12, 1.95, pane((j, i) == (1, 0)), WOOD, .04, False)
    if m.detail:
        w.box(3.0, .0, 1.0, .08, 2.15, "5b5f5c", .03)


def roof(m):
    # Terrace edge, masonry upstand and stair enclosure.
    m.box(.04, BACK+.1, TERRACE, 6.05, .2, .58, "c9c1b2")
    for x in (WEST+.12, 2.95):
        m.box(x, (BACK+YARD)/2+.1, TERRACE, .24, YARD-BACK-.2, .62, PARTY, top="c5baa9")
    m.box(-.96, YARD+.12, TERRACE, 3.88, .26, 1.0, "bdb3a2")
    x0, x1, y0, y1 = 1.02, 2.8, -4.85, YARD+.25
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, TERRACE, 14.05, "c2b9a7", cap=False)
    m.quad((x0-.08, y0-.08, 14.05), (x1+.03, y0-.08, 14.05), (x1+.03, y1+.05, 14.5),
           (x0-.08, y1+.05, 14.5), standing_seam("9eafb1"))
    m.tri((x1, y0, 14.05), (x1, y1, 14.05), (x1, y1, 14.48), "c2b9a7")
    m.tri((x0, y1, 14.05), (x0, y0, 14.05), (x0, y1, 14.48), "c2b9a7")
    m.quad((x1, y1, 14.05), (x0, y1, 14.05), (x0, y1, 14.48), (x1, y1, 14.48), "c2b9a7")
    # Pale metal roof beside the row of condensers.
    a = [(-2.72, .1), (-2.1, -.7), (-.45, -.7), (-.45, 3.5), (-2.72, 3.5)]
    m.prism(a, WELL, WELL+.72, "b9bcb7", standing_seam("d9deda"))
    for y in (-.05, 1.05, 2.35):
        m.box(1.72, y, WELL+.12, .84, .84, .82, metal("a9aeaa"))
        if m.detail:
            m.column(1.72, y, WELL+.95, .32, .05, "4b5150", 10)
    for x in (WEST+.12, 2.85):
        m.box(x, (YARD+STEP)/2, WELL, .24, STEP-YARD-.02, .5, PARTY, top="c5baa9")
    # Low rims and pale lap strips on the rear block.
    for x in (WEST+.12, 2.78):
        m.box(x, (STEP+REAR)/2, WING, .22, REAR-STEP-.04, .36, PARTY, top="cbbf9f")
    if m.detail:
        for y in (7.55, 9.95):
            m.box(-.12, y, WING, 5.2, .2, .05, "d6d4cb")
        m.box(-.12, 12.55, WING, 5.4, .1, .14, "8c867d")
        # Large square-cut slabs, drawn only as quiet joints.
        for k in range(1, 10):
            m.box(-.96 if k > 5 else -.12, BACK+.2+k*.9, TERRACE+.01, 3.86 if k > 5 else 5.4,
                  .05, .012, "b69a76", bottom=False)
        door = m.wall((x0, y1), (x0, y0))
        door.panel(3.0, TERRACE+.05, .85, 1.85, "68706d", .03)
        # Slim terrace rail with a mixed planting row inside it.
        for z in (.55, 1.02):
            m.rail([(-2.68, -1.3, TERRACE+z), (-2.68, -8.75, TERRACE+z),
                    (2.7, -8.75, TERRACE+z), (2.7, -5.1, TERRACE+z)], .025, IRON, 4)
        for x, y in ((-2.68, -8.75), (-2.68, -5), (-2.68, -1.4), (0, -8.75), (2.7, -8.75), (2.7, -5.1)):
            m.beam((x, y, TERRACE), (x, y, TERRACE+1.05), .032, IRON, 4)
        m.box(0, -9.02, TERRACE, 5.1, .32, .36, "836d57")
        for i, tint in enumerate(("6f9254", "d0765d", "7d9d59", "e0b654", "648a50", "c9727f", "799b56")):
            shrub(m, -2.25+i*.75, -9.02, TERRACE+.34, .23, tint, 6)


def build(m):
    front(m)
    mansard(m)
    base = -1
    # Side and party walls share edges with the front and the higher rear wing.
    for lo, hi, top in ((FRONT, BACK, EAVE), (BACK, YARD, TERRACE), (YARD, STEP, WELL), (STEP, REAR, WING)):
        a, b, c, d = strip(lo, hi)
        m.quad((*b, base), (*c, base), (*c, top), (*b, top), PARTY)
        m.quad((*d, base), (*a, base), (*a, top), (*d, top), PARTY)
    m.cap(strip(BACK, YARD), TERRACE, "c9ad86")
    m.cap(strip(YARD, STEP), WELL, "5d605f")
    m.cap(strip(STEP, REAR), WING, MEMBRANE)
    a, b, c, d = strip(STEP, REAR)
    m.quad((*a, WELL), (*b, WELL), (*b, WING), (*a, WING), PARTY)
    m.quad((*c, base), (*d, base), (*d, WING), (*c, WING), PARTY)
    a, b, *_ = strip(BACK, YARD)
    m.quad((*b, TERRACE), (*a, TERRACE), (*a, CREST), (*b, CREST), PARTY)
    a, b, *_ = strip(YARD, STEP)
    m.quad((*a, TERRACE), (*b, TERRACE), (*b, WELL), (*a, WELL), PARTY)
    rear(m)
    roof(m)
