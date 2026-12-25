"""1333 New Hampshire Avenue: a deep precast office grid south of Dupont Circle."""
from math import atan2, hypot
from random import Random

from art import (clear_glass, edges, glass, lit, metal, pavers, rectangle, turf,
                 washed, window)

PLACE = dict(name="1333 New Hampshire Avenue", at=[-77.0439724, 38.908442], angle=0,
             group="tower", detail=70, view=[-3, 1, 19, 17.75, 58, 82],
             anchor=[-3, 0, 45], replace=[[0, 0, 6, 6]])

# District survey roof line, counterclockwise from the southeast corner. The
# small notch for the former 19th Street canopy is left out.
SITE = [(28.99, -21.8), (29.07, 21.6), (9.85, 21.65),
        (-5.74, 33.15), (-37.53, -10.07), (-31.92, -21.7)]
EAST, NORTH, ALLEY, AVENUE, WEST, SOUTH = range(6)
BAYS = (7, 3, 3, 8, 2, 9)

BASE = 5.2          # second floor
STOREY = 3.08
BAND = 8            # the recessed tenth floor
DECK = BASE+11*STOREY
PARAPET = 39.9
ROOF = 44.3         # surveyed median, taken as the penthouse roof

PRECAST = "e3e0d8"
SHADE = "d2cfc7"
SILL = "eeebe4"
BRONZE = metal("5c4032")
STONE = "d8c6a4"
PANE = glass("3f4d58")
BLIND = glass("76818a")
WOOD = "987b63"


def inset(ring, amount):
    """Offset each edge inwards by its own distance and join them again."""
    if not isinstance(amount, (tuple, list)):
        amount = [amount]*len(ring)
    lines = []
    for ((x, y), (u, v)), d in zip(edges(ring), amount):
        n = hypot(u-x, v-y)
        a, b = (v-y)/n, (x-u)/n
        lines.append((a, b, a*x+b*y-d))
    out = []
    for (a, b, c), (d, e, f) in zip(lines[-1:]+lines[:-1], lines):
        k = a*e-b*d
        out.append(((c*e-b*f)/k, (a*f-c*d)/k))
    return out


PIER, FIN, SPANDREL, CORE = (inset(SITE, d) for d in (.06, .2, .12, .78))


def post(w, s, z, top, width, depth, tint, returns=True):
    """An upright without its hidden back, top and bottom faces."""
    w.panel(s, z, width, top-z, tint, 0)
    if returns:
        for a, near, far in ((s-width/2, -depth, 0), (s+width/2, 0, -depth)):
            w.model.quad(w.pt(a, z, near), w.pt(a, z, far),
                         w.pt(a, top, far), w.pt(a, top, near), SHADE)


def belt(m, ring, z, top, back):
    """Horizontal precast with a soffit and a sloping sill up to the glass."""
    m.sides(CORE, z, ring, z, SHADE)
    m.sides(ring, z, ring, top, PRECAST)
    m.sides(ring, top, CORE, back, SILL)


def upper(m):
    m.sides(CORE, BASE-.42, CORE, DECK, PANE)
    for k in range(11):
        f = BASE+k*STOREY
        if k == BAND:
            belt(m, SITE, f-.5, f+1.02, f+1.08)
        elif k == BAND+1:
            belt(m, SITE, f-.46, f+.6, f+.82)
        else:
            belt(m, SPANDREL, f-.42, f+.6, f+.82)
    band = BASE+BAND*STOREY
    runs = ((BASE+.5, band-.5), (band+STOREY+.55, DECK-.38))
    for i, n in enumerate(BAYS):
        pier, fin, core = (m.wall(r[i], r[(i+1) % 6]) for r in (PIER, FIN, CORE))
        mid = pier.length/2
        step = pier.length/n
        clear = step-.96
        for low, top in runs:
            for j in range(n+1):
                width = .96 if 0 < j < n else .74
                s = min(max(j*step, .37), pier.length-.37)
                post(pier, s, low, top, width, .72, PRECAST)
            for j in range(n):
                for sign in (-1, 1):
                    s = (j+.5)*step-mid+sign*.265*clear
                    post(fin, fin.length/2+s, low, top, .24, .58, SILL, m.detail)
        for k in range(11):
            f = BASE+k*STOREY
            for j in range(n):
                s = core.length/2+(j+.5)*step-mid
                rng = Random(i*10000+k*100+j)
                if k == BAND:
                    # Bronze covers hide the columns behind the balcony glass.
                    if j:
                        core.panel(s-step/2, f+1.08, 1.05, 1.54, BRONZE, .05)
                    if rng.random() < .16:
                        core.panel(s-.95, f+1.1, 1.72, 1.46, window("6d6c65"), .05)
                    if m.detail:
                        for q in (-1.9, 0, 1.9):
                            core.panel(s+q, f+1.08, .09, 1.54, BRONZE, .08)
                    continue
                z = f+.84
                if rng.random() < .15:
                    # One room: the wide pane, sometimes with its narrow neighbour.
                    core.panel(s, z, clear*.48, 1.8, window("716e65"), .05)
                    if rng.random() < .45:
                        core.panel(s+clear*.385, z, clear*.2, 1.8, window("716e65"), .05)
                elif m.detail and rng.random() < .3:
                    h = rng.choice((.45, .8, 1.15))
                    core.panel(s, z+1.82-h, clear*.48, h, BLIND, .05)
                if m.detail:
                    core.panel(s, z, .08, 1.82, metal("4a4a49"), .09)
    # Parapet with the broad white coping.
    m.sides(CORE, DECK-.42, SITE, DECK-.42, SHADE)
    m.sides(SITE, DECK-.42, SITE, PARAPET, PRECAST)
    inner = inset(SITE, 1.65)
    for a, b, c, d in zip(SITE, SITE[1:]+SITE[:1], inner[1:]+inner[:1], inner):
        m.quad(*[(*p, PARAPET) for p in (a, b, c, d)], "f1f0eb")
        m.quad((*c, DECK), (*d, DECK), (*d, PARAPET), (*c, PARAPET), SHADE)
    m.cap(inner, DECK, "dedcd5")


def street(m):
    """Storefronts at the property line, two lobby doors and the garage."""
    plan = inset(SITE, (.42, .42, .42, .42, 4.3, .42))
    m.sides(plan, -3, plan, 4.5, PANE)
    head = inset(SITE, .1)
    m.sides(head, 4.36, head, BASE-.42, BRONZE)
    # Soffit over the recessed west corner, with its round columns.
    m.quad(*[(*p, 4.4) for p in (plan[WEST], plan[SOUTH], head[SOUTH], head[WEST])], SHADE)
    corner = m.wall(SITE[WEST], SITE[SOUTH])
    for s in (1.2, corner.length/2, corner.length-1.2):
        m.column(*corner.xy(s, -1.05), -3, .52, 7.4, PRECAST, 14 if m.detail else 8, cap=False)
    for i, n in enumerate(BAYS):
        w = m.wall(plan[i], plan[(i+1) % 6])
        step = w.length/n
        w.panel(w.length/2, -3, w.length, 3.32, "6d6058", .06)
        for j in range(n):
            s = (j+.5)*step
            rng = Random(900+i*31+j)
            if i == EAST and j == 0:
                w.panel(s, .02, step-.7, 4.0, "242729", .1)
                if m.detail:
                    w.panel(s, 3.5, step-.7, .52, BRONZE, .14)
            elif i == SOUTH or i == ALLEY or i == NORTH and j == 1:
                # Service and party sides are mostly closed.
                w.panel(s, .3, step-.36, 4.06, PRECAST, .1)
                if (i, j) in ((SOUTH, 2), (SOUTH, 4), (ALLEY, 1)):
                    w.panel(s, .1, 3.1, 3.1, "3b3d3e", .14)
            elif (i, j) in ((EAST, 4), (AVENUE, 4)):
                # Lobby: glazed doors between plain stone panels.
                for sign in (-1, 1):
                    w.box(s+sign*step*.34, -.4, step*.27, .3, 4.76, STONE, .08)
                w.panel(s, .1, step*.39, 4.2, lit("c79a62"), .08)
                for q in ((-.19, 0, .19) if m.detail else ()):
                    w.box(s+q*step, .02, .12, .2, 4.3, BRONZE, .12)
                if m.detail:
                    w.panel(s, 2.75, step*.39, .12, BRONZE, .16)
                w.model.light(*w.xy(s, 2), 3.4, 5, "ffc98d")
            else:
                if rng.random() < .55:
                    w.panel(s+step*.12, .34, step*.56, 3.5, window("8b7a62"), .08)
                if m.detail:
                    for q in (-.25, 0, .25):
                        w.panel(s+q*step, .3, .08, 4.06, BRONZE, .12)
                    w.panel(s, 3.45, step, .09, BRONZE, .13)
            if j:
                w.box(j*step, -3, .42, .42, 7.36, BRONZE, .08, top=False)
    # Low walls and glass rails beside the 19th Street lower-level wells.
    w = m.wall(SITE[EAST], SITE[NORTH])
    step = w.length/7
    for j in (3, 5):
        s = (j+.5)*step
        w.box(s, -1.5, step, 3.0, 1.58, "4c4f50", 1.62)
        w.box(s, -1.5, step, .22, 1.95, SILL, 3.2)
        for sign in (-1, 1):
            w.box(s+sign*(step/2-.11), -1.5, .22, 3.0, 1.95, SILL, 1.6)
        if m.detail:
            w.panel(s, .45, step-.2, .72, clear_glass("b9d3d8"), 3.2)
            w.box(s, 1.17, step, .07, .06, metal("aeb5b6"), 3.2)
            # Planter along the storefront glass.
            w.box(s, .08, step*.6, .5, .55, "85553a", .75, top="688150")
    # Cafe terrace at the west corner behind a weathered steel planter.
    corner = m.wall(plan[WEST], plan[SOUTH])
    corner.box(corner.length/2, -2, corner.length-.6, 4.0, 2.1, pavers("cbc3b5"), 2.05)
    corner.box(corner.length/2, -2, corner.length-1, .8, 2.75, "85553a", 5.0, top="688150")
    if m.detail:
        for q in range(4):
            x, y = corner.xy(2+q*2.9, 2.9)
            m.column(x, y, .1, .07, .66, "4b4d4d", 5, cap=False)
            m.column(x, y, .76, .48, .06, "a98a68", 10)
            for sign in (-1, 1):
                m.box(*corner.xy(2+q*2.9+sign*.85, 2.9), .1, .42, .42, .5, "57605f", corner.angle)


def rooftop(m):
    """The rebuilt penthouse, planted terrace and two open plant wells."""
    eave = inset(SITE, (5.6, 5.4, 6.4, 4.8, 6.4, 4.7))
    wall = inset(SITE, (6.4, 6.2, 7.6, 5.3, 7.7, 5.1))
    m.sides(wall, DECK, wall, ROOF-.85, PANE)
    m.sides(wall, ROOF-.85, eave, ROOF-.85, SHADE)
    m.sides(eave, ROOF-.85, eave, ROOF, "e6e2d8")
    wells = [(-4.6, -13.8, 12.0, 5.2, 2.5), (6.6, -.8, 3.4, 7.2, 2.2)]
    holes = [rectangle(*q[:4])[::-1] for q in wells]
    m.cap(eave, ROOF, "ddd7c7", holes)
    for hole, (x, y, a, b, drop) in zip(holes, wells):
        m.sides(hole, ROOF-drop, hole, ROOF, "77797a")
        m.box(x, y, ROOF-drop-.05, a, b, .05, "55595c")
    for i, w in enumerate(m.walls(wall)):
        if i == SOUTH:
            # Solid plant wall between the two glazed ends.
            w.panel(w.length*.46, DECK, w.length*.55, ROOF-.85-DECK, "cfccc3", .07)
        n = round(w.length/1.9)
        for j in range(n+1):
            if i == SOUTH and .19 < j/n < .73:
                continue
            if m.detail:
                w.panel(w.length*j/n, DECK, .1, ROOF-.85-DECK, metal("535455"), .06)
            if j < n and Random(70+i*40+j).random() < .13:
                w.panel(w.length*(j+.5)/n, DECK+.1, w.length/n-.2, 3.2,
                        window("857b6a"), .05)
    # Condenser row, stair head and three skylights parallel to the avenue.
    m.box(-4.6, -13.9, ROOF-2.4, 10.8, 3.6, 2.0, "a4abad")
    m.box(-5.9, -5.3, ROOF, 3.3, 5.8, 1.1, "e9e6de", top="c9c3b5")
    slope = atan2(43.22, 31.79)
    for x, y in ((.8, 15.9), (-1.6, 12.6), (-3.9, 9.4)):
        m.box(x, y, ROOF, 3.3, 2.1, .5, "cfd2cf", slope, top=glass("8ba1ad"))
    # Continuous lawn along the avenue, and the lawn panel facing 19th Street.
    shelf = inset(SITE, 1.95)
    a, b = shelf[AVENUE], shelf[WEST]
    c, d = eave[WEST], eave[AVENUE]
    m.quad(*[(*p, DECK+.12) for p in (a, b, c, d)], turf("71864f"))
    m.box(25.25, 1.4, DECK, 3.4, 11.6, .14, turf("6f8e4f"))
    (rx, sy), (_, ny) = eave[EAST], eave[NORTH]
    decks = [[(11.5, -20.0), (27.1, -20.0), (27.1, -5.6), (rx, -5.6), (rx, sy), (11.5, sy)],
             [(rx, 8.4), (27.1, 8.4), (27.1, 19.7), (14.4, 19.7), (14.4, ny), (rx, ny)],
             [shelf[ALLEY], shelf[AVENUE], eave[AVENUE], eave[ALLEY]],
             [shelf[WEST], shelf[SOUTH], (-15, shelf[SOUTH][1]), (-15, sy),
              eave[SOUTH], eave[WEST]]]
    m.cap([shelf[ALLEY], eave[ALLEY], (14.4, ny), (14.4, 19.7)], DECK+.1, turf("71864f"))
    for ring in decks:
        m.cap(ring, DECK+.08, WOOD)
    if not m.detail:
        return
    for j in range(6):
        x = -4.6+(j-2.5)*1.72
        m.column(x, -13.9, ROOF-.4, .72, .22, "4e565a", 10)
        m.column(x, -13.9, ROOF-.18, .24, .08, "c1c6c6", 6)
    for y, h in ((-2.9, 1.2), (.1, 1.5), (1.9, .9)):
        m.box(6.6, y, ROOF-2.2, 1.7, 1.4, h, "a9afb0")
    for j in range(3):
        m.box(11.6, -.9+j*1.7, ROOF, 1.9, .8, .95, "b9bdbb")
    for x, y in ((9.8, -4.1), (11.2, -7.7), (-9.1, 11.7), (-20.8, -1.6), (-14.6, 7.2)):
        m.box(x, y, ROOF, .95, .95, .65, "b6b6ae")
    # Terrace furniture and planter boxes at the ends of the lawn.
    for y in (-5.0, 7.8):
        m.box(25.25, y, DECK, 3.4, 1.1, .7, "5b4a40", top="5e7547")
    for x in (10.2, -15.8):
        m.box(x, -18.6, DECK, 1.4, 2.0, .7, "5b4a40", top="5e7547")
    for y in (-14.6, -11.4, -8.2, 10.2, 13.2):
        m.box(24.4, y, DECK+.1, .85, 2.1, .55, washed("ece9e1"))
        m.box(26.0, y, DECK+.1, .75, .75, .5, washed("ece9e1"))
    for x in (13.0, 15.6, 18.2, 20.8, 23.4):
        m.box(x, -18.6, DECK+.1, 1.0, 1.0, .65, washed("ece9e1"))
    for x in (16.4, 19.2, 22.0):
        m.box(x, 18.3, DECK+.1, 1.5, .8, .55, washed("ece9e1"))
    tip = m.wall(shelf[ALLEY], shelf[AVENUE])
    for s in (4, 7.5, 11, 14):
        m.box(*tip.xy(s, -2.0), DECK+.1, 1.4, .8, .55, washed("ddd8cd"), tip.angle)
    corner = m.wall(shelf[WEST], shelf[SOUTH])
    for s in (3, 6, 9):
        m.column(*corner.xy(s, -2.0), DECK+.1, .55, .65, washed("ddd8cd"), 8)
    m.edge(inset(SITE, 1.8), PARAPET+.55, .035, metal("b4bbbd"), 4)


def build(m):
    upper(m)
    street(m)
    rooftop(m)
