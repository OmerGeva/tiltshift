"""The Club at Brickell Bay, 1200 Brickell Bay Drive, Miami.

A long white slab with a green wedge of balconies on each broad side. Local X
runs along the slab toward the bay, and -Y faces the pool terrace.
"""
from math import tau
from art import Paint, glass, metal, warm, washed, water

BASE = [(-47.9, -22.75), (43.9, -22.75), (43.9, -19.3), (47.9, -19.3),
        (47.9, 13.1), (43.9, 15.1), (-47.9, 15.1)]
PLACE = dict(name="The Club at Brickell Bay", at=[-80.1903765, 25.7617619],
             group="attraction", angle=-13.27, view=[0, -2, 60, 17.95, 60, -43],
             detail=60, replace=[BASE],
             lot=dict(ground=[(-48.9, -23.7), (44.8, -23.7), (44.8, -20.2), (49.3, -20.2),
                              (49.3, 13.6), (44.8, 16), (-48.9, 16)], surface="plaza"))

WHITE, SHADE, EDGE, RAIL = "eeeeea", "d3d6d6", "f6f5f0", "cfd3d4"
GREEN, GREEN_RAIL, GREEN_WALL = "2f9565", "267c56", "4b9a75"
GRILLE, NAVY, BLUE = "2d6a4c", "27376c", "2b4b96"
ROOF, DECK, PLANT = "d9dad5", "dccfb6", "c3c8c8"
GLASS, DOOR = glass("3c4a55"), glass("40515a")
CROWN = Paint("9cc9b6")
TIMBER, WATER = "8a5638", water("3fb4cd")
LAMP = warm("f3cf93")

GROUND, TERRACE, TOP = -.5, 34.85, 116.6
STOREY = 2.667
SLABS = [113.47-STOREY*i for i in range(29)][::-1]      # the lowest is at 38.79
FINS = [4.4, 12.4, 20.7, 29.2, 37]                      # balcony bays on half a side
BOW = [13.2, 13, 12.5, 11.7, 11.65]                     # the balcony edge swells mid-slab
CREST = [121.75, 121.45, 121, 120.3, 119.6]             # arched rooftop screen
INNER, END, OUT = 9.7, 11.6, 13.2


def bow(x):
    x = abs(x)
    for a, b, c, d in zip(FINS, FINS[1:], BOW, BOW[1:]):
        if x <= b:
            return c+(d-c)*(x-a)/(b-a)
    return BOW[-1]


def wedge(k):
    """How far the green reaches from the middle on floor k."""
    return min(37, 6.4+31.6*k/(len(SLABS)-3))


def lived(i, k, seed):
    """The same few rooms are awake at both scales."""
    return (i*i*13+k*29+i*k*7+seed*17+(k*k+i) % 11*5) % 53 < 7


def face(m, a, b, z, top, tint):
    """A vertical panel facing right of the walk from a to b."""
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def balcony(m, path, wall, z, slab, rail):
    """A floor slab and its guard rail. 'wall' is the matching inside line."""
    for a, b, c, d in zip(path, path[1:], wall, wall[1:]):
        if m.detail:
            face(m, a, b, z-.24, z+.14, slab)
            face(m, a, b, z+.14, z+1.08, rail)
            m.quad((*c, z-.24), (*d, z-.24), (*b, z-.24), (*a, z-.24), slab)
            m.quad((*a, z+.14), (*b, z+.14), (*d, z+.14), (*c, z+.14), slab)
        elif abs(a[0]-b[0])+abs(a[1]-b[1]) > 2:
            # One band in the average tone of the slab edge and rail
            face(m, a, b, z-.24, z+1.08, "2f9464" if slab == GREEN else "dadddc")


def broadside(m, s):
    """Eight balcony bays between three white shafts. s is -1 south, 1 north."""
    def run(x, y):
        return (-s*x, s*y)

    for h in (-1, 1):
        for i in range(4):
            a, b = (FINS[i], FINS[i+1]) if h > 0 else (-FINS[i+1], -FINS[i])
            for j, t in enumerate((.27, .73)):
                x = a+(b-a)*t
                # Slimmer panes stand in for the lit floor slabs at a distance
                w = 1.35 if m.detail else .9
                face(m, run(x-w, INNER+.05), run(x+w, INNER+.05), TERRACE+.3, TOP-1, DOOR)
                for k, z in enumerate(SLABS):
                    if lived(i*2+j+(9 if h > 0 else 0), k, 3+s):
                        face(m, run(x-1.2, INNER+.13), run(x+1.2, INNER+.13), z+.3, z+2.2, LAMP)
        for k, z in enumerate(SLABS):
            edge = wedge(k)
            for i in range(4):
                a, b = FINS[i], FINS[i+1]
                parts = [(a, min(b, edge), True), (max(a, edge), b, False)]
                for p, q, green in parts:
                    if q-p < .25:
                        continue
                    if h < 0:
                        p, q = -q, -p
                    balcony(m, [run(p, bow(p)), run(q, bow(q))], [run(p, INNER), run(q, INNER)],
                            z, GREEN if green else EDGE, GREEN_RAIL if green else RAIL)
        # Party walls between the bays, green within the wedge.
        for i in (1, 2, 3):
            x, y = FINS[i], BOW[i]-.12
            change = SLABS[min(28, max(0, round((x-6.4)/31.6*(len(SLABS)-3))))]
            for z, top, tint in ((TERRACE, change, SHADE), (change, TOP-.4, GREEN_WALL)):
                if m.detail:
                    m.box(h*x, s*(INNER+y)/2, z, .22, y-INNER, top-z, tint, top=False, bottom=False)
                else:
                    c = h*x*-s
                    face(m, run(c-.15, y+.17), run(c+.15, y+.17), z, top, tint)
            # Canted buttress on the roof
            x *= h
            z = CREST[i]
            for o in (-.17, .17):
                m.tri((x+o, s*INNER, TOP), (x+o, s*(y-.1), TOP), (x+o, s*INNER, z), WHITE)
            m.quad((x-.17, s*(y-.1), TOP), (x+.17, s*(y-.1), TOP), (x+.17, s*INNER, z), (x-.17, s*INNER, z), EDGE)
    # Paired windows on the shafts
    for j, (mid, y, gap) in enumerate(((-39.5, END, 1.15), (0, OUT, 1.75), (39.5, END, 1.15))):
        for k, z in enumerate(SLABS+[SLABS[0]-STOREY]):
            for e in (-1, 1):
                x = mid+e*gap
                on = lived(j*4+e, k, 23+s)
                face(m, run(x-.48, y+.05), run(x+.48, y+.05), z+.95, z+2.1, LAMP if on else GLASS)


def ends(m, s):
    """Balconies wrap both corners, split by a deep blue slot."""
    wall = 47.9*s
    for t in (-1, 1):
        path = [(42*s, t*END), (42*s, t*OUT), (49.2*s, t*OUT), (49.2*s, t*1.15), (wall, t*1.15)]
        back = [(42*s, t*END), (42*s, t*END), (wall, t*END), (wall, t*1.15), (wall, t*1.15)]
        if s*t > 0:
            path, back = path[::-1], back[::-1]
        for z in [SLABS[0]-STOREY]+SLABS:
            balcony(m, path, back, z, EDGE, RAIL)
        for j, y in enumerate((3.6, 8.6)):
            p = [(wall+.05*s, t*y-1.45*s), (wall+.05*s, t*y+1.45*s)]
            face(m, *p, TERRACE+1.5, TOP-1, DOOR)
            q = [(wall+.13*s, t*y-1.3*s), (wall+.13*s, t*y+1.3*s)]
            for k, z in enumerate(SLABS):
                if lived(j*3+t, k, 31+5*s):
                    face(m, *q, z+.3, z+2.2, LAMP)
    x = wall+.07*s
    face(m, (x, -1.1*s), (x, 1.1*s), TERRACE, TOP, NAVY)


def tower(m):
    # One continuous shell from the terrace, with narrow waist and full end bays.
    half = [(4.4, -OUT), (4.4, -INNER), (37, -INNER), (37, -END), (47.9, -END),
            (47.9, END), (37, END), (37, INNER), (4.4, INNER), (4.4, OUT)]
    ring = half+[(-x, -y) for x, y in half]
    m.prism(ring, TERRACE, TOP-.42, WHITE, cap=False)
    slab = [(FINS[i], -BOW[i]) for i in range(5)]+[(37, -OUT), (49.2, -OUT)]
    slab += [(x, -y) for x, y in slab[::-1]]
    slab += [(-x, -y) for x, y in slab]
    m.prism(slab, TOP-.42, TOP, EDGE, ROOF)
    m.cap(slab[::-1], TOP-.42, SHADE)
    for s in (-1, 1):
        broadside(m, s)
        ends(m, s)


def pane(m, a, b, z, top, tint, tops=None):
    """A thin upright screen, visible from both sides."""
    c, d = tops or (top, top)
    m.quad((*a, z), (*b, z), (*b, d), (*a, c), tint)
    m.quad((*b, z), (*a, z), (*a, c), (*b, d), tint)


def crown(m):
    for h in (-1, 1):
        # Solid white parapet around each end terrace, with a blue fascia.
        a, b = sorted((37.3*h, 47.9*h))
        for x, y, w, d in (((a+b)/2, -11.4, b-a, .4), ((a+b)/2, 11.4, b-a, .4),
                           (47.7*h, 0, .4, 22.4), (37.5*h, 10.45, .4, 1.5), (37.5*h, -10.45, .4, 1.5)):
            m.box(x, y, TOP, w, d, 4.3, WHITE, top=EDGE, bottom=False)
        x = 47.96*h
        face(m, (x, -10.6*h), (x, 10.6*h), 117.4, 120.2, BLUE)
        for s in (-1, 1):
            for i in range(4):
                p, q = (h*FINS[i], s*INNER), (h*FINS[i+1], s*INNER)
                pane(m, p, q, TOP, 0, CROWN, (CREST[i], CREST[i+1]))
                o = s*(INNER+.07)
                lift = lambda n, w: CREST[n]+w
                line = [(h*FINS[i], o, lift(i, -.35)), (h*FINS[i+1], o, lift(i+1, -.35)),
                        (h*FINS[i+1], o, lift(i+1, .03)), (h*FINS[i], o, lift(i, .03))]
                m.quad(*(line if s*h < 0 else line[::-1]), EDGE)
                if m.detail:
                    for t in (.25, .5, .75):
                        x = h*(FINS[i]+(FINS[i+1]-FINS[i])*t)
                        c = CREST[i]+(CREST[i+1]-CREST[i])*t
                        m.box(x, s*(INNER+.1), TOP, .13, .13, c-TOP, EDGE, top=False, bottom=False)
    # Tall middle bay: open box over the south shaft, low screen on the north.
    m.box(0, -13, TOP, 8.8, .4, 7.8, WHITE, bottom=False)
    for x in (-4.2, 4.2):
        m.box(x, -11.7, TOP, .4, 2.2, 7.8, WHITE, bottom=False)
        m.box(x, -8.8, TOP, .4, 3.6, 5.5, WHITE, bottom=False)
        m.box(x, 10.2, TOP, .4, 1.4, 7.75, WHITE, bottom=False)
    m.box(0, 10.8, TOP, 8.8, .4, 7.75, WHITE, bottom=False)
    # Lift rooms, stair heads and cooling towers
    m.box(0, -2.85, TOP, 8.8, 8.3, 5.8, WHITE, top=ROOF, bottom=False)
    m.box(-.2, 3.95, TOP, 15, 5.3, 3.75, WHITE, top=ROOF, bottom=False)
    m.box(-13.4, .8, TOP, 7.2, 9, 4.5, WHITE, top=ROOF, bottom=False)
    m.box(18.5, 1.5, TOP, 7.1, 8.8, 4.5, WHITE, top=ROOF, bottom=False)
    m.box(28.1, -1.6, TOP, 5.1, 4.9, 9.2, WHITE, top=ROOF, bottom=False)
    m.box(-38.8, -4, TOP, 3.2, 5.8, 2.9, PLANT, bottom=False)
    m.box(38.9, -4, TOP, 3.2, 5.8, 2.9, PLANT, bottom=False)
    m.box(-19.4, -6.6, TOP, 11.2, 4.1, 6.6, metal("8d9697"), top=metal("a7afaf"), bottom=False)
    for i in range(3):
        m.column(-23.1+3.7*i, -6.6, 123.2, 1.45, .3, metal("59646a"), 12 if m.detail else 8)
    m.box(29.9, -1.6, 125.8, .14, .14, 1, metal("c3c8c8"), bottom=False)
    if m.detail:
        for w in m.walls([(-25, -8.65), (-13.8, -8.65), (-13.8, -4.55), (-25, -4.55)]):
            for z in (117.6, 119.4, 121.2):
                w.panel(w.length/2, z, w.length-.4, .9, metal("59646a"), .06)
        for a, b, y in ((6, 13, -1.6), (-33, -26, 1.5), (22.5, 36, 4.6), (-33, -19, 7.3)):
            m.box((a+b)/2, y, TOP, b-a, .55, .7, PLANT, bottom=False)


def podium(m):
    m.prism(BASE, GROUND, 35.05, WHITE, cap=False)
    m.cap(BASE, TERRACE, DECK)
    # Parapet with a visible inner face
    inner = [(-47.55, -22.4), (43.55, -22.4), (43.55, -18.95), (47.55, -18.95),
             (47.55, 12.9), (43.7, 14.75), (-47.55, 14.75)]
    m.sides(BASE, 35.05, BASE, 35.95, WHITE)
    for a, b, c, d in zip(BASE, BASE[1:]+BASE[:1], inner, inner[1:]+inner[:1]):
        face(m, d, c, TERRACE, 35.95, SHADE)
        m.quad((*a, 35.95), (*b, 35.95), (*d, 35.95), (*c, 35.95), EDGE)
    rows = [6.35+2.72*i for i in range(10)]
    for a, b, n in (((-46.4, -22.75), (36.6, -22.75), 8), ((40.6, 15.1), (-46.4, 15.1), 8)):
        w = m.wall(a, b)
        step = w.length/n
        for z in rows:
            if m.detail:
                for i in range(n):
                    w.panel(step*(i+.5), z, step-.75, 1.42, GRILLE, .05)
            else:
                w.panel(w.length/2, z, w.length-.7, 1.42, GRILLE, .05)
        if not m.detail:
            for i in range(1, n):
                w.panel(step*i, rows[0], .75, rows[-1]+1.42-rows[0], WHITE, .1)
        else:
            # Upright bars of the open garage screens
            for i in range(n):
                for t in (.25, .5, .75):
                    w.panel(step*i+.375+(step-.75)*t, rows[0], .1, rows[-1]+1.42-rows[0], WHITE, .09)
        # Garage doors, service bays and glazed frontage at the street
        for i in range(n):
            on = i in (1, 5)
            w.panel(step*(i+.5), .15, step-1.7, 3.5, warm("d9ba86") if on else glass("4a575c"), .05)
            if m.detail:
                for t in (-.25, 0, .25):
                    w.panel(step*(i+.5)+t*(step-1.7), .15, .13, 3.5, EDGE, .1)
    for s in (-1, 1):
        lo, hi = (-19.3, 13.1) if s > 0 else (-22.75, 15.1)
        a, b = ((47.9, lo), (47.9, hi)) if s > 0 else ((-47.9, hi), (-47.9, lo))
        w = m.wall(a, b)
        mid = -lo if s > 0 else hi
        w.box(mid, GROUND, 4.4, .5, TERRACE+.6, BLUE, .2)
        for z in rows:
            for e in (-1, 1):
                w.panel(mid+e*5.6, z, 5.2, 1.42, NAVY, .05)
        for e in (-1, 1):
            for i in range(2):
                p = mid+e*(5.1+4.9*i)
                w.panel(p, .35, 4.1, 3.4, LAMP if i == 0 and s > 0 else GLASS, .05)
                if m.detail:
                    for t in (-1.02, 0, 1.02):
                        w.panel(p+t, .35, .1, 3.4, EDGE, .1)
                    w.panel(p, 2.8, 4.1, .1, EDGE, .1)
        if m.detail:
            w.panel(w.length/2, 5.15, w.length, .22, EDGE, .12)
        m.light(*w.xy(mid, 2), 3.2, 9, "ffd6a0")


def terrace(m):
    z = TERRACE
    # West pool with its curved inner side, the shallower east pool, and hot tub
    west = [(-41.2, -19.7), (-16.7, -19.7), (-16.7, -15), (-23.5, -14.9),
            (-26.4, -14.1), (-29, -13.9), (-32, -14.2), (-35, -14.9), (-41.2, -15)]
    east = [(15.6, -19.9), (37.2, -19.9), (37.2, -14.6), (15.6, -14.6)]
    for ring in (west, east):
        cx, cy = sum(p[0] for p in ring)/len(ring), sum(p[1] for p in ring)/len(ring)
        rim = [(x+(.45 if x > cx else -.45), y+(.45 if y > cy else -.45)) for x, y in ring]
        m.cap(rim, z+.07, EDGE)
        m.cap(ring, z+.14, WATER)
    m.column(0, -17.4, z, 1.75, .3, EDGE, 14 if m.detail else 8)
    m.column(0, -17.4, z+.3, 1.35, .07, WATER, 14 if m.detail else 8)
    # A pair of timber pergolas on white columns
    for x in (-6.75, 6.85):
        if m.detail:
            for i in range(9):
                m.box(x-2.88+.72*i, -17.25, 37.8, .22, 6.1, .3, TIMBER)
            for y in (-19.8, -14.7):
                m.box(x, y, 37.45, 6.2, .32, .35, TIMBER)
                for e in (-2.7, 0, 2.7):
                    m.column(x+e, y, z, .2, 2.6, EDGE, 6, cap=False)
        else:
            m.box(x, -17.25, 37.5, 6.1, 6.1, .6, TIMBER)
    # Raised planters, palms and twin-globe lamps along the south parapet
    for i, x in enumerate((-45, -37.7, -29.2, -20.8, -12.4, -.4, 14.8, 25.8, 37.5)):
        m.box(x, -21.5, z, 2.6, 1.7, .95, EDGE, top="6d8a55", bottom=False)
        m.tree(x, -21.5, z+.9, 3.4, "palm")
    for x in (-41.5, -25, -8.5, 9.5, 20.5, 32):
        if m.detail:
            m.column(x, -21.9, z, .09, 4.1, EDGE, 6)
            m.box(x, -21.9, z+4, 1.1, .08, .08, EDGE)
            for e in (-.5, .5):
                m.column(x+e, -21.9, z+3.55, .2, .4, washed("fff0d0"), 6)
        m.light(x, -21.6, z+3.7, 5.5, "ffdca8")


def build(m):
    podium(m)
    tower(m)
    crown(m)
    terrace(m)
