"""Coffin-Redington Building, 1937, now Embarcadero Lofts. See source.json.

Local metres. +X runs along Beale Street away from Folsom, +Y faces Beale.
Elevations in this file are survey elevations. up() makes them local.
"""
from random import Random

from art import glass, lit, metal, warm, window

GROUND = 7.75                           # city relief at the anchor
W, E, S, N = -30.5, 21.1, -21.1, 20.6   # main block wall planes
AE, AS, AN = 42.1, -16.1, -.25          # 1940s rear addition

PLACE = dict(
    name="Coffin-Redington Building",
    at=[-122.3926541, 37.7882036], angle=-45.1, group="building", order=95,
    view=[3, 0, 10, 18.75, 55, 172], detail=60,
    replace=[[[-30.8, -21.4], [26.6, -21.4], [26.6, -19.2], [32, -19.2],
              [32, -16.4], [42.4, -16.4], [42.4, 0], [21.4, 0], [21.4, 20.9], [-30.8, 20.9]]],
)

ORANGE, SHADE, BASE, BASE_SHADE = "d8924f", "bd7a41", "a7623f", "8d5136"
MAROON, WAVE, GREEN, GREEN_DARK = "70403a", "a0604a", "48514a", "39413c"
FRAME = "454a48"
ROOF, TERRACE, GREY_ROOF, PIT = "cfcac0", "aa9a8a", "a9a59d", "55504b"
PANES = ("5f7078", "6c7d83", "55656e", "7a878a")
CURTAIN = "b9bab2"

BELT, HEAD = 13.7, 23.3
SILLS = (13.7, 17.3, 20.95)
FLOORS = tuple(zip(SILLS, (16.0, 19.5, HEAD)))

# Pier edges read from the laser returns, one list per street wall.
FOLSOM = [(-21.1, -19.5), (-17.2, -15.2), (-11.1, -9.5), (-6.1, -4.5), (-1.1, .5),
          (4., 5.9), (9.4, 11.), (14.4, 16.9), (19., 20.6)]
BEALE = [(-30.5, -28.5), (-26.6, -24.6), (-21., -19.4), (-15.6, -14.), (-10.6, -9.),
         (-5.6, -4.), (-.6, 1.), (4.4, 6.), (9.6, 11.2), (14.9, 17.1), (19.4, 21.1)]
REAR = [(-.25, .5), (3.9, 5.5), (9., 10.6), (13.5, 16.), (18.9, 20.6)]
ADD_NORTH = [(21.1, 22.), (25.9, 27.5), (30.9, 32.4), (35.9, 37.5), (40.9, 42.1)]
ADD_EAST = [(-16.1, -15.3), (-11.6, -10.), (-6.6, -5.), (-1.2, -.25)]


def up(z):
    return z-GROUND


def build(m):
    near = m.detail

    def wall(a, b, name):
        w = m.wall(a, b)
        w.name = name
        # Convert the shared east or north coordinate to distance along the wall.
        horizontal = abs(b[0]-a[0]) > abs(b[1]-a[1])
        start, end = (a[0], b[0]) if horizontal else (a[1], b[1])
        w.at = (lambda c: c-start) if end > start else (lambda c: start-c)
        return w

    def spans(w, piers):
        pts = sorted(tuple(sorted((w.at(a), w.at(b)))) for a, b in piers)
        return [(p[1], q[0]) for p, q in zip(pts, pts[1:])]

    def face(w, z0, z1, holes, tint, shade, out=0., deep=.3):
        """A wall sheet around its openings, with a return on every opening."""
        cuts = sorted({0., w.length} | {s for h in holes for s in h[:2]})
        cuts[0], cuts[-1] = -out, w.length+out          # close proud corners
        for a, b in zip(cuts, cuts[1:]):
            z = z0
            for h in sorted((h for h in holes if h[0] < b-.01 and h[1] > a+.01), key=lambda h: h[2]):
                if h[2] > z+.01:
                    w.panel((a+b)/2, up(z), b-a, h[2]-z, tint, out)
                z = h[3]
            if z < z1-.01:
                w.panel((a+b)/2, up(z), b-a, z1-z, tint, out)
        for h in holes:
            a, b, lo, hi = h[:4]
            lo, hi, back = up(lo), up(hi), -(h[4] if len(h) > 4 else deep)
            m.quad(w.pt(a, lo, out), w.pt(a, lo, back), w.pt(a, hi, back), w.pt(a, hi, out), shade)
            m.quad(w.pt(b, lo, back), w.pt(b, lo, out), w.pt(b, hi, out), w.pt(b, hi, back), shade)
            m.quad(w.pt(a, lo, out), w.pt(b, lo, out), w.pt(b, lo, back), w.pt(a, lo, back), shade)
            m.quad(w.pt(a, hi, back), w.pt(b, hi, back), w.pt(b, hi, out), w.pt(a, hi, out), shade)

    def sash(w, a, b, lo, hi, out=-.3, chance=.2, parts=3, rows=3):
        """Industrial steel sash. The same rooms are lit at both scales."""
        rng = Random(f"{w.name}/{a:.1f}/{lo:.1f}")
        roll, tone = rng.random(), rng.choice(PANES)
        if roll < chance:
            tint = rng.choice((window, warm))(rng.choice(("8b8371", "7d7a6d", "958a74")))
        elif roll > .8:
            tint = CURTAIN
        else:
            tint = glass(tone)
        w.panel((a+b)/2, up(lo), b-a, hi-lo, tint, out)
        if near:
            for i in range(1, parts):
                w.panel(a+(b-a)*i/parts, up(lo), .13, hi-lo, FRAME, out+.04)
            for i in range(1, rows):
                w.panel((a+b)/2, up(lo+(hi-lo)*i/rows), b-a, .055, FRAME, out+.03)
            for i in range(parts):
                w.panel(a+(b-a)*(i+.5)/parts, up(lo), .055, hi-lo, FRAME, out+.03)

    def bays(w, openings):
        """Three storeys of sash with dark panelled bands between."""
        for a, b in openings:
            for lo, hi in FLOORS:
                sash(w, a, b, lo, hi)
            for lo, hi in zip((16., 19.5), SILLS[1:]):
                w.panel((a+b)/2, up(lo), b-a, hi-lo, GREEN, -.2)
                m.quad(w.pt(a, up(hi), -.2), w.pt(b, up(hi), -.2), w.pt(b, up(hi), -.3), w.pt(a, up(hi), -.3), GREEN)
                m.quad(w.pt(a, up(lo), -.3), w.pt(b, up(lo), -.3), w.pt(b, up(lo), -.2), w.pt(a, up(lo), -.2), GREEN_DARK)
                if near:
                    for i in range(1, 3):
                        w.panel(a+(b-a)*i/3, up(lo+.1), .08, hi-lo-.2, GREEN_DARK, -.17)
                    w.panel((a+b)/2, up(hi-.24), b-a, .07, GREEN_DARK, -.17)

    def flutes(w, piers):
        if near:
            for p in piers:
                s = (w.at(p[0])+w.at(p[1]))/2
                for d in (-.36, -.12, .12, .36):
                    w.panel(s+d, up(BELT+.3), .09, HEAD-BELT-.3, SHADE, .03)

    def band(w, z0, z1, out, tint, a=None, b=None):
        """A projecting course, open at the back."""
        a, b = -out if a is None else a, w.length+out if b is None else b
        lo, hi = up(z0), up(z1)
        w.panel((a+b)/2, lo, b-a, hi-lo, tint, out)
        m.quad(w.pt(a, hi, out), w.pt(b, hi, out), w.pt(b, hi, 0), w.pt(a, hi, 0), tint)
        m.quad(w.pt(a, lo, 0), w.pt(b, lo, 0), w.pt(b, lo, out), w.pt(a, lo, out), tint)
        for s, i, o in ((a, 0, out), (b, out, 0)):
            m.quad(w.pt(s, lo, i), w.pt(s, lo, o), w.pt(s, hi, o), w.pt(s, hi, i), tint)

    def scallops(w, a, b):
        """Plain half rounds stand in for the 1937 cornice ornament."""
        if near:
            n = round((b-a)/.95)
            r = (b-a)/n*.42
            for i in range(n):
                s, z = a+(i+.5)*(b-a)/n, up(24.2)
                m.quad(w.pt(s-r, z, .17), w.pt(s+r, z, .17), w.pt(s+r*.6, z+.42, .17), w.pt(s-r*.6, z+.42, .17), WAVE)

    def rim(ring, inner, roof, top, deck, cope, holes=()):
        m.cap(ring, up(top), cope, [inner[::-1]])
        m.sides(inner[::-1], up(roof), inner[::-1], up(top), SHADE)
        m.cap(inner, up(roof), deck, holes)

    def rect(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    def house(x0, y0, x1, y1, z0, z1, tint=ORANGE, top=GREY_ROOF):
        m.box((x0+x1)/2, (y0+y1)/2, up(z0), x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)

    # Main block.
    west = wall((W, N), (W, S), "folsom")
    north = wall((E, N), (W, N), "beale")
    east = wall((E, S), (E, N), "rear")
    south = wall((W, S), (E, S), "side")

    for w, piers in ((west, FOLSOM), (north, BEALE)):
        slots = spans(w, piers)
        face(w, BELT, 25.05, [(a, b, BELT, HEAD) for a, b in slots], ORANGE, SHADE)
        bays(w, slots)
        flutes(w, piers)
    slots = [(a, b) for a, b in spans(east, REAR)]
    face(east, BELT, 25.05, [(a, b, BELT, HEAD) for a, b in slots], ORANGE, SHADE)
    bays(east, slots)
    flutes(east, REAR[1:])

    # Folsom ground floor. Bay 4 from Beale holds the main door, bay 7 a small one.
    holes = []
    for i, (a, b) in enumerate(spans(west, FOLSOM)):
        if i == 3:
            holes.append((west.at(4.45), west.at(.45), 6., 12.7, 1.5))
        elif i == 6:
            holes.append((west.at(-12.1), west.at(-14.2), 6., 11.2, .7))
        else:
            holes.append((a+.1, b-.1, 8.55, 12.65))
            sash(west, a+.1, b-.1, 8.55, 12.65, rows=2, chance=.3)
    face(west, 5., BELT, holes, BASE, BASE_SHADE, .05)
    a, b = holes[3][:2]
    street = 7.1
    west.panel((a+b)/2, up(6.), b-a, 6.7, glass("46545a"), -1.5)
    west.panel((a+b)/2, up(10.1), b-a-.8, 1.9, window("8f8168"), -1.44)
    if near:
        # Stepped bands of the deep doorway, without their relief ornament.
        for k, tint in enumerate((BASE, MAROON, WAVE)):
            o, d = -.3-.4*k, .12+.14*k
            for s in (a+d/2, b-d/2):
                west.panel(s, up(6.), d, 6.7, tint, o)
            west.panel((a+b)/2, up(12.7-d), b-a, d, tint, o)
        for s in (a+.55, (a+b)/2-.75, (a+b)/2+.75, b-.55):
            west.panel(s, up(6.), .12, 6.4, FRAME, -1.38)
        for z in (9.7, 12.05):
            west.panel((a+b)/2, up(z), b-a-.9, .16, FRAME, -1.37)
    for s in (a-.35, b+.35):
        west.box(s, up(5.), .5, .2, 8., BASE, .1)
    band(west, 12.75, 13.05, .26, MAROON, a-.6, b+.6)
    a, b = holes[6][:2]
    west.panel((a+b)/2, up(6.), b-a, 5.2, "633f2e", -.7)
    west.panel((a+b)/2, up(10.05), b-a-.5, .8, warm("9a8765"), -.66)
    band(west, 11.2, 11.55, .28, MAROON, a-.2, b+.2)

    # Beale ground floor. The four bays at the far end open onto a deck.
    holes = []
    for i, (a, b) in enumerate(spans(north, BEALE)[::-1]):
        if i == 5:
            a, b = north.at(-1.2), north.at(-3.5)
            holes.append((a, b, 6., 10.1, .7))
            north.panel((a+b)/2, up(6.), b-a, 4.1, "633f2e", -.7)
            north.panel((a+b)/2, up(9.2), b-a-.4, .65, warm("9a8765"), -.66)
            band(north, 10.1, 10.45, .28, MAROON, a-.2, b+.2)
        elif i > 5:
            holes.append((a, b, 8.3, 12.55, .9))
            north.panel((a+b)/2, up(8.3), b-a, 4.25, "3f3a36", -.9)
            north.panel((a+b)/2, up(11.2), b-a, 1.35, "7a756b", -.35)
            if near:
                north.panel((a+b)/2, up(8.3), b-a, 1.6, warm("82694c"), -.86)
        else:
            holes.append((a+.1, b-.1, 8.4, 12.65))
            sash(north, a+.1, b-.1, 8.4, 12.65, rows=2, chance=.3)
    face(north, 5., BELT, holes, BASE, BASE_SHADE, .05)

    def pairs(w, piers, lo, hi, holes, wide=1.25, **kw):
        """Two short windows centred over each bay."""
        for a, b in spans(w, piers):
            mid, half = (a+b)/2, (b-a)/4+.05
            for s in (mid-half, mid+half):
                holes.append((s-wide/2, s+wide/2, lo, hi))
                sash(w, s-wide/2, s+wide/2, lo, hi, parts=2, rows=3, **kw)

    def dock(w, piers, holes):
        """Glazed doors in the old loading openings."""
        for a, b in spans(w, piers):
            mid = (a+b)/2
            holes.append((mid-1.4, mid+1.4, 6., 9.7))
            sash(w, mid-1.4, mid+1.4, 6., 9.7, parts=4, rows=2, chance=.5)

    holes = []
    pairs(east, REAR[:4], 11.25, 12.6, holes)
    dock(east, REAR[:4], holes)
    a, b = east.at(16.), east.at(18.9)
    holes.append((a-.6, b+.3, 8.3, 12.4, .9))
    east.panel((a+b)/2-.15, up(8.3), b-a+.9, 4.1, "3f3a36", -.9)
    east.panel((a+b)/2-.15, up(11.1), b-a+.9, 1.3, "7a756b", -.35)
    face(east, 5., BELT, holes, BASE, BASE_SHADE, .05)

    # Lot-line wall. Its window columns come from gaps in the laser returns.
    columns = [(-29.5, -25.4), (-21.2, -20.3), (-18.3, -16.4), (-14.3, -10.2), (-6.9, -5.1),
               (-3.9, -2.4), (.7, 3.1), (5.8, 10.4), (11.2, 15.2), (17.2, 19.3)]
    holes = [(a-W, b-W, lo, hi, .2) for a, b in columns for lo, hi in FLOORS]
    for a, b, lo, hi, _ in holes:
        sash(south, a, b, lo, hi, -.2, parts=3 if b-a > 3 else 2 if b-a > 1.2 else 1, rows=2)
    face(south, 12.7, 25.05, holes, ORANGE, SHADE)
    openings = [(5.8-W, 10.4-W, 10., 12.7, .5), (-9.4-W, -4.5-W, 7.6, 10.3, .8)]
    face(south, 5., 12.7, openings, ORANGE, SHADE)
    for a, b, lo, hi, d in openings:
        south.panel((a+b)/2, up(lo), b-a, hi-lo, metal("5b5753"), -d)

    # Belt course and cornice turn the three finished sides.
    for w in (west, north, east):
        end = east.at(-.25) if w is east else None
        band(w, 13.15, BELT, .25, MAROON, end)
        band(w, 24.05, 24.8, .15, MAROON, end)
    scallops(west, .3, west.length-.3)
    scallops(north, .3, north.length-.3)
    scallops(east, east.at(15.5), east.length-.3)
    band(south, 24.6, 25.05, .08, MAROON, 0, south.length)

    # Terrace, set-back penthouse and two light courts.
    courts = [rect(-13.4, -3.2, -5., -1.4), rect(.9, -3.2, 9.3, -1.4)]
    voids = [c[::-1] for c in courts]
    rim(rect(W, S, E, N), rect(W+.45, S+.45, E-.45, N-.45), 24.05, 25.05, TERRACE, MAROON, voids)
    ring = [(-25.9, -16.4), (16.3, -16.4), (16.3, -9.), (20.9, -9.), (20.9, 3.4), (16.3, 3.4),
            (16.3, 16.1), (-25.9, 16.1)]
    inner = [(-25.6, -16.1), (16., -16.1), (16., -8.7), (20.6, -8.7), (20.6, 3.1), (16., 3.1),
             (16., 15.8), (-25.6, 15.8)]
    m.sides(ring, up(24.05), ring, up(28.5), ORANGE)
    rim(ring, inner, 28.05, 28.5, ROOF, MAROON, voids)
    for court, void in zip(courts, voids):
        m.sides(void, up(12.85), void, up(28.05), "c3a78a")
        m.cap(court, up(12.85), PIT)
        x0, y0, x1, y1 = court[0][0], court[0][1], court[2][0], court[2][1]
        for y in (y0-.12, y1+.12):
            house(x0-.24, y-.12, x1+.24, y+.12, 28.05, 29.1, SHADE, ORANGE)
        for x in (x0-.12, x1+.12):
            house(x-.12, y0, x+.12, y1, 28.05, 29.1, SHADE, ORANGE)
    pent = [wall(ring[7], ring[0], "pent-w"), wall(ring[6], ring[7], "pent-n"),
            wall(ring[5], ring[6], "pent-e"), wall(ring[0], ring[1], "pent-s")]
    for w in pent:
        band(w, 28., 28.5, .12, MAROON)
        count = round(w.length/5.3)
        for i in range(count):
            s = w.length*(i+.5)/count
            sash(w, s-1.75, s+1.75, 24.15, 27., .05, .25, 4, 2)

    # Stair and lift houses, duct run and small plant from the laser returns.
    house(14.6, -6.9, 21.0, -.1, 24.05, 33.15)
    house(14.4, -7.1, 21.2, .1, 33.15, 33.45, MAROON)
    house(15.5, -21., 21.05, -8.2, 24.05, 30.4)
    house(15.4, -21.15, 21.2, -8.1, 30.4, 30.75, MAROON)
    house(-14.5, 2.8, -2.5, 4.6, 28.05, 30.05, metal("b7b4ad"), "c7c4bc")
    house(-4.3, -4.1, -2.5, 2.8, 28.05, 30.05, metal("b7b4ad"), "c7c4bc")
    for x, y, h in ((-13.7, 8.7, 1.1), (-9.6, 10.6, .9), (-8.2, 7.4, 1.), (6.2, 6.6, 1.), (8.5, 2., .9)):
        house(x-.7, y-.6, x+.7, y+.6, 28.05, 28.05+h, metal("a8a8a4"))
    if near:
        for x, y in ((-28.2, 17.8), (-28.4, 7.), (-15., 18.5), (3., 18.5)):
            house(x-.8, y-.4, x+.8, y+.4, 24.05, 24.65, "8a5a42", "66774d")

    # Rear addition, one storey taller.
    side = wall((AE, AN), (E, AN), "add-north")
    end = wall((AE, AS), (AE, AN), "add-east")
    back = wall((E, AS), (AE, AS), "add-back")
    for w, piers in ((side, ADD_NORTH), (end, ADD_EAST)):
        slots = spans(w, piers)
        holes = [(a, b, BELT, HEAD) for a, b in slots]
        bays(w, slots)
        pairs(w, piers, 25.35, 27.1, holes)
        face(w, BELT, 28.65, holes, ORANGE, SHADE)
        holes = []
        pairs(w, piers, 11.25, 12.6, holes)
        dock(w, piers, holes)
        face(w, 5., BELT, holes, BASE, BASE_SHADE, .05)
        for z0, z1, out in ((13.15, BELT, .25), (24.4, 24.95, .18), (27.9, 28.65, .22)):
            if w is side:
                band(w, z0, z1, out, MAROON, -out, w.length)
            else:
                band(w, z0, z1, out, MAROON, 0, w.length)
    holes = [(a-E, b-E, lo, hi, .2) for a, b in ((27.4, 28.7), (33.4, 35.6), (37.6, 40.8))
             for lo, hi in FLOORS+((24.7, 26.6),) if not (a < 32 and lo < 16.1)]
    for a, b, lo, hi, _ in holes:
        sash(back, a, b, lo, hi, -.2, parts=2, rows=2)
    face(back, 5., 28.65, holes, ORANGE, SHADE)
    rim(rect(E, AS, AE, AN), rect(E+.35, AS+.35, AE-.35, AN-.35), 27.7, 28.65, GREY_ROOF, MAROON)
    house(28.4, -16., 31.9, -10.1, 27.7, 30.65)
    house(22.4, -19.1, 26.5, -14.4, 5., 31.42)
    house(26.5, -19.1, 31.9, -16.05, 5., 16., ORANGE)

    # Corrugated canopy over the old loading dock.
    iron, under = metal("6d5b52"), "57483f"
    def shed(a, b, c, d):
        """High edge a-b on the wall, low edge c-d at the drip."""
        hi, lo = up(10.75), up(10.15)
        m.quad((*a, hi), (*b, hi), (*c, lo), (*d, lo), iron)
        m.quad((*d, lo-.16), (*c, lo-.16), (*b, hi-.16), (*a, hi-.16), under)
        m.quad((*d, lo-.16), (*d, lo), (*c, lo), (*c, lo-.16), iron)
    shed((AE, AN), (E, AN), (E+2.4, 2.35), (AE+2.6, 2.35))
    shed((AE, AS), (AE, AN), (AE+2.6, 2.35), (AE+2.6, AS))
    shed((E, AN), (E, 14.3), (E+2.4, 14.3), (E+2.4, 2.35))
    m.tri((E, 14.3, up(10.59)), (E+2.4, 14.3, up(9.99)), (E+2.4, 14.3, up(10.15)), iron)
    m.tri((E, 14.3, up(10.59)), (E+2.4, 14.3, up(10.15)), (E, 14.3, up(10.75)), iron)

    for w, s, z, r in ((west, west.at(2.45), street+2.4, 5.), (west, west.at(-13.1), 9.8, 3.5),
                       (north, north.at(-2.35), 8.9, 3.5), (side, 5., 9.6, 5.), (side, 15., 9.6, 5.),
                       (east, east.at(7.3), 9.6, 5.)):
        x, y = w.xy(s, .9)
        m.light(x, y, up(z), r, "ffbf84")
