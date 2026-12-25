"""Sterling Memorial Library: book tower, nave, reading rooms and courtyard.

Local +X points down the nave to the High Street doors. Plan and roof levels
come from USGS lidar. Openings and ornament are an original interpretation.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, pavers, rectangle, shingle, standing_seam, window

PLACE = dict(name="Sterling Memorial Library", at=[-72.9290365, 41.3112527], angle=-28.6,
             group="landmark", view=[19, 1, 15, 18.3, 60, -80], detail=60, replace=[],
             anchor=[0, 0, 52])

STONE = ashlar("b5a386")     # warm seam-faced granite
PALE = ashlar("c6baa3")      # paler upper tower
TRIM = "d6cbb3"
SHADE = "9b8c73"
SLATE = shingle("828b84")
DECK = "8b877e"
LEAD = standing_seam("8d9694")
COPPER = metal("7fa697")
RED = brick("a5604b")
PANE = glass("3d4a54")
LIT = window("4b5358")
DOOR = "6b3d2a"
BASE = -1.3


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(*key):
    """One stable bay in five or so is lit, identical at both levels of detail."""
    n = 2166136261
    for k in key:
        n = ((n ^ round(k*10)+997)*16777619) & 0xffffffff
        n ^= n >> 13
    return n % 5 == 0


def flat(m, box, z, roof, top, stone=STONE, deck=DECK, t=.5):
    """A flat roof held behind its parapet."""
    x0, x1, y0, y1 = box
    ring, well = rect(*box), rect(x0+t, x1-t, y0+t, y1-t)
    m.prism(ring, z, top, stone, cap=False)
    if m.detail:
        m.cap(ring, top, TRIM, [well[::-1]])
        m.cap(well, roof, deck)
        m.sides(well[::-1], roof, well[::-1], top, stone)
    else:
        m.cap(ring, top, deck)


def pitched(m, box, eave, ridge, axis="x", hips=(0, 0), stone=STONE, z=BASE, lip=.35, centre=None):
    """Stone walls, a low parapet lip and a slate roof with gables or hips."""
    x0, x1, y0, y1 = box
    m.prism(rect(*box), z, eave, stone, cap=False)
    if axis == "x":
        c = (y0+y1)/2 if centre is None else centre
        a, b = (x0+hips[0], c, ridge), (x1-hips[1], c, ridge)
        p = [(x0, y0, eave), (x1, y0, eave), (x1, y1, eave), (x0, y1, eave)]
    else:
        c = (x0+x1)/2 if centre is None else centre
        a, b = (c, y0+hips[0], ridge), (c, y1-hips[1], ridge)
        p = [(x1, y0, eave), (x1, y1, eave), (x0, y1, eave), (x0, y0, eave)]
    m.quad(p[0], p[1], b, a, SLATE)
    m.quad(p[2], p[3], a, b, SLATE)
    m.tri(p[1], p[2], b, SLATE if hips[1] else stone)
    m.tri(p[3], p[0], a, SLATE if hips[0] else stone)
    if m.detail and lip:
        for w in m.walls(rect(*box)):
            w.box(w.length/2, eave-.3, w.length+.1, .35, .3+lip, TRIM, .02)


def pointed(w, s, z, width, h, tint, out, rise=.8):
    """A pointed opening. Rise is the arch height over its width."""
    r = min(width*rise, h*.8)
    side = [(.5, h-r), (.42, h-r*.55), (.24, h-r*.2)]
    ring = [(-.5, 0), (.5, 0), *side, (0, h), *[(-a, b) for a, b in side[::-1]]]
    p = [w.pt(s+a*width, z+b, out) for a, b in ring]
    if not w.model.detail:
        p = [p[0], p[1], p[2], p[5], p[8]]
    for i in range(1, len(p)-1):
        w.model.tri(p[0], p[i], p[i+1], tint)


def tracery(w, s, z, width, h, key, lights=4, rise=.8, out=.0):
    """A large Gothic window: stone order, dark glass, mullions and head."""
    m = w.model
    if m.detail:
        pointed(w, s, z-.2, width+.7, h+.5, TRIM, .05+out, rise)
    pointed(w, s, z, width, h, PANE, .1+out, rise)
    head = h-min(width*rise, h*.8)
    pitch = width/lights
    for i in range(lights):
        if key and occupied(key, i, s):
            w.panel(s+(i+.5)*pitch-width/2, z+.1, pitch*.8, head*.86, LIT, .13+out)
    if m.detail:
        for i in range(1, lights):
            u = i/lights-.5
            w.panel(s+u*width, z, .13, head+(h-head)*(1-abs(u)*1.7), TRIM, .16+out)
        w.panel(s, z+head, width*.97, .16, TRIM, .17+out)
        if width > 3:
            # Two sub arches and a diamond suggest the tracery without copying it.
            for q in (-.25, .25):
                for k in (-1, 1):
                    a, b = w.pt(s+(q+k*.25)*width, z+head, .18+out), w.pt(s+q*width, z+head+width*.33, .18+out)
                    m.beam(a, b, .07, TRIM, 3)


def mullioned(w, s, z, width, h, key, lights=4):
    """A square-headed Tudor window with one transom."""
    m = w.model
    if m.detail:
        w.panel(s, z-.18, width+.45, h+.4, TRIM, .05)
    w.panel(s, z, width, h, PANE, .1)
    pitch = width/lights
    for i in range(lights):
        if occupied(key, i, s):
            w.panel(s+(i+.5)*pitch-width/2, z+.08, pitch*.82, h*.52, LIT, .13)
    if m.detail:
        for i in range(1, lights):
            w.panel(s+i*pitch-width/2, z, .12, h, TRIM, .16)
        w.panel(s, z+h*.6, width, .12, TRIM, .17)


def buttress(w, s, z, top, width=.8, depth=.9):
    """Two weathered stages."""
    if w.model.detail:
        mid = z+(top-z)*.6
        w.box(s, z, width, depth, mid-z, STONE, depth/2, TRIM)
        w.box(s, mid, width*.85, depth*.55, top-mid, STONE, depth*.275, TRIM)


def octagon(m, x, y, z, r, h, tint, upper=None, cap=None):
    m.column(x, y, z, r, h, tint, 8, upper, cap, pi/8)


TIER = 2.28


def lancets(w, a, b, n, key, top, face=.0):
    """Tall stack windows, grouped between piers that run up to the parapet."""
    m, pitch = w.model, (b-a)/n
    for i in range(n):
        s = a+(i+.5)*pitch
        pointed(w, s, 20.8, 1.02, 12.9, PANE, .08+face, 1)
        for k in range(5):
            if occupied(key, i, k):
                w.panel(s, 21.05+k*TIER, .82, TIER-.42, LIT, .12+face)
        if m.detail:
            pointed(w, s, 16.0, .95, 2.7, PANE, .08+face, 1)
            for k in range(1, 5):
                w.panel(s, 20.8+k*TIER, 1.02, .2, SHADE, .15+face)
            # Blind tracery in the open parapet above each window.
            for q in (-.42, .42):
                w.panel(s+q, top-1.35, .52, .85, SHADE, .06+face)
    if m.detail:
        for i in range(n+1):
            s = a+i*pitch
            w.box(s, 19.6, .42, .4, top-19.6+.35, PALE, .2+face, TRIM)
            x, y = w.xy(s, .2+face)
            m.column(x, y, top+.35, .3, .85, TRIM, 4, 0, phase=pi/4+w.angle)


def tower(m):
    core = (-23.7, 24.1, -13.0, 13.2)
    # Lower stage is warmer and the sheer upper stage paler, as in the stone.
    m.prism(rect(*core), BASE, 19.4, STONE, cap=False)
    flat(m, core, 19.4, 36.5, 37.35, PALE)
    blocks = [((14.6, 24.9, 5.2, 13.9), 38.7, 39.35), ((14.6, 24.9, -13.7, -5.0), 38.7, 39.35),
              ((-25.0, -17.0, 5.8, 13.8), 36.5, 37.75), ((-25.0, -17.0, -13.7, -5.2), 36.5, 37.75)]
    for i, (box, roof, top) in enumerate(blocks):
        x0, x1, y0, y1 = box
        m.prism(rect(*box), BASE, 19.4, STONE, cap=False)
        flat(m, box, 19.4, roof, top, PALE)
        south, east, north, west = m.walls(rect(*box))
        for k, w in enumerate((east, north, west, south)):
            if (k == 0 and i > 1) or (k == 2 and i < 2) or (k == 1 and i % 2) or (k == 3 and not i % 2):
                continue
            lancets(w, w.length*.22, w.length*.78, 3, 10*i+k, top)
        if m.detail:
            # Solid corner piers step back twice.
            for x, y in rect(*box):
                outer = (x == (x1 if i < 2 else x0)) + (y == (y1 if i % 2 == 0 else y0))
                if outer == 2:
                    m.box(x, y, BASE, 1.7, 1.7, 25.3, STONE, top=TRIM, bottom=False)
                    m.box(x, y, 24, 1.25, 1.25, 9.4, PALE, top=TRIM, bottom=False)
                    m.column(x, y, top, .5, 1.25, TRIM, 4, 0, phase=pi/4)
    south, east, north, west = m.walls(rect(*core))
    lancets(east, 8.35, 17.85, 7, 51, 37.35)
    lancets(west, 7.7, 18.1, 7, 52, 37.35)
    lancets(south, 7.6, 37.4, 13, 53, 37.35)
    lancets(north, 10.4, 40.2, 13, 54, 37.35)
    if m.detail:
        for w in (south, east, north, west):
            w.box(w.length/2, 19.3, w.length, .3, .35, TRIM, .1)
    # Broad lower shoulders on York Street and a stair turret toward the south court.
    for y in (9.7, -9.4):
        m.box(-26.0, y, BASE, 2.2, 7.6, 19.7, STONE, top=TRIM, bottom=False)
        w = m.wall((-27.1, y+3.8), (-27.1, y-3.8))
        for i in range(3):
            pointed(w, 1.5+i*2.3, 10.2, 1.05, 5.8, PANE, .08, 1)
    m.prism(rect(-15.6, -9.6, -14.1, -9.8), BASE, 19.4, STONE, cap=False)
    flat(m, (-15.6, -9.6, -14.1, -9.8), 19.4, 37.75, 39.25, PALE)
    octagon(m, -10.7, -12.6, 39.2, 1.05, 3.0, PALE, .95)
    octagon(m, -10.7, -12.6, 42.2, 1.05, 1.0, COPPER, .05)

    # The rooftop plant is hidden in a small castle with a copper crest.
    m.prism(rect(-9, 16, -3.6, 3.6), 36.4, 40.25, PALE, cap=DECK)
    m.prism(rect(-8.8, 13.4, -2.7, 2.7), 40.25, 41.35, COPPER, cap=LEAD)
    flat(m, (-14, -8.4, -6.6, 7.5), 36.4, 41.0, 41.9, PALE)
    flat(m, (7.9, 17.2, 3.4, 11.2), 36.4, 41.1, 41.95, PALE)
    flat(m, (14.9, 18.8, -9.7, -3.5), 36.4, 41.3, 42.05, PALE)
    if m.detail:
        for y in (-2.7, 2.7):
            for i in range(15):
                m.box(-8+i*1.5, y, 41.35, .85, .16, .6, COPPER, bottom=False)
        for i in range(5):
            m.box(13.4, -2.2+i*1.1, 41.35, .16, .65, .6, COPPER, bottom=False)
        for x, y in ((13.4, -2.7), (13.4, 2.7), (-8.4, 2.7), (-8.4, -2.7)):
            octagon(m, x, y, 40.2, .42, 2.2, COPPER)
            octagon(m, x, y, 42.4, .5, .9, COPPER, .04)
        for x in range(-6, 13, 3):
            for y, s in ((-3.6, -1), (3.6, 1)):
                m.box(x, y+s*.1, 37.4, 1.5, .1, 2, SHADE, bottom=False)
        for x, y, d, h in ((-20.5, 9, 2, 1), (1.3, 8.2, 2.1, 1.6), (4.6, 7.5, 1.4, 1), (0, -4.7, 3, 2.4)):
            m.box(x, y, 36.5, d, d, h, "98968e", bottom=False)

    # North turret: open belfry and weather vane.
    x, y = 15.3, 5.35
    octagon(m, x, y, 36.5, 2.35, 5.6, PALE, 2.25)
    octagon(m, x, y, 42.1, 2.15, 2.9, PALE, 1.75)
    octagon(m, x, y, 45.0, 1.7, 2.7, PALE, 1.6, DECK)
    m.beam((x, y, 47.5), (x, y, 51.7), .11, COPPER, 4)
    octagon(m, x, y, 47.7, 1.0, .5, COPPER, .15)
    if m.detail:
        for i in range(8):
            a = pi/4*i
            u, v = cos(a+pi/8), sin(a+pi/8)
            m.beam((x+2.3*u, y+2.3*v, 41.5), (x+1.68*u, y+1.68*v, 47.4), .24, PALE, 4, .17)
            m.column(x+1.66*u, y+1.66*v, 47.3, .24, 1.15, TRIM, 4, 0)
            u, v = cos(a), sin(a)
            m.box(x+1.55*u, y+1.55*v, 45.2, .1, .62, 1.75, "4e4b45", a, bottom=False)
        for a in (0, pi/2):
            u, v = cos(a+.5), sin(a+.5)
            m.beam((x-1.05*u, y-1.05*v, 49.4), (x+1.05*u, y+1.05*v, 49.4), .055, COPPER, 3)
        m.ellipsoid(x, y, 49.4, .42, .42, .42, COPPER, 6, 4)
        m.beam((x-.9, y, 51), (x+.7, y, 51), .07, COPPER, 3)
    # South turret: plain octagon with a small copper cone.
    octagon(m, 15, -4.7, 36.5, 1.75, 6.2, PALE, 1.65)
    octagon(m, 15, -4.7, 42.7, 1.5, 2.1, PALE, 1.4)
    octagon(m, 15, -4.7, 44.8, 1.55, 1.75, COPPER, .05)


def nave(m):
    # Clerestory with a shallow lead roof, and a glazed strip along the ridge.
    m.prism(rect(24.0, 51.2, -6.4, 6.6), BASE, 15.1, STONE, cap=False)
    for y, s in ((-6.4, 1), (6.6, -1)):
        pts = [(24, y, 15.1), (51.2, y, 15.1), (51.2, .1, 16.35), (24, .1, 16.35)]
        m.quad(*(pts if s > 0 else pts[::-1]), LEAD)
    walls = [m.wall((24.9, -6.4), (50.6, -6.4)), m.wall((50.6, 6.6), (24.9, 6.6))]
    for j, w in enumerate(walls):
        for i in range(5):
            s = w.length*(i+.5)/5
            tracery(w, s, 8.0, 3.3, 5.9, 70+j, 4)
            buttress(w, w.length*i/5+.25, 4.4, 15.2, .75, .8)
        w.box(w.length/2, 14.9, w.length, .5, .9, TRIM, -.1)
    if m.detail:
        for s in (-1, 1):
            a, b = .1+s*.35, .1+s*2.1
            z0, z1 = 16.38, 16.05
            q = [(26, a, z0), (50, a, z0), (50, b, z1), (26, b, z1)]
            m.quad(*(q[::-1] if s > 0 else q), glass("596a70"))
    # South aisle roof is a second low gable. The north aisle faces the court.
    pitched(m, (24, 46.2, -14.9, -6.4), 4.7, 6.9, lip=.2)
    flat(m, (24, 50.8, 6.6, 11.2), BASE, 4.75, 5.4)
    w = m.wall((50.8, 11.2), (24.8, 11.2))
    for i in range(5):
        s = w.length*(i+.5)/5
        if m.detail:
            w.panel(s, .9, 4.5, 3.7, RED, .03)
        tracery(w, s, 1.2, 2.8, 2.7, 74, 4, .5)
        buttress(w, w.length*i/5+.1, BASE, 5.2)


def entrance(m):
    # Shoulders, square porch, then a slate pyramid.
    flat(m, (50.8, 59.2, 6.0, 13.2), BASE, 7.2, 7.75)
    flat(m, (46.2, 59.2, -14.9, -6.4), BASE, 7.2, 7.75)
    x1 = 59.75
    flat(m, (50.9, x1, -6.7, 6.5), BASE, 15.7, 16.85)
    base = rect(51.7, 58.6, -4.75, 4.55)
    m.prism(base, 15.7, 16.75, STONE, cap=False)
    for (a, b), (c, d) in zip(base, base[1:]+base[:1]):
        m.tri((a, b, 16.75), (c, d, 16.75), (55.3, -.1, 19.35), SLATE)
    m.column(55.3, -.1, 19.1, .3, 1.4, TRIM, 6, .05)
    w = m.wall((x1, -6.7), (x1, 6.5))
    c = 6.6
    # Recess drawn as nested stone orders around one great window.
    for i, (width, tint) in enumerate(((7.4, TRIM), (6.7, SHADE), (6.2, TRIM), (5.6, "a99a80"))):
        if m.detail or i in (0, 3):
            pointed(w, c, 4.3, width, 9.9-.3*i, tint, .05+.035*i, .72)
    tracery(w, c, 4.9, 4.7, 7.7, None, 6, .72, .12)
    if m.detail:
        w.panel(c, 4.6, .3, 6.9, TRIM, .32)
        # Smooth inscription course left blank, with seven empty canopies above.
        w.box(c, 14.1, 8.4, .22, .16, TRIM, .1)
        for i in range(7):
            s = c+(i-3)*1.2
            w.panel(s, 14.35, .44, 1.45, "c3a878", .07)
            w.box(s, 15.8, .72, .6, .8, SHADE, .3)
            w.box(s, 16.6, .5, .45, .55, TRIM, .25)
        for s in (c-4.65, c+4.65):
            w.box(s, BASE, 1.25, 1.5, 9.1, STONE, .75, TRIM)
            w.box(s, 7.8, 1.05, 1.0, 5.2, STONE, .5, TRIM)
            w.box(s, 9.1, .6, .2, 1.9, SHADE, 1.02)
            x, y = w.xy(s, .5)
            m.column(x, y, 13.0, .74, 1.2, TRIM, 4, 0, phase=pi/4)
            x, y = w.xy(s, .8)
            m.column(x, y, 7.8, .9, 1.5, TRIM, 4, 0, phase=pi/4)
    # Low portal screen with paired doors.
    m.box(x1+.6, -.1, BASE, 1.3, 7.7, 5.9, TRIM, bottom=False)
    p = m.wall((x1+1.25, -3.95), (x1+1.25, 3.75))
    for s in (2.05, 5.65):
        if m.detail:
            pointed(p, s, .1, 3.0, 3.6, SHADE, .04, .42)
        pointed(p, s, .1, 2.4, 3.2, DOOR, .08, .42)
        if m.detail:
            p.panel(s, .1, .09, 2.9, "3f2a20", .12)
            for k in (-.6, .6):
                p.panel(s+k, 1.35, .5, .75, LIT, .12)
    if m.detail:
        for s in (.12, 3.85, 7.58):
            x, y = p.xy(s, .1)
            octagon(m, x, y, BASE, .48, 6.5, TRIM)
            octagon(m, x, y, 5.2, .56, .75, TRIM, .1)
    for y in (-3.95, -.1, 3.75):
        m.light(x1+2.1, y, 3.4, 4.5, "ffc58a", False)
    # Garden pavilions close both sides of the forecourt.
    for a, b in ((-13.1, -8.0), (8.4, 13.3)):
        flat(m, (59.2, 69.7, a, b), BASE, 4.05, 4.65)
        v = m.wall((69.7, a), (69.7, b))
        mullioned(v, v.length/2, 1.0, 2.6, 2.1, 95+a, 4)
        side = m.wall((69.7, b), (59.6, b)) if a > 0 else m.wall((59.6, a), (69.7, a))
        inner = m.wall((60.8, a), (69.7, a)) if a > 0 else m.wall((69.7, b), (60.8, b))
        for i in range(3):
            mullioned(inner, inner.length*(i+.5)/3, 1.0, 1.9, 2.1, 97+a, 3)


def ranges(m):
    # High Street reading-room fronts.
    for k, (a, b, hips) in enumerate(((-46.2, -13.1, (5.5, 5.5)), (13.3, 44.7, (5.5, 0)))):
        box = (58.8, 70.7, a, b)
        pitched(m, box, 8.45, 12.5, "y", hips)
        w = m.wall((70.7, a), (70.7, b))
        n = 7
        for i in range(n):
            mullioned(w, w.length*(i+.5)/n, 2.0, 2.7, 4.6, 110+k, 4)
            buttress(w, w.length*i/n+(.5 if i == 0 else 0), BASE, 7.9)
        buttress(w, w.length-.5, BASE, 7.9)
        w = m.wall((58.8, b), (58.8, a))
        for i in range(6):
            mullioned(w, 2.6+(w.length-5.2)*(i+.5)/6, 4.7, 2.7, 2.6, 120+k, 4)
        gable = m.wall((58.8, a), (70.7, a))
        mullioned(gable, 6, 2.2, 4.3, 4.4, 125+k, 6)
    # Cloister beside the court, and its counterpart behind the south room.
    flat(m, (54.6, 58.8, 13.2, 44.6), BASE, 3.45, 3.95)
    flat(m, (56.0, 58.8, -46.0, -14.9), BASE, 3.5, 3.95)
    flat(m, (51.3, 56.1, -26.4, -14.9), BASE, 7.4, 7.9)
    w = m.wall((54.6, 38.5), (54.6, 13.2))
    for i in range(6):
        s = w.length*(i+.5)/6
        if m.detail:
            w.panel(s, .7, 3.6, 2.6, RED, .03)
            for j in range(4):
                pointed(w, s+(j-1.5)*.78, .8, .55, 1.7, PANE, .08, .5)
        else:
            w.panel(s, .8, 3, 1.6, PANE, .08)

    # Starr reading room: a long hall south of the tower.
    pitched(m, (-2.6, 42.6, -27.4, -14.7), 13.3, 17.15)
    pitched(m, (42.6, 51.3, -27.0, -14.9), 12.5, 16.0)
    flat(m, (-10.2, -2.6, -27.0, -14.6), BASE, 13.4, 13.9)
    flat(m, (-19.6, -10.2, -26.4, -14.6), BASE, 12.4, 13.3)
    flat(m, (-19.6, -8.6, -35.6, -26.0), BASE, 14.0, 14.95)
    octagon(m, -18.6, -34.6, BASE, 1.3, 17.2, STONE, None, TRIM)
    w = m.wall((-2.4, -27.4), (42.6, -27.4))
    for i in range(8):
        tracery(w, w.length*(i+.5)/8, 3.4, 3.7, 7.9, 130, 4)
        buttress(w, w.length*i/8+.3, BASE, 12.6, .95, 1.2)
    w = m.wall((42.6, -14.7), (24, -14.7))
    for i in range(4):
        tracery(w, w.length*(i+.5)/4, 7.4, 3.0, 4.9, 131, 4)
    for i, w in enumerate(m.walls(rect(-19.6, -8.6, -35.6, -26.0))):
        if i != 2:
            for z in (2.6, 7.0, 10.7):
                for j in range(2):
                    mullioned(w, w.length*(j+.5)/2, z, 2.4, 2.1, 140+i+z, 3)

    # York Street front, broken into low lead roofs and slate gables.
    flat(m, (-31.3, -20.2, 48.2, 59.2), BASE, 7.5, 8.45)
    pitched(m, (-31.4, -24.1, 13.6, 48.2), 5.9, 8.45, "y", lip=.1)
    flat(m, (-24.1, -19.4, 13.6, 28.6), BASE, 7.3, 7.6)
    flat(m, (-24.1, -19.4, 28.6, 48.2), BASE, 4.25, 4.6)
    for a, b in ((5.6, 13.6), (-13.2, -5.3)):
        flat(m, (-31.0, -24.5, a, b), BASE, 7.45, 8.7)
    flat(m, (-29.6, -23.5, -5.3, 5.6), BASE, 4.4, 4.75)
    pitched(m, (-31.8, -25.0, -31.8, -13.2), 5.8, 8.45, "y", lip=.1)
    flat(m, (-25.0, -19.4, -27.2, -13.2), BASE, 7.0, 7.35)
    flat(m, (-25.0, -19.4, -31.8, -27.2), BASE, 4.2, 4.6)
    for x, a, b, n in ((-31.3, 48.2, 59.2, 3), (-31.4, 13.6, 48.2, 9), (-31, 5.6, 13.6, 2),
                       (-31, -13.2, -5.3, 2), (-31.8, -31.8, -13.2, 5), (-29.6, -5.3, 5.6, 3)):
        w = m.wall((x, b), (x, a))
        for i in range(n):
            mullioned(w, w.length*(i+.5)/n, 1.7, 2.1, 2.2, 150+a, 3)
    # A low roofed passage fills the gap between tower and reading room.
    flat(m, (-9.0, 24.0, -14.6, -13.0), BASE, 4.1, 4.4)


def north(m):
    # Wall Street wing and its four corner turrets.
    box = (-19.3, 35.4, 47.7, 59.0)
    pitched(m, box, 19.3, 24.15, hips=(6.6, 6.2), centre=52.9)
    for x, y in ((-18.6, 58.1), (-18.6, 48.6), (34.8, 58.1), (34.8, 48.6)):
        octagon(m, x, y, BASE, 1.35, 22.7, STONE)
        octagon(m, x, y, 21.4, 1.5, .4, TRIM)
        octagon(m, x, y, 21.8, 1.15, 1.7, COPPER, .1)
    w = m.wall((35.4, 59.0), (-19.3, 59.0))
    for i in range(10):
        s = 3+(w.length-6)*(i+.5)/10
        tracery(w, s, 9.8, 3.2, 7.6, 160, 4)
        mullioned(w, s, 4.8, 2.9, 2.8, 161, 4)
        mullioned(w, s, 1.2, 2.5, 2.0, 162, 3)
        buttress(w, 3+(w.length-6)*i/10, BASE, 18.4, 1.0, 1.1)
    buttress(w, w.length-3, BASE, 18.4, 1.0, 1.1)
    for x, a, b in ((35.4, 47.7, 59.0), (-19.3, 59.0, 47.7)):
        w = m.wall((x, a), (x, b))
        tracery(w, w.length/2, 9.8 if x < 0 else 16.0, 4.3, 7.6 if x < 0 else 2.7, 163, 5, .7 if x < 0 else .4)
    # Lower wing reaching High Street, with a one-storey strip on the walk.
    pitched(m, (35.4, 71.4, 44.7, 54.0), 14.9, 17.65, hips=(0, 4.5))
    flat(m, (36.2, 71.8, 54.0, 60.2), BASE, 3.6, 4.15)
    flat(m, (71.4, 73.0, 44.9, 53.8), BASE, 14.2, 14.9)
    w = m.wall((71.4, 54.0), (35.4, 54.0))
    v = m.wall((71.8, 60.2), (36.2, 60.2))
    for i in range(8):
        mullioned(w, w.length*(i+.5)/8, 10.2, 2.7, 2.7, 170, 4)
        mullioned(w, w.length*(i+.5)/8, 5.6, 2.7, 2.7, 171, 4)
        mullioned(v, v.length*(i+.5)/8, 1.1, 2.9, 1.9, 172, 4)
    w = m.wall((73.0, 44.9), (73.0, 53.8))
    for z in (2.2, 6.2, 10.2):
        mullioned(w, w.length/2, z, 4.4, 2.6, 173+z, 6)
    w = m.wall((36, 44.7), (58.8, 44.7))
    for i in range(5):
        mullioned(w, w.length*(i+.5)/5, 11.3, 2.6, 2.4, 175, 4)
    # Domestic brick range on the court, with two tall chimneys and a gable.
    pitched(m, (30.0, 54.6, 38.5, 44.7), 6.9, 10.25, stone=RED, centre=42.0, lip=0)
    flat(m, (19.4, 27.2, 40.6, 47.8), BASE, 7.0, 7.35)
    flat(m, (27.2, 35.4, 44.5, 47.8), BASE, 3.9, 4.3)
    flat(m, (27.2, 30.0, 40.6, 44.7), BASE, 3.9, 4.3)
    w = m.wall((30, 38.5), (54.6, 38.5))
    for i in range(6):
        for z in (1.2, 4.3):
            mullioned(w, w.length*(i+.5)/6, z, 1.9, 1.8, 180+z, 4)
    for x in (44.4, 53.4):
        m.box(x, 42.7, 6, 1.4, 1.5, 8.4, RED, top=TRIM, bottom=False)
        if m.detail:
            m.box(x, 42.7, 14.4, 1.7, 1.8, .3, TRIM)
    g = [(47.4, 38.5), (51.2, 38.5)]
    m.box(49.3, 38.7, BASE, 3.8, 1.2, 8.3, RED, bottom=False)
    m.tri((47.4, 38.1, 7), (51.2, 38.1, 7), (49.3, 38.1, 9.6), RED)
    m.quad((47.4, 38.1, 7), (49.3, 38.1, 9.6), (49.3, 41.4, 9.6), (47.4, 38.6, 7), SLATE)
    m.quad((49.3, 38.1, 9.6), (51.2, 38.1, 7), (51.2, 38.6, 7), (49.3, 41.4, 9.6), SLATE)


def music(m):
    """The west court, roofed in the 1990s with a broad shallow vault."""
    x0, x1, y0, y1 = -19.4, 17.0, 13.6, 49.3  # tucks under the Wall Street roof
    m.prism(rect(x0, x1, y0, y1), BASE, 17.0, STONE, cap=False)
    # The deck drops to a light well between the tower and the vault.
    well = rect(-6.0, 9.6, 13.7, 18.5)
    m.cap(rect(-16.4, 13.6, y0, y1), 20.4, DECK, [well[::-1]])
    m.cap(well, 16.2, DECK)
    m.sides(well[::-1], 16.2, well[::-1], 20.4, STONE)
    for (a, za), (b, zb) in (((x0, 17), (-16.4, 21)), ((13.6, 20.9), (x1, 17))):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), SLATE)
    # The survey shows a ribbed outer wall above the low York Street rooms.
    w = m.wall((x0, 47.7), (x0, y0))
    for i in range(8):
        tracery(w, w.length*(i+.5)/8, 9.2, 2.5, 6.2, 193, 3)
        buttress(w, w.length*i/8+(.5 if i == 0 else 0), 6, 16.6, .8, 1.0)
    for x, face in ((-16.4, 1), (13.6, -1)):
        q = [(x, y0, 20.4), (x, y1, 20.4), (x, y1, 21), (x, y0, 21)]
        m.quad(*(q if face > 0 else q[::-1]), STONE)
    # Vault profile fitted to the lidar crown and springing levels.
    n = 12 if m.detail else 6
    cx, half = 1.8, 9.75
    curve = [(cx+half*(2*i/n-1), 22.9+2.3*(1-(2*i/n-1)**2)) for i in range(n+1)]
    a, b = 18.6, 48.6
    skin = "7d8687"
    for (p, z), (q, t) in zip(curve, curve[1:]):
        m.quad((p, a, z), (q, a, t), (q, b, t), (p, b, z), skin)
        m.quad((p, a, 20.4), (q, a, 20.4), (q, a, t), (p, a, z), PANE)
        m.quad((q, b, 20.4), (p, b, 20.4), (p, b, z), (q, b, t), skin)
    for x, y, v in ((curve[0][0], b, a), (curve[-1][0], a, b)):
        m.wall((x, y), (x, v)).panel((b-a)/2, 20.4, b-a, 2.5, PANE, 0)
    if m.detail:
        for j in range(7):
            y = a+(b-a)*j/6
            for (p, z), (q, t) in zip(curve, curve[1:]):
                m.beam((p, y, z+.06), (q, y, t+.06), .13, "a5adab", 3)
            for x in (curve[0][0], curve[-1][0]):
                m.box(x, y, 20.4, .3, .3, 2.5, "a5adab", bottom=False)
    m.box(-11.4, 38.2, 20.4, 3.5, 12.4, 1.4, skin, bottom=False)
    # Great courtyard windows over a one-storey brick and stone aisle.
    flat(m, (17.0, 19.6, 13.6, 47.7), BASE, 12.2, 13.8, t=.4)
    flat(m, (19.6, 24.8, 13.9, 40.6), BASE, 4.85, 5.4)
    high = m.wall((19.6, 14.2), (19.6, 40.6))
    low = m.wall((24.8, 14.2), (24.8, 40.6))
    for i in range(5):
        s = high.length*(i+.5)/5
        tracery(high, s, 6.4, 4.0, 5.9, 190, 4)
        buttress(high, high.length*i/5+.2, 5, 13.2, .7, .7)
        if m.detail:
            low.panel(s, 1.0, 4.4, 3.6, RED, .03)
        tracery(low, s, 1.2, 2.9, 2.8, 191, 4, .5)
        buttress(low, low.length*i/5+.2, BASE, 5.0)


def court(m):
    with m.drape():
        m.cap(rect(24.9, 54.5, 11.3, 38.4), .06, "78945c")
        stone = pavers("b8b09f")
        for a, b in (((25.2, 11.7), (54.2, 38.0)), ((54.2, 11.7), (25.2, 38.0))):
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = .75/(dx*dx+dy*dy)**.5
            u, v = -dy*k, dx*k
            m.cap([(a[0]-u, a[1]-v), (b[0]-u, b[1]-v), (b[0]+u, b[1]+v), (a[0]+u, a[1]+v)],
                  .11 if a[0] < 40 else .13, stone)
        m.cap(rect(61.1, 71.6, -7.9, 8.3), .06, stone)
    octagon(m, 39.7, 24.85, -.2, 1.7, .75, TRIM, None, SHADE)
    # Tops of trees returned by the survey inside the court.
    for x, y, h in ((35, 18, 8), (47.4, 15.6, 16.5), (52.3, 22.5, 7), (31.6, 36.6, 7.5)):
        m.tree(x, y, 0, h, "maple" if h > 10 else "")


def build(m):
    tower(m)
    nave(m)
    entrance(m)
    ranges(m)
    north(m)
    music(m)
    court(m)
