"""Sather Tower, the Campanile, at the University of California, Berkeley.

Levels and offsets are metres from USGS lidar returns, rotated 16.5 degrees
onto the tower's own axes. Local +Y is the entrance (north) side.
"""
from math import cos, sin, pi, tau
from art import ashlar, edges, leaf, lit, lit_stone, metal, rectangle, washed

PLACE = dict(name="Sather Tower", at=[-122.25781480, 37.87205811], angle=16.5,
             group="attraction", view=[0, 0, 48, 18.3, 62, -34], detail=36,
             anchor=[0, 0, 94], replace=[])

STONE = lit_stone("ddd8cc")
CURB = ashlar("cfcabd")
SHAFT = lit_stone("ddd8cb")
TRIM = lit_stone("ece7da")
GROOVE = "aaa598"
DARK = "343b3e"
BRONZE = metal("42685c")
SPIRE = washed("dfe6dc")
BASE, CORNICE, DECK, SILL = -1.6, 59.87, 60.25, 61.5
SPRING, CROWN, ROOF, PARAPET = 66.95, 67.7, 70.28, 72.75
BAYS = (-2.07, 0, 2.07)


def half(z):
    """Outer half width of the tapering shaft, fitted to the survey."""
    return 5.22-.0092*z


def square(r):
    return rectangle(0, 0, 2*r, 2*r)


def frame(m, r):
    """Four walls of a square, each with its centre at s=r."""
    return m.walls(square(r))


def slab(m, z, top, r, paint, r2=None):
    """A solid course around the tower, closed above and below."""
    m.prism(square(r), z, top, paint, roof=square(r if r2 is None else r2), bottom=True)


def shaft(m):
    # Corner piers stand .1 m proud of a long recessed centre panel on each face.
    top, edge = 57.85, 2.95
    for q in range(4):
        c, s = cos(q*pi/2), sin(q*pi/2)

        def p(across, z, back=0):
            y = -(half(z)-back)
            return (across*c-y*s, across*s+y*c, z)

        def sheet(a, b, lo, hi, back, paint, a2=None, b2=None):
            m.quad(p(a, lo, back), p(b, lo, back), p(b if b2 is None else b2, hi, back),
                   p(a if a2 is None else a2, hi, back), paint)

        sheet(-half(BASE), -edge, BASE, top, 0, SHAFT, a2=-half(top))
        sheet(edge, half(BASE), BASE, top, 0, SHAFT, b2=half(top))
        sheet(-edge, edge, BASE, top, .1, SHAFT)
        for e in (-1, 1):
            a, b = p(e*edge, BASE), p(e*edge, BASE, .1)
            d, f = p(e*edge, top), p(e*edge, top, .1)
            m.quad(*((b, a, d, f) if e > 0 else (a, b, f, d)), GROOVE)
            if m.detail:
                sheet(e*edge-.045-e*.14, e*edge+.045-e*.14, BASE, top, .085, GROOVE)
        # One slit window per floor, sills surveyed at an even 7.6 m rise.
        for i in range(7):
            z = 3.2+7.58*i
            if q == 2 and i == 0:
                continue
            sheet(-.25, .25, z, z+1.55, .07, DARK)
            if m.detail:
                sheet(-.36, .36, z-.16, z, .05, TRIM)
        if m.detail:
            # Broad granite courses, drawn as shallow shadow joints.
            for i in range(1, 38):
                z = i*1.516
                for a, b in ((-half(z), -edge-.02), (edge+.02, half(z))):
                    sheet(a, b, z, z+.045, -.008, GROOVE)
        clock(m, p)


def clock(m, p):
    """Bronze numerals and spruce hands mounted straight on the granite.
    Simple bars stand for the numerals. No lettering is reproduced."""
    hub, radius = 54.72, 2.59
    out = -.06

    def at(a, r, back=out, side=0):
        return p(r*sin(a)+side*cos(a), hub+r*cos(a)-side*sin(a), back)

    def bar(a, r0, r1, w0, w1, back):
        m.quad(at(a, r0, back, -w0), at(a, r0, back, w0),
               at(a, r1, back, w1), at(a, r1, back, -w1), BRONZE)
    strokes = (4, 1, 2, 3, 3, 2, 3, 4, 5, 3, 2, 3)
    for i in range(12):
        a = tau*i/12
        # Reverse winding is never needed: side increases to the viewer's right.
        if m.detail:
            n = strokes[i]
            for j in range(n):
                off = (j-(n-1)/2)*.15
                m.quad(at(a, 2.03, .04, off-.04), at(a, 2.03, .04, off+.04),
                       at(a, radius, .04, off+.04), at(a, radius, .04, off-.04), BRONZE)
        else:
            bar(a, 2.03, radius, .2, .2, .03)
    for a, length, w, back in ((tau*(10+10/60)/12, 1.45, .17, -.1), (tau*10/60, 2.25, .12, -.2)):
        bar(a, -.85, length*.8, w*.6, w, back)
        if m.detail:
            m.tri(at(a, length*.74, back, -w*1.9), at(a, length*.74, back, w*1.9), at(a, length, back), BRONZE)
            c = [at(a+pi+tau*i/8, .24, back) for i in range(8)]
            base = at(a, -.95, back)
            origin = at(0, 0, back)
            ring = [tuple(b+v-o for b, v, o in zip(base, w0, origin)) for w0 in c]
            for u, v in edges(ring):
                m.tri(base, v, u, BRONZE)
    if m.detail:
        ring = [at(tau*i/10, .33, -.24) for i in range(10)]
        for u, v in edges(ring):
            m.tri(at(0, 0, -.24), v, u, BRONZE)


def belfry(m):
    slab(m, 57.85, 59.2, 4.8, TRIM)
    slab(m, 59.2, 59.45, 4.85, STONE, 5.04)
    slab(m, 59.45, CORNICE, 5.05, TRIM)
    slab(m, CORNICE, DECK, 4.64, STONE)
    n = 8 if m.detail else 4
    thick = .7
    for x in (-1, 1):
        for y in (-1, 1):
            # Solid corner piers, 1.78 m wide, turn the four open arcades.
            m.box(x*3.74, y*3.74, DECK, 1.78, 1.78, 68.2-DECK, STONE, top=False, bottom=False)
            m.box(x*3.74, y*3.74, SILL-.16, 1.94, 1.94, .2, TRIM)
    for w in frame(m, 4.55):
        c = 4.55
        # Lower balustrade: rails with a post below each column.
        w.box(c, DECK, 5.7, .42, .2, STONE, -.22)
        w.box(c, SILL-.22, 5.7, .46, .22, TRIM, -.2)
        for x in (-1.035, 1.035):
            w.box(c+x, DECK, .62, .46, SILL-DECK-.2, STONE, -.2)
        for bay in BAYS:
            count = 5 if m.detail else 3
            for j in range(count):
                q = w.xy(c+bay+(j-(count-1)/2)*(.27 if m.detail else .45), -.2)
                if m.detail:
                    m.lathe(*q, [(.06, DECK+.2), (.11, DECK+.5), (.05, SILL-.4), (.09, SILL-.22)], TRIM, 5)
                else:
                    m.box(*q, DECK+.2, .17, .17, SILL-DECK-.42, TRIM, w.angle, top=False, bottom=False)
        # Two slender columns between the three openings.
        for x in (-1.035, 1.035):
            q = w.xy(c+x, -.35)
            m.column(*q, SILL, .27, SPRING-SILL-.4, TRIM, 10 if m.detail else 6, .23, cap=False)
            m.box(*q, SPRING-.42, .6, .66, .44, TRIM, w.angle)
            if m.detail:
                m.box(*q, SILL, .62, .62, .2, TRIM, w.angle)
        # Pierced arcade wall. Outer and inner sheets follow the round heads.
        r = .75
        for bay in BAYS:
            pts = [(c+bay-r*cos(pi*i/n), SPRING+r*sin(pi*i/n)) for i in range(n+1)]
            for (a, za), (b, zb) in zip(pts, pts[1:]):
                m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, 68.2), w.pt(a, 68.2), STONE)
                m.quad(w.pt(b, zb, -thick), w.pt(a, za, -thick), w.pt(a, 68.2, -thick), w.pt(b, 68.2, -thick), STONE)
                m.quad(w.pt(a, za, -thick), w.pt(b, zb, -thick), w.pt(b, zb), w.pt(a, za), GROOVE)
            if m.detail:
                outer = [(c+bay-(r+.17)*cos(pi*i/n), SPRING+(r+.17)*sin(pi*i/n)) for i in range(n+1)]
                for i in range(n):
                    m.quad(w.pt(*pts[i], .05), w.pt(*pts[i+1], .05), w.pt(*outer[i+1], .05), w.pt(*outer[i], .05), TRIM)
        for a, b in ((-2.85, -2.82), (-1.32, -.75), (.75, 1.32), (2.82, 2.85)):
            for out, sign in ((0, 1), (-thick, -1)):
                u, v = (a, b) if sign > 0 else (b, a)
                m.quad(w.pt(c+u, SPRING, out), w.pt(c+v, SPRING, out), w.pt(c+v, 68.2, out), w.pt(c+u, 68.2, out), STONE)
        if m.detail:
            # Safety grille, with rails at the three surveyed levels.
            for bay in BAYS:
                for j in range(6):
                    x = (j-2.5)*.25
                    q = c+bay+x
                    m.wire(w.pt(q, SILL, -.5), w.pt(q, SPRING+(r*r-x*x)**.5, -.5), .016, BRONZE)
                for z in (62.35, 65.1, 66.35):
                    m.wire(w.pt(c+bay-r, z, -.5), w.pt(c+bay+r, z, -.5), .022, BRONZE)
    # Bells hang in an open frame that remains visible through all four sides.
    for x in (-1.7, 1.7):
        m.box(x, 0, 64.9, .24, 4.4, .24, "a4573a")
        for y in (-1.7, 1.7):
            m.box(x, y, DECK, .24, .24, 64.7-DECK+.2, "a4573a", top=False, bottom=False)
    bells = [(-1.7, -1, .62), (-1.7, 1, .5), (1.7, -1, .5), (1.7, 1, .62), (0, 0, .95)]
    for x, y, r in bells:
        top = 64.85 if x else 66.4
        m.lathe(x, y, [(r, top-1.75*r), (r*.72, top-1.2*r), (r*.55, top-.35*r), (0, top)],
                metal("55796a"), 10 if m.detail else 6)
    m.box(0, 0, 66.3, 3.6, .24, .24, "a4573a")
    # Entablature, garland frieze and the deep upper cornice.
    slab(m, 68.2, 69.35, 4.64, STONE)
    slab(m, 69.35, 69.8, 4.74, TRIM, 5.1)
    slab(m, 69.8, ROOF, 5.23, TRIM)
    for w in frame(m, 4.64):
        w.panel(4.64, 68.24, 9.28, .13, GROOVE, .025)
        if m.detail:
            for j in range(11):
                s = 4.64+(j-5)*.82
                for k in range(4):
                    def drop(t):
                        return (s+(t/4-.5)*.7, 69.08-.24*sin(pi*t/4))
                    a, b = drop(k), drop(k+1)
                    m.quad(w.pt(a[0], a[1]-.13, .05), w.pt(b[0], b[1]-.13, .05),
                           w.pt(*b, .05), w.pt(*a, .05), GROOVE)
    # Oval frieze under the lower cornice, as plain medallions.
    if m.detail:
        for w in frame(m, 4.8):
            for j in range(13):
                s = 4.8+(j-6)*.7
                ring = [(s+.25*cos(tau*i/8), 58.72+.17*sin(tau*i/8)) for i in range(8)]
                for a, b in edges(ring):
                    m.tri(w.pt(s, 58.72, .03), w.pt(*a, .03), w.pt(*b, .03), GROOVE)


def crown(m):
    # Parapet with three pierced panels per side and a walkway behind it.
    m.box(0, 0, ROOF, 8.7, 8.7, 71.55-ROOF, STONE, top="b9b5aa", bottom=False)
    for w in frame(m, 4.62):
        c = 4.62
        w.box(c, 71.5, 6.7, .5, .2, STONE, -.25)
        w.box(c, 72.5, 6.7, .54, .25, TRIM, -.25)
        for x in (-3.05, -1.02, 1.02, 3.05):
            w.box(c+x, 71.7, .42, .46, .8, STONE, -.25)
        w.panel(c, ROOF, 9.24, 1.25, STONE, 0)
        if m.detail:
            for x in (-2.03, 0, 2.03):
                # Abstract crossed tracery stands in for the carved ornament.
                for a, b in ((-.75, .75), (.75, -.75)):
                    m.beam(w.pt(c+x+a, 71.75, -.25), w.pt(c+x+b, 72.45, -.25), .07, STONE, 4)
                m.column(*w.xy(c+x, -.25), 71.7, .13, .8, STONE, 6, cap=False)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*3.9, y*3.9, ROOF, 1.48, 1.48, PARAPET-ROOF, STONE, top=TRIM, bottom=False)
            q = (x*3.9, y*3.9)
            m.box(*q, PARAPET, 1.2, 1.2, .26, TRIM, bottom=False)
            m.prism(rectangle(*q, .98, .98), PARAPET+.26, 76.45, STONE, roof=rectangle(*q, .5, .5), cap=TRIM)
            flame = [(.17, 76.45), (.27, 76.75), (.24, 77.05), (.1, 77.5), (0, 77.8)]
            m.lathe(*q, flame if m.detail else flame[::2], BRONZE, 8 if m.detail else 5)

    def chamfered(r, c):
        return [(-r+c, -r), (r-c, -r), (r, -r+c), (r, r-c), (r-c, r), (-r+c, r), (-r, r-c), (-r, -r+c)]
    # Drum with cut corners, then a cornice and two steps to the pyramid.
    drum = chamfered(3.08, .68)
    m.prism(drum, 71.5, 74.65, SPIRE, cap=False)
    m.prism(drum, 74.65, 75.25, SPIRE, cap=False, roof=chamfered(3.42, .74))
    m.prism(chamfered(3.42, .74), 75.25, 75.62, TRIM)
    m.prism(chamfered(3.1, .6), 75.62, 76.12, SPIRE)
    m.prism(chamfered(2.82, .42), 76.12, 76.55, SPIRE)
    low, high = square(2.65), square(.68)
    m.prism(low, 76.55, 86.0, SPIRE, cap=False, roof=high)
    if m.detail:
        for w in frame(m, 3.08):
            w.panel(3.08, 71.6, .75, 1.75, DARK, .03)
        # Raised hip seams keep the pyramid crisp from an angle.
        for a, b in zip(low, high):
            m.beam((*a, 76.55), (*b, 86), .07, SPIRE, 4)
    slab(m, 86.0, 86.75, .68, TRIM)
    slab(m, 86.75, 87.25, .84, TRIM, .74)
    # Bronze lantern: glazed cage, spreading cap, four spikes and a finial.
    m.prism(square(.34), 87.25, 89.6, lit("ffe0a0"), roof=square(.44), cap=False)
    for x in (-1, 1):
        for y in (-1, 1):
            m.beam((x*.37, y*.37, 87.2), (x*.5, y*.5, 89.75), .065, BRONZE, 4)
            m.beam((x*.5, y*.5, 89.8), (x*.66, y*.66, 90.35), .06, BRONZE, 4, .05)
            m.beam((x*.66, y*.66, 90.35), (x*.56, y*.56, 91.1), .05, BRONZE, 4, .005)
    slab(m, 87.2, 87.45, .5, BRONZE)
    if m.detail:
        slab(m, 88.5, 88.58, .42, BRONZE)
    slab(m, 89.6, 89.95, .5, BRONZE, .62)
    m.prism(square(.58), 89.95, 90.5, BRONZE, roof=square(.14))
    m.column(0, 0, 90.5, .1, 2.0, BRONZE, 6, 0)


def base(m):
    # Low planting bed around the foot. It opens at the north entrance.
    green, curb = leaf("5f7d4c"), CURB
    for x, y, w, d in ((0, -6.55, 15.6, 2.5), (-6.55, 1.22, 2.5, 13.04), (6.55, 1.22, 2.5, 13.04),
                       (-4.18, 6.55, 2.24, 2.4), (4.18, 6.55, 2.24, 2.4)):
        m.box(x, y, -1.6, w, d, 1.85, curb, bottom=False)
        m.box(x, y, .25, w-.4, d-.4, .5, green, bottom=False)
    # The 1950s steel entrance canopy: surveyed roof, estimated thin posts.
    m.box(-.05, 8.08, 2.79, 5.9, 5.8, .22, metal("8f9a92"), top="b3b2a8")
    with m.drape():
        m.cap(rectangle(-.05, 8.1, 5.6, 5.8), .07, "b9a797")
    for x in (-2.78, 2.68):
        for y in (5.6, 10.7):
            m.box(x, y, .06, .14, .14, 2.73, BRONZE, top=False, bottom=False)
    door = m.wall((1.3, half(1)), (-1.3, half(1)))
    door.panel(1.3, .06, 2.6, 2.6, TRIM, .02)
    door.panel(1.3, .06, 1.9, 2.35, BRONZE, .05)
    if m.detail:
        for s in (.83, 1.77):
            door.panel(s, 1.1, .6, 1.0, lit("ffd9a0"), .08)
        m.box(0, 8.08, 2.74, 1.6, 1.6, .05, lit("ffe2b0"))
    m.light(0, 8.1, 2.6, 6, "ffd29a")


def build(m):
    shaft(m)
    belfry(m)
    crown(m)
    base(m)
    # Floodlights at the foot and warm light inside the open belfry.
    m.light(0, 0, 62.5, 7, "ffcf94")
    for x, y in ((-7, -7), (7, -7), (-7, 7), (7, 7)):
        m.light(x, y, .9, 7, "ffe0b4")
