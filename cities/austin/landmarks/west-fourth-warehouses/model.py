"""200 block of West Fourth, north side · Austin, Texas.

One survey footprint holds a row of old loading-dock warehouses: a brick corner
cafe on Lavaca, a buff brick pub, a covered courtyard bar, a taller brick
front and the stucco corner pavilion on Colorado. X runs east along Fourth,
Y runs north towards the alley.
"""
from art import (
    ashlar, brick, glass, masonry, metal, rectangle, warm, window,
)
from architecture import mechanical

PLACE = {'name': 'West Fourth Warehouses',
 'at': [-97.7452791, 30.266987],
 'angle': -18.1,
 'group': 'building',
 'order': 96,
 'view': [2, -3, 4, 19.1, 45, -10],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [16, -8, 14],
 'clear': [[3.8, .5, 7.2, 38.4]]}

BASE = -1.7
INK = metal("25292b")
STEEL = metal("8f989b")
DARK = glass("33434c")
AMBER = window("806646")
CONCRETE = "b9b2a4"
MEMBRANE = "c9c8c1"


def block(m, x0, x1, y0, y1, south, north, wall, roof):
    """A warehouse bay whose membrane falls between its two ends."""
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    top = {a: south, b: south, c: north, d: north}
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        m.quad((*p, BASE), (*q, BASE), (*q, top[q]), (*p, top[p]), wall)
    m.quad(*[(*p, top[p]) for p in (a, b, c, d)], roof)


def sides(m, x0, x1, y0, y1):
    """South, east, north and west walls, each facing out."""
    return (m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1)),
            m.wall((x1, y1), (x0, y1)), m.wall((x0, y1), (x0, y0)))


def coping(m, x0, x1, y0, y1, z, h, paint, t=.32):
    """Parapet on all four edges of a flat roof."""
    m.box((x0+x1)/2, y0+t/2, z, x1-x0, t, h, paint, bottom=False)
    m.box((x0+x1)/2, y1-t/2, z, x1-x0, t, h, paint, bottom=False)
    for x in (x0+t/2, x1-t/2):
        m.box(x, (y0+y1)/2, z, t, y1-y0-2*t, h, paint, bottom=False)


def sash(w, s, z, width, h, bays, rows, on=(), frame=INK, out=.06):
    """Steel sash over one dark pane. The same few bays are lit at any distance."""
    w.panel(s, z, width, h, DARK, out)
    step = width/bays
    for j in on:
        w.panel(s-width/2+step*(j+.5), z+.12, step-.18, h-.24, AMBER, out+.06)
    if w.model.detail:
        for j in range(bays+1):
            w.panel(s-width/2+step*j, z, .12, h, frame, out+.13)
        for k in range(rows+1):
            w.panel(s, z+h*k/rows-.045, width+.12, .09, frame, out+.15)


def shopfront(w, s, z, width, h, bays, trim, on=(), door=()):
    """Painted timber front with a deep sign board and glazed bays."""
    w.box(s, z, width, .16, h, trim, .08)
    step = width/bays
    for j in range(bays):
        u = s-width/2+step*(j+.5)
        low = .1 if j in door else .72
        w.panel(u, z+low, step-.34, h-.78-low, AMBER if j in on else DARK, .22)
        if w.model.detail and j in door:
            w.panel(u, z+low, .09, h-.78-low, trim, .28)
    w.box(s, z+h-.5, width+.2, .34, .2, trim, .17)


def awning(m, x, y, z, w, d, paint, soffit="a79f8f"):
    m.box(x, y, z, w, d, .26, paint)
    m.quad(*[(*p, z-.03) for p in rectangle(x, y, w-.2, d-.2)[::-1]], soffit)


def railing(m, a, b, z):
    """Pipe rail along the edge of a loading dock."""
    if not m.detail:
        return
    w = m.wall(a, b)
    n = max(1, round(w.length/2.3))
    for j in range(n+1):
        w.box(w.length*j/n, z, .07, .07, 1.05, STEEL)
    for h in (.5, 1):
        w.box(w.length/2, z+h, w.length, .06, .06, STEEL)


def gooseneck(m, w, s, z):
    if m.detail:
        w.box(s, z, .1, .62, .09, INK, .31)
        w.box(s, z-.2, .36, .36, .2, INK, .66)
    m.light(*w.pt(s, z-.35, .75), 3.1, "ffc27c")


def unit(m, x, y, z, w, d, h, vents=1):
    mechanical(m, x, y, z, w, d, h, "a9aca8", rim="c6c9c5", vents=vents)


def cafe(m):
    """Lavaca corner: one flat-roofed brick volume with white flat awnings."""
    red = brick("a4694f")
    x0, x1, y0, y1 = -41, -26.9, -18.8, 17.2
    m.prism(rectangle(-33.95, -.8, 14.1, 36), BASE, 5, red, cap="aaa595")
    coping(m, x0, x1, y0, y1, 5, .34, ashlar("cfc3ab"))
    m.box(-37, 18.8, BASE, 8, 3.2, 6.3, brick("8f5d49"), top="d5d3ca")
    s, e, n, w = sides(m, x0, x1, y0, y1)
    # Awnings, shared by both levels of detail, stop at the recessed bays.
    for a, b in ((-18.8, -9.6), (-5.4, 8.9), (13.3, 17.2)):
        awning(m, -42.35, (a+b)/2, 3.4, 2.7, b-a, "e3e0d6")
    awning(m, -34, -20.55, 3.5, 7.6, 3.5, "eeebe2")
    for x in (-39.4, -28.7):
        awning(m, x, -20.2, 3.35, 2.8, 2.8, metal("4e4a43"))
    m.box(-35, -20.55, BASE, 16.6, 3.5, BASE*-1+.12, CONCRETE, bottom=False)
    m.box(-42.35, -.8, BASE, 2.7, 36, BASE*-1+.28, CONCRETE, bottom=False)
    for j, u in enumerate((2.6, 7.05, 11.5)):
        sash(s, u, .5, 3, 2.7, 3, 3, on=(1,) if j != 1 else (0, 2))
    for j in range(8):
        sash(w, 2.6+j*4.4, .6, 2.6, 2.6, 2, 3, on=(j % 2,) if j in (1, 4, 5, 7) else ())
    for j in range(4):
        sash(e, 9+j*6, 1, 1.8, 2, 2, 2, on=(0,) if j == 1 else ())
    for x in (-37.6, -30.4):
        m.light(x, -21, 1.9, 2.3, "ffc27c")
    for y in (-14, 2, 15):
        m.light(-42.6, y, 1.9, 2.1, "ffc27c")
    # Two larger condensers and a scatter of vents noted from above.
    for x, y, a, h in ((-34.1, 9.8, 1.8, 1.1), (-34.7, -6.4, 1.9, 1.3)):
        unit(m, x, y, 5, a, a, h)
    if m.detail:
        for x, y in ((-38.7, 12.5), (-37.4, 14.2), (-32, 12.7), (-31.4, 5.9), (-39, 1.6),
                     (-34, -.6), (-39.2, -8.6), (-37.9, -10.8), (-39.4, -12.4), (-29.5, -4)):
            m.box(x, y, 5, .8, .8, .55, "8d908b", bottom=False)
        railing(m, (-43.7, -22.2), (-26.8, -22.2), .12)


def patio(m):
    """Open slot between the cafe and the pub, with lean-to shelters behind."""
    block(m, -26.6, -14.6, 10.2, 18.5, 4.6, 4.6, "a08b74", "8e9191")
    block(m, -12.4, -9.1, 10.2, 18.8, 3.5, 3.5, "85786a", "a5a7a2")
    awning(m, -23.1, -2.5, 4.05, 4.3, 6.5, "3f5fa8")
    awning(m, -23, 5, 3.75, 4.1, 7.6, "6d5a50")
    for x, y in ((-25, -5.4), (-25, .5), (-24.8, 1.6), (-24.8, 8.4)):
        m.box(x, y, BASE, .16, .16, 5.6, INK, bottom=False)
    m.light(-23.8, -2.4, 2.5, 2.4, "ffb469", True)
    m.light(-23.8, 5.2, 2.4, 2.3, "ffb469", True)
    # Side stair up to the raised pub door.
    if m.detail:
        for j in range(4):
            m.box(-21.9, -18.3+j*.5, BASE, 2, .5, -BASE-.3+j*.2, CONCRETE, bottom=False)
    m.box(-21.9, -15.6, BASE, 2, 1.8, -BASE+.45, CONCRETE, bottom=False)


def pub(m):
    """Long buff brick warehouses at 214 West Fourth behind a loading dock."""
    buff = brick("c39d69")
    pale = brick("d0b184")
    block(m, -20.9, -7.5, -18.8, 10, 5.6, 5.05, buff, MEMBRANE)
    block(m, -7.5, .1, -18.8, 20.3, 5.4, 4.8, pale, "d3d2cb")
    for a, b, z, c in ((-20.9, -7.5, 5.55, "8d8576"), (-7.5, .1, 5.35, "a59478")):
        m.box((a+b)/2, -18.62, z, b-a+.1, .42, .42, c, bottom=False)
    m.box(-20.75, -4.4, 5.0, .3, 28.4, .86, buff, top="8d8576", bottom=False)
    m.box(-7.5, -4.4, 5.0, .3, 28.4, .78, buff, top="8d8576", bottom=False)
    m.box(-.05, .75, 4.75, .3, 38.4, .84, pale, top="8d8576", bottom=False)
    # Continuous loading dock with a rough concrete face.
    m.box(-10.4, -20.5, BASE, 21, 3.4, -BASE+.45, CONCRETE, bottom=False)
    railing(m, (-20.9, -22.1), (-9, -22.1), .45)
    railing(m, (-5.2, -22.1), (.1, -22.1), .45)
    s = m.wall((-20.9, -18.8), (-7.5, -18.8))
    shopfront(s, 3.55, .45, 6.2, 3.4, 4, "d9cba6", on=(1,), door=(3,))
    shopfront(s, 8.5, .45, 3, 3.2, 2, metal("4c4168"), door=(1,))
    shopfront(s, 11.7, .45, 2.8, 3.1, 2, metal("3d7250"), on=(0,))
    for u in (1.3, 3.6, 5.9, 9, 11.8):
        gooseneck(m, s, u, 4.45)
    t = m.wall((-7.5, -18.8), (.1, -18.8))
    shopfront(t, 3.8, .45, 6.4, 2.9, 4, metal("544638"), on=(0, 2), door=(1,))
    awning(m, -3.7, -20.5, 3.45, 7, 3.4, metal("4a4250"))
    m.light(-3.7, -21, 1.9, 2.4, "ffbd76")
    w = m.wall((-20.9, 10), (-20.9, -18.8))
    for j in range(6):
        w.box(1.2+j*5.25, BASE, .55, .3, 6.9, buff, .13)
    w.panel(26.2, .45, 1.5, 2.7, metal("3f3d5c"), .09)
    sash(w, 14.4, 1.6, 1.8, 1.9, 2, 2, on=(1,))
    n = m.wall((.1, 20.3), (-7.5, 20.3))
    n.panel(3.8, .75, 2.4, 2.8, metal("6d675d"), .08)
    # Rooftop plant follows the taller returns in the laser survey.
    for x, y, a, b, h in ((-13.3, 4.9, 2.4, 2.6, 1.05), (-16.8, -7.2, 2.4, 2, 1.1),
                          (-14, -9.2, 2.6, 2, 1.1), (-4.2, -7.3, 2.6, 1.9, 1.05),
                          (-4.3, 11, 2.2, 2, .95)):
        unit(m, x, y, 5.0, a, b, h)
    if m.detail:
        for x, y in ((-18.2, 1.8), (-17.7, 7.4), (-9.9, 1), (-11.8, -15.6), (-5.4, 16),
                     (-2, 5), (-5.7, .7), (-3.2, -14.3), (-18, -13.6)):
            m.box(x, y, 5, .9, .9, .85, "8f918c", bottom=False)


def courtyard(m):
    """Pale sheets cover the former open court. Its mouth stays open to the street."""
    fabric = "d9dad6"
    rows = ((-18.3, -13.2, fabric), (-13.2, 7.4, "b3babd"), (7.4, 12.3, fabric))
    for a, b, paint in rows:
        # High side against the brick front to the east.
        west, east = 5.65, 7.35
        m.quad((.1, a, west), (7.6, a, east), (7.6, b, east), (.1, b, west), paint)
        m.quad((.1, b, west-.08), (7.6, b, east-.08), (7.6, a, east-.08), (.1, a, west-.08),
               "8d8f8b")
    block(m, .1, 7.6, 12.3, 20.3, 4.7, 4.7, "9d8d79", MEMBRANE)
    m.beam((.1, -18.2, 5.48), (7.6, -18.2, 7.18), .13, INK, 4)
    # Bar at the back of the court and strings of small lamps.
    back = m.wall((.1, 3.4), (7.6, 3.4))
    back.box(3.75, BASE, 7.5, .3, 6.6, "675442")
    for u in (1.7, 3.9, 6.1):
        back.panel(u, .9, 1.25, 1.7, warm("6a4c33"), .24)
    for y in (-15.5, -9.5, -3.5):
        m.light(3.8, y, 2.5, 2.7, "ff9e58", True)
        if m.detail:
            m.wire((.2, y, 4.6), (3.8, y, 2.75), .025, INK)
            m.wire((3.8, y, 2.75), (7.5, y, 4.6), .025, INK)
    # Iron gate and stone cheek walls at the top of the sunken stair.
    for x in (.75, 6.95):
        m.box(x, -18.7, BASE, 1.1, .7, 2.75, ashlar("a99c86"))
    railing(m, (1.3, -18.7), (6.4, -18.7), -.2)


def tall_front(m):
    """The taller narrow brick front beside the corner building."""
    face = brick("b8ab88")
    block(m, 7.6, 15.5, -18.8, 20.3, 9.75, 9.05, face, MEMBRANE)
    m.box(11.55, -18.6, 9.7, 7.9, .44, .5, "9c9176", bottom=False)
    m.box(7.75, .9, 9.0, .3, 38.6, 1.0, face, top="9c9176", bottom=False)
    s = m.wall((7.6, -18.8), (15.5, -18.8))
    s.box(3.95, 8.6, 7.9, .3, .22, "9c9176", .12)
    for j in range(4):
        sash(s, 1.35+j*1.73, 5.6, .85, 2.35, 1, 3, on=(0,) if j == 2 else ())
    shopfront(s, 3.95, .4, 6.8, 3.4, 4, metal("3c4d43"), on=(1,), door=(2,))
    m.box(11.55, -20.5, BASE, 7.9, 3.4, -BASE+.4, CONCRETE, bottom=False)
    awning(m, 11.55, -20.5, 3.95, 7.8, 3.4, metal("3f6552"))
    for x in (8, 15.1):
        m.box(x, -22, .4, .13, .13, 3.6, INK, bottom=False)
    m.light(11.5, -21, 2.2, 2.6, "ffc788")
    n = m.wall((15.5, 20.3), (7.6, 20.3))
    for u in (2, 5.9):
        sash(n, u, 5.4, 1.5, 1.9, 2, 2)
    n.panel(4, 1, 2.6, 2.8, metal("6d675d"), .08)
    # Roof trellis visible above the parapet.
    for x in (8.6, 14.6):
        for y in (-8, -4.2):
            m.box(x, y, 9.3, .16, .16, 1.75, INK, bottom=False)
    for y in (-8, -4.2):
        m.box(11.6, y, 11, 6.8, .18, .16, INK)
    for j in range(9 if m.detail else 4):
        m.box(8.6+6*j/(8 if m.detail else 3), -6.1, 11.16, .13, 4.8, .12, INK)
    unit(m, 13.2, 14, 9.15, 2.1, 1.8, .9)
    m.box(11, -11.7, 9.6, 1.4, 1.8, .4, "777d7c", bottom=False)


def corner(m):
    """Former transfer warehouse at 400 Colorado with its L-shaped tiled slope."""
    cream = "e5dcc6"
    tile = metal("333c40")
    x0, x1, y0, y1 = 15.5, 43.7, -18.8, .6
    deck = 9.75
    plan = [(x0, y0), (x1, y0), (x1, y1), (37.9, y1), (37.9, -4.7), (x0, -4.7)]
    m.prism(plan, BASE, deck, cream, cap="c4bfae")
    # Two outer slopes. Their back edges rise from the flat roof to one ridge.
    a, b, c = (x0, -19.7, 9.55), (44.6, -19.7, 9.55), (44.6, .6, 9.55)
    p, q = (25.2, -9.5, 12.8), (35.9, -9.5, 12.8)
    m.quad(a, b, q, p, tile)
    m.tri(b, c, q, tile)
    for u, v in ((p, a), (q, p), (c, q)):
        m.quad((*u[:2], 9.5), (*v[:2], 9.5), v, u, "77756c")
    # Pale eaves with a timber soffit.
    for (u, v), (s, t) in ((a[:2], b[:2]), (b[:2], c[:2])):
        e = m.wall((u, v), (s, t))
        e.box(e.length/2, 9.33, e.length, .16, .24, "efe8d8", -.08)
        if m.detail:
            for j in range(round(e.length/1.15)):
                e.box(.6+j*1.15, 9.2, .13, .75, .16, "d8ccb3", -.45)
    m.quad((x0, -18.8, 9.32), (44.5, -18.8, 9.32), (44.5, -19.6, 9.32), (x0, -19.6, 9.32), "cabfa8")
    m.quad((43.7, .6, 9.32), (44.5, .6, 9.32), (44.5, -18.8, 9.32), (43.7, -18.8, 9.32), "cabfa8")
    if m.detail:
        m.beam((44.6, -19.7, 9.6), (35.9, -9.5, 12.83), .11, "596469", 4)
        for k in range(1, 8):
            t = k/8
            y, z = -19.7+10.2*t, 9.6+3.25*t
            m.beam((15.5+9.7*t, y, z), (44.6-8.7*t, y, z), .045, "56636a", 3)
            x = 44.6-8.7*t
            m.beam((x, y, z), (x, .6-10.1*t, z), .045, "56636a", 3)
    south, east = m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1))
    # Black tile plinth, then a broad band of steel sash around the corner.
    for w in (south, east):
        w.panel(w.length/2, BASE, w.length, 3.35, metal("2f3133"), .05)
        w.box(w.length/2, 5.12, w.length, .12, .16, "f1ebdc", .06)
    sash(south, 16.75, 5.45, 22.6, 3.4, 14, 4, on=(1, 4, 5, 9, 12))
    sash(east, 7.45, 5.45, 14.6, 3.4, 9, 4, on=(1, 3, 7))
    for j, (u, wide) in enumerate(((2.4, .8), (4.6, 1.8), (7.1, .8), (9.1, .8), (11.9, 2.1),
                                   (17.7, 2.1), (20.8, .9))):
        if wide > 1:
            south.arch(u, 1.75, wide, 2.7, INK, .1, 6 if m.detail else 3)
            south.arch(u, 1.87, wide-.24, 2.46, AMBER if j == 4 else DARK, .17, 6 if m.detail else 3)
        else:
            south.panel(u, 1.75, wide, 2.45, INK, .1)
            south.panel(u, 1.87, wide-.2, 2.2, AMBER if j == 2 else DARK, .17)
    sash(east, 9.3, 1.5, 7.8, 2.9, 7, 3, on=(1, 2, 5))
    # Corner entrance beneath a rounded black canopy.
    south.panel(26.7, .8, 2.3, 2.8, warm("6e5337"), .13)
    east.panel(1.6, .8, 2.1, 2.8, warm("6e5337"), .13)
    if m.detail:
        for w, s in ((south, 26.7), (east, 1.6)):
            w.panel(s, .8, .12, 2.8, INK, .19)
    m.column(43.4, -18.5, 3.72, 3.35, .5, metal("26282a"), 20 if m.detail else 12)
    m.cap([(x, y) for x, y in reversed(rectangle(43.5, -18.6, 4.3, 4.3))], 3.7, "756a5a")
    for x, y in ((41, -20.2), (45, -16.2)):
        m.light(x, y, 2.6, 2.6, "ffd59a", True)
    # The old dock wraps both streets.
    m.box(30.85, -20.5, BASE, 30.7, 3.4, -BASE+.75, CONCRETE, bottom=False)
    m.box(44.95, -9.1, BASE, 2.5, 19.4, -BASE+.75, CONCRETE, bottom=False)
    railing(m, (15.5, -22.1), (42.4, -22.1), .75)
    railing(m, (46.1, -17), (46.1, .6), .75)
    for j in range(3):
        m.box(44.7, -22.5-.34*j, BASE, 2.8, .34, -BASE+.5-.25*j, CONCRETE, bottom=False)
    # Flat roof returns and equipment behind the slope.
    for x, y, a, b, h in ((18.2, -9.4, 1.7, 3, .7), (30.7, -7.2, 2.7, 2.3, 1.75),
                          (34, -6.6, 2.2, 1.8, 1.0), (27, -6.8, 2.2, 1.7, .9)):
        unit(m, x, y, deck, a, b, h)
    # Lower service roof between the two occupied blocks.
    block(m, 15.5, 37.9, -4.7, 1, 5.6, 5.75, "a59d8d", "777a77")
    for x, y, a, b, h in ((21.6, -3, 3.6, 2, 1.7), (27, -2.6, 2.6, 1.9, 1.2),
                          (31.5, -2.7, 2, 2, 1), (35, -2.6, 2.4, 2, .95)):
        unit(m, x, y, 5.7, a, b, h, vents=2 if a > 3 else 1)


def north_block(m):
    """Two-storey neighbour at 404 Colorado and its service wing."""
    stone = masonry("bca98c")
    x0, x1, y0, y1 = 29.6, 43.7, 1, 20.3
    m.prism(rectangle(36.65, 10.65, 14.1, 19.3), BASE, 7.6, stone, cap="deddd5")
    coping(m, x0, x1, y0, y1, 7.6, .35, "d2c5ab")
    # The monitor ridge runs east to west.
    for a, b, za, zb in ((6.4, 10.4, 7.6, 10.6), (14.2, 10.4, 7.6, 10.6)):
        pts = [(32.5, a, za), (39.9, a, za), (39.9, b, zb), (32.5, b, zb)]
        m.quad(*(pts if a < b else [pts[k] for k in (1, 0, 3, 2)]), "ab9b83")
    m.tri((39.9, 6.4, 7.6), (39.9, 14.2, 7.6), (39.9, 10.4, 10.6), stone)
    m.tri((32.5, 14.2, 7.6), (32.5, 6.4, 7.6), (32.5, 10.4, 10.6), stone)
    block(m, 23, 29.6, 1.6, 18, 7.4, 7.3, "9a8a77", "8e857a")
    m.box(21.4, 6, BASE, 3.2, 6, 6.3, "8c8071", top="a9aaa5", bottom=False)
    m.box(21.4, 14, BASE, 3, 4.6, 6.1, "7f7568", top="96908a", bottom=False)
    for x, y, a, b, h in ((25.3, 14.4, 2.3, 3.4, 1.25), (25.3, 7, 2.3, 3.4, 1.35),
                          (31.6, 17.6, 2.6, 1.6, .9), (38.2, 17.6, 1.7, 2.5, .95),
                          (41, 17.4, 1.7, 2.6, 1.45), (32, 3.6, 1.6, 2.4, .85),
                          (35, 3.7, 1.7, 2.4, 1), (41, 3.6, 1.7, 2.6, 1.45)):
        unit(m, x, y, 7.6 if x > 29.6 else 7.4, a, b, h)
    e = m.wall((x1, y0), (x1, y1))
    n = m.wall((x1, y1), (x0, y1))
    for j in range(5):
        u = 2.1+j*3.77
        sash(e, u, 4.55, 2, 2, 2, 2, on=(0,) if j in (1, 4) else ())
        sash(e, u, 1.35, 2.5, 2.35, 3, 2, on=(1,) if j in (0, 3) else ())
    e.box(9.65, 4.05, 19.3, .28, .22, "d9cdb4", .12)
    for j in range(3):
        sash(n, 2.7+j*4.3, 4.6, 1.6, 1.8, 2, 2, on=(0,) if j == 1 else ())
    m.box(44.55, 10.6, BASE, 1.7, 19.4, -BASE+1.1, CONCRETE, bottom=False)
    awning(m, 44.7, 8.6, 3.85, 2, 4.4, INK)
    m.light(44.9, 8.6, 2.2, 2.3, "ffcf92")


def build(m):
    cafe(m)
    patio(m)
    pub(m)
    courtyard(m)
    tall_front(m)
    corner(m)
    north_block(m)
